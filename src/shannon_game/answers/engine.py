"""One question to a closed model, through its lab's API with Pydantic AI: what it is sent, and its answer."""

import re
from typing import Annotated

from pydantic import AfterValidator, BaseModel, Field, create_model
from pydantic_ai import Agent, NativeOutput, capture_run_messages
from pydantic_ai.capabilities import RetryOnModelErrors
from pydantic_ai.exceptions import (
    ModelAuthenticationError,
    ModelFeatureUnsupportedError,
    ModelNotFoundError,
    ModelRequestRejectedError,
    ModelSchemaTooComplexError,
    UnexpectedModelBehavior,
)
from pydantic_ai.messages import ModelMessage, ModelMessagesTypeAdapter, ModelResponse
from pydantic_ai.models import Model
from pydantic_ai.usage import RunUsage

from shannon_game.answers import AGAIN, MAX_TOKENS, Answer
from shannon_game.closed import Usage
from shannon_game.phrases import PASSAGE
from shannon_game.questions import Question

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


def ranking_of(shown: list[str]) -> type[Ranking]:
    """The type of an answer: each of the candidates once, in any order. Its schema lists them, and a lab
    holds its model to the schema, so the model can write nothing else. A schema can't say that none repeats,
    so each_once checks."""

    def each_once(ranking: list[str]) -> list[str]:
        if sorted(ranking) != sorted(shown):
            msg = f"The ranking must list each of the {len(shown)} continuations once."
            raise ValueError(msg)
        return ranking

    candidate = Annotated[str, Field(json_schema_extra={"enum": [*shown]})]
    return create_model(
        "Ranking", __base__=Ranking, ranking=(Annotated[list[candidate], AfterValidator(each_once)], ...)
    )


def make_agent(model: Model | str) -> Agent[None, str]:
    """An agent that asks the model one question, once or until it gives a ranking."""
    return Agent(
        model,
        retries={"output": AGAIN},
        # thinking False: no reasoning, or the least the model allows where it can't be turned off.
        # framing_announcement never: a model is told the prompt and nothing else. Pydantic AI otherwise adds
        # a paragraph of its own, for Claude Sonnet 4.6 always and for most of Claude and Gemini once an
        # answer is sent back.
        model_settings={"thinking": False, "max_tokens": MAX_TOKENS, "framing_announcement": "never"},
        # a rate limit, an overloaded or failing server, a dropped connection: wait and try again
        capabilities=[RetryOnModelErrors(max_attempts=TRIES, max_delay=WAIT)],
    )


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


async def ask(agent: Agent[None, str], content: str, shown: list[str]) -> Answer:
    """The model's answer: its ranking of the candidates, or why it gave none.

    It gave none if it can't give a full ranking, refuses, runs out of output, or its lab rejects this
    request. Any other failure (the key, a spend or rate limit, the lab's servers, the network) isn't its
    answer, and is raised."""
    usage = RunUsage()
    ranking, error = None, None
    with capture_run_messages() as messages:
        try:
            run = await agent.run(content, output_type=NativeOutput(ranking_of(shown)), usage=usage)
            ranking = run.output.ranking
        except ABOUT_THE_RUN:
            raise
        except (UnexpectedModelBehavior, ModelRequestRejectedError) as failure:
            error = f"{type(failure).__name__}: {failure}"
    replies: list[ModelMessage] = [message for message in messages if isinstance(message, ModelResponse)]
    tokens = Usage(
        usage.input_tokens,
        usage.cache_read_tokens,
        usage.cache_write_tokens,
        usage.output_tokens,
        usage.output_reasoning_tokens,
    )
    saved = ModelMessagesTypeAdapter.dump_python(replies, mode="json", exclude_none=True)
    return Answer(ranking, error, usage.requests, tokens, saved)
