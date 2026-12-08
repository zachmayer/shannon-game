"""One question to a closed model, through its lab's API with Pydantic AI: what it is told and shown, and
its answer."""

import json
from collections import Counter
from collections.abc import Sequence
from itertools import pairwise

from pydantic import BaseModel, Field
from pydantic_ai import Agent, CachePoint, ModelRetry, NativeOutput, RunContext
from pydantic_ai.capabilities import RetryOnModelErrors
from pydantic_ai.exceptions import (
    ModelAuthenticationError,
    ModelFeatureUnsupportedError,
    ModelNotFoundError,
    ModelRequestRejectedError,
    ModelSchemaTooComplexError,
    UnexpectedModelBehavior,
)
from pydantic_ai.messages import UserContent
from pydantic_ai.models import Model
from pydantic_ai.profiles.openai import openai_model_profile
from pydantic_ai.usage import RunUsage

from shannon_game.answers import AGAIN, MAX_TOKENS, Answer
from shannon_game.closed import Usage
from shannon_game.questions import Question, normalized

TRIES = 5  # attempts at a request that fails for a passing reason, such as a rate limit
WAIT = 60.0  # the longest wait between them, in seconds
# Requests a lab rejects for a reason that holds for every question: the key, the model's name, or what
# this code asks of the model. Any other rejection is about the one question, such as a text too long.
ABOUT_THE_RUN = (
    ModelAuthenticationError,
    ModelNotFoundError,
    ModelFeatureUnsupportedError,
    ModelSchemaTooComplexError,
)
INSTRUCTIONS = """\
You will be given the start of a document, inside <document> tags. It stops partway through.
Then you will be given candidates for the text that comes next, inside <candidates> tags.
Rank every candidate by how likely it is to be what comes next in the document, most likely first.
Answer with the candidates in that order: each one once, written exactly as given."""
# What the no-document control is told: the same, for a model that isn't shown the text.
NO_DOCUMENT = """\
The start of a document stops partway through. The document is not shown.
You will be given candidates for the text that comes next, inside <candidates> tags.
Rank every candidate by how likely it is to be what comes next in the document, most likely first.
Answer with the candidates in that order: each one once, written exactly as given."""


class Ranking(BaseModel):
    ranking: list[str] = Field(description="Every candidate once, most likely first.")


def make_agent(model: Model | str, instructions: str = INSTRUCTIONS) -> Agent[list[str], Ranking]:
    """An agent that asks the model for a ranking, as JSON its lab holds to Ranking's schema: every model
    answers in the same form. Its dependency is the candidates as shown: an answer that isn't each of them
    once is sent back, saying what is wrong with it."""
    agent = Agent(
        model,
        # The schema is the same for every question. One that listed a question's candidates would be read
        # before the document, so no question could reuse the cached text of the one before.
        output_type=NativeOutput(Ranking),
        deps_type=list[str],
        instructions=instructions,
        retries={"output": AGAIN},
        # thinking False: no reasoning, or the least the model allows where it can't be turned off.
        # framing_announcement never: a model is told INSTRUCTIONS and nothing else. Pydantic AI otherwise
        # puts a paragraph of its own ahead of them, for Claude Sonnet 4.6 always and for most of Claude
        # and Gemini once an answer is sent back: the prompt then starts differently, so the request that
        # asks again reads none of the first one's text from the cache.
        model_settings={"thinking": False, "max_tokens": MAX_TOKENS, "framing_announcement": "never"},
        # a rate limit, an overloaded or failing server, a dropped connection: wait and try again
        capabilities=[RetryOnModelErrors(max_attempts=TRIES, max_delay=WAIT)],
    )

    @agent.output_validator
    def full(context: RunContext[list[str]], answer: Ranking) -> Ranking:
        """The ranking in the candidates' own spelling: each word is normalized as they are, so a curly
        apostrophe or an odd space still matches, and a changed letter or case doesn't."""
        ranking = [normalized(word) for word in answer.ranking]
        if sorted(ranking) != sorted(context.deps):
            raise ModelRetry(wrong(context.deps, ranking))
        return Ranking(ranking=ranking)

    return agent


def wrong(words: list[str], ranking: list[str]) -> str:
    """What a model is told when its answer isn't each candidate once."""
    counts = Counter(ranking)
    faults = {
        "Missing": [word for word in words if word not in counts],
        "Repeated": [word for word in words if counts[word] > 1],
        "Not a candidate": [word for word in counts if word not in words],
    }
    named = " ".join(
        f"{fault}: {json.dumps(listed, ensure_ascii=False)}." for fault, listed in faults.items() if listed
    )
    return f"Answer with each of the {len(words)} candidates once, written exactly as given. {named}"


def caches_at_marks(api: str) -> bool:
    """Whether the model's lab reuses a cached prompt only up to a mark sent with it: Anthropic's models, and
    OpenAI's from GPT-5.6. Pydantic AI knows which OpenAI models those are, and drops the marks for the
    rest. OpenAI's earlier models and Gemini cache the start of a prompt on their own: nothing sent with a
    request changes what they reuse."""
    provider, name = api.split(":", 1)
    if provider == "openai":
        return openai_model_profile(name).get("openai_supports_prompt_cache_breakpoints", False)
    return provider == "anthropic"


def prompt(
    text: str, question: Question, earlier: Sequence[int] = (), *, cache_point: bool = False
) -> list[UserContent]:
    """What a model reads for one question: the text before the word, then the candidates.

    With cache_point, which is for the models caches_at_marks names, the text is split at the cuts of the
    document's earlier questions, in order, and marked for the prompt cache after its last two pieces:
    where the question before stopped, so this one reads what that one wrote, and where this one stops, so
    the next can. The pieces join into the same text."""
    data = text.encode("utf-8")
    cuts = [0, *earlier, question.cut] if cache_point else [0, question.cut]
    pieces = [data[a:b].decode("utf-8") for a, b in pairwise(cuts)]
    ask = f"\n</document>\n{candidates_block(question)}"
    pieces[0] = "<document>\n" + pieces[0]
    if not cache_point:
        return ["".join(pieces) + ask]
    marked = [part for piece in pieces[-2:] for part in (piece, CachePoint())]
    return [*pieces[:-2], *marked, ask]


def candidates_block(question: Question) -> str:
    """A question's candidates as a model reads them: all the no-document control is shown."""
    listed = "\n".join(f"<candidate>{word}</candidate>" for word in question.words)
    return f"<candidates>\n{listed}\n</candidates>"


async def ask(agent: Agent[list[str], Ranking], content: Sequence[UserContent], words: list[str]) -> Answer:
    """The model's answer: its ranking of the words, or why it gave none.

    It gave none if it can't give a full ranking, refuses, runs out of output, can't fit the text, or its
    lab rejects this request. Any other failure (the key, a spend or rate limit, the lab's servers, the
    network) isn't its answer, and is raised."""
    usage = RunUsage()
    ranking, error = None, None
    try:
        ranking = (await agent.run(content, deps=words, usage=usage)).output.ranking
    except ABOUT_THE_RUN:
        raise
    except (UnexpectedModelBehavior, ModelRequestRejectedError) as failure:
        error = f"{type(failure).__name__}: {failure}"
    tokens = Usage(usage.input_tokens, usage.cache_read_tokens, usage.cache_write_tokens, usage.output_tokens)
    return Answer(ranking, error, usage.requests, tokens)
