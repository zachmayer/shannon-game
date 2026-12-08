"""One question to a closed model, through its lab's API with Pydantic AI: what it is sent, and its answer."""

import json
import re
from collections import Counter

from pydantic import BaseModel
from pydantic_ai import Agent, ModelRetry, NativeOutput, RunContext
from pydantic_ai.capabilities import RetryOnModelErrors
from pydantic_ai.exceptions import (
    ModelAuthenticationError,
    ModelFeatureUnsupportedError,
    ModelNotFoundError,
    ModelRequestRejectedError,
    ModelSchemaTooComplexError,
    UnexpectedModelBehavior,
)
from pydantic_ai.models import Model
from pydantic_ai.usage import RunUsage

from shannon_game.answers import AGAIN, MAX_TOKENS, Answer
from shannon_game.closed import Usage
from shannon_game.phrases import PASSAGE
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
SHOWN = "The passage below is"
HIDDEN = "A passage, which isn't shown, is"  # what the no-passage control is told instead
ASK = """\
an excerpt from a longer text: it starts at a random point and stops partway through. \
One of the ten continuations is the real one.

Rank the continuations from the most likely authentic continuation down. Write out each one exactly as given.

Do NOT think, reason, or use any internal scratchpad."""


class Ranking(BaseModel):
    ranking: list[str]


def make_agent(model: Model | str) -> Agent[list[str], Ranking]:
    """An agent that asks the model for a ranking, as JSON its lab holds to Ranking's schema: every model
    answers in the same form. Its dependency is the candidates as shown: an answer that isn't each of them
    once is sent back, saying what is wrong with it."""
    agent = Agent(
        model,
        output_type=NativeOutput(Ranking),
        deps_type=list[str],
        retries={"output": AGAIN},
        # thinking False: no reasoning, or the least the model allows where it can't be turned off.
        # framing_announcement never: a model is told the prompt and nothing else. Pydantic AI otherwise adds
        # a paragraph of its own, for Claude Sonnet 4.6 always and for most of Claude and Gemini once an
        # answer is sent back.
        model_settings={"thinking": False, "max_tokens": MAX_TOKENS, "framing_announcement": "never"},
        # a rate limit, an overloaded or failing server, a dropped connection: wait and try again
        capabilities=[RetryOnModelErrors(max_attempts=TRIES, max_delay=WAIT)],
    )

    @agent.output_validator
    def full(context: RunContext[list[str]], answer: Ranking) -> Ranking:
        """The ranking in the candidates' own spelling: each one is normalized as they are, so a curly
        apostrophe or an odd space still matches, and a changed letter or case doesn't."""
        ranking = [normalized(phrase) for phrase in answer.ranking]
        if sorted(ranking) != sorted(context.deps):
            raise ModelRetry(wrong(context.deps, ranking))
        return Ranking(ranking=ranking)

    return agent


def wrong(shown: list[str], ranking: list[str]) -> str:
    """What a model is told when its answer isn't each candidate once."""
    counts = Counter(ranking)
    faults = {
        "Missing": [phrase for phrase in shown if phrase not in counts],
        "Repeated": [phrase for phrase in shown if counts[phrase] > 1],
        "Not a continuation": [phrase for phrase in counts if phrase not in shown],
    }
    named = " ".join(
        f"{fault}: {json.dumps(listed, ensure_ascii=False)}." for fault, listed in faults.items() if listed
    )
    return f"Answer with each of the {len(shown)} continuations once, written exactly as given. {named}"


def passage(text: str, cut: int) -> str:
    """What a model is shown of the text before the cut: its last PASSAGE characters, from the first word that
    starts in them."""
    return re.sub(r"^\S*\s+", "", text[:cut][-PASSAGE - 1 :])


def prompt(question: Question, text: str | None) -> str:
    """What a model reads for one question of a document, given its text: None for the no-passage control."""
    listed = "\n".join(f"<continuation>{phrase}</continuation>" for phrase in question.shown)
    continuations = f"<continuations>\n{listed}\n</continuations>"
    if text is None:
        return f"{HIDDEN} {ASK}\n\n{continuations}"
    return f"{SHOWN} {ASK}\n\n<passage>\n{passage(text, question.cut)}\n</passage>\n\n{continuations}"


async def ask(agent: Agent[list[str], Ranking], content: str, shown: list[str]) -> Answer:
    """The model's answer: its ranking of the candidates, or why it gave none.

    It gave none if it can't give a full ranking, refuses, runs out of output, or its lab rejects this
    request. Any other failure (the key, a spend or rate limit, the lab's servers, the network) isn't its
    answer, and is raised."""
    usage = RunUsage()
    ranking, error = None, None
    try:
        ranking = (await agent.run(content, deps=shown, usage=usage)).output.ranking
    except ABOUT_THE_RUN:
        raise
    except (UnexpectedModelBehavior, ModelRequestRejectedError) as failure:
        error = f"{type(failure).__name__}: {failure}"
    tokens = Usage(
        usage.input_tokens,
        usage.cache_read_tokens,
        usage.cache_write_tokens,
        usage.output_tokens,
        usage.output_reasoning_tokens,
    )
    return Answer(ranking, error, usage.requests, tokens)
