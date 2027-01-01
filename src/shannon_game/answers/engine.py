"""One question to a closed model, through its lab's API with Pydantic AI: what it is sent, and its answer."""

import re
from typing import Annotated

from pydantic import AfterValidator, BaseModel, Field, create_model
from pydantic_ai import Agent, NativeOutput, ToolOutput, capture_run_messages
from pydantic_ai.capabilities import RetryOnModelErrors
from pydantic_ai.exceptions import UnexpectedModelBehavior
from pydantic_ai.messages import ModelMessagesTypeAdapter
from pydantic_ai.models import Model
from pydantic_ai.models.anthropic import AnthropicModel
from pydantic_ai.models.openai import OpenAIResponsesModel, OpenAIResponsesModelSettings
from pydantic_ai.models.openrouter import OpenRouterModel, OpenRouterModelSettings
from pydantic_ai.providers.anthropic import AnthropicProvider
from pydantic_ai.providers.openai import OpenAIProvider
from pydantic_ai.providers.openrouter import OpenRouterModelProfile, OpenRouterProvider
from pydantic_ai.usage import RunUsage

from shannon_game.answers import AGAIN, MAX_TOKENS, Answer
from shannon_game.closed import OPENROUTER, Usage
from shannon_game.phrases import PASSAGE
from shannon_game.questions import Question

# Attempts at a request that fails for a passing reason. The waits between them start at a second and double,
# and these add up to more than the minute a lab's rate limit counts over.
TRIES = 8
WAIT = 60.0  # the longest wait, in seconds
SHOWN = "The passage below is"
HIDDEN = "A passage, which isn't shown, is"  # what the no-passage control is told instead
# Models newer than the installed Pydantic AI, each with the model it reasons like, whose settings it is sent.
# Pydantic AI would send GPT-6.3 Astra no reasoning effort, which leaves it to reason as long as OpenAI's
# default, and would turn off the thinking of Claude Opus 5.6 and Sonnet 5.6, which Anthropic rejects. Delete
# an entry once Pydantic AI knows its model, which test_wire notices: pydantic/pydantic-ai#17394 adds GPT-6.3
# Astra, and #19283 the two Claudes.
REASONS_LIKE = {
    "gpt-6.3-astra": "gpt-6.2-astra",
    "claude-opus-5-6": "claude-opus-5-5",
    "claude-sonnet-5-6": "claude-opus-5-5",  # Sonnet 5.5 can go without thinking, and Sonnet 5.6 can't
}
# OpenRouter's models whose host can't hold an answer to a schema: they answer by calling a tool instead,
# whose arguments have the same schema.
BY_TOOL = {"anthropic/claude-opus-4.1"}
# How little OpenRouter's models reason, where Pydantic AI has it wrong: what OpenRouter lists for each.
LEAST = {
    "amazon/ergo-1.0": OpenRouterModelProfile(
        thinking_always_enabled=True, openrouter_lowest_reasoning_effort="low"
    ),
    "meta/muse-glimmer-1.5": OpenRouterModelProfile(
        thinking_always_enabled=True, openrouter_lowest_reasoning_effort="minimal"
    ),
    "mistralai/mistral-large-4-0": OpenRouterModelProfile(thinking_always_enabled=False),
    "thinkingmachines/inkling-2-small": OpenRouterModelProfile(
        thinking_always_enabled=True, openrouter_lowest_reasoning_effort="minimal"
    ),
}
ASK = """\
an excerpt from a longer text: it starts at a random point and stops partway through. \
One of the ten continuations is the real one.

Rank the continuations from the most likely authentic continuation down. Write out each one exactly as given.

Do NOT think before you answer, not even briefly: no reasoning, no internal scratchpad, no checking. \
This measures your first instinct, so an answer that follows any thinking is thrown out, even a correct one. \
This is not a trick question. Start writing the ranking immediately."""
LAST = "No thinking. Write the ranking now."  # the prompt's last line, after the continuations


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


def openai_model(name: str, provider: OpenAIProvider) -> OpenAIResponsesModel:
    """The OpenAI model, with the settings of the model it reasons like if Pydantic AI doesn't know it."""
    like = REASONS_LIKE.get(name)
    profile = None if like is None else OpenAIProvider.model_profile(like)
    return OpenAIResponsesModel(name, provider=provider, profile=profile)


def claude_model(name: str, provider: AnthropicProvider) -> AnthropicModel:
    """The Claude model, with the settings of the model it reasons like if Pydantic AI doesn't know it."""
    like = REASONS_LIKE.get(name)
    profile = None if like is None else AnthropicProvider.model_profile(like)
    return AnthropicModel(name, provider=provider, profile=profile)


def openrouter_model(name: str, provider: OpenRouterProvider) -> OpenRouterModel:
    """OpenRouter's model, from its name, an @ and the one host that may answer."""
    model, host = name.split("@")
    # Pydantic AI doesn't know which of OpenRouter's hosts hold an answer to a schema: these were tried
    known = LEAST.get(model, OpenRouterModelProfile())
    profile = OpenRouterModelProfile(**known, supports_json_schema_output=model not in BY_TOOL)
    return OpenRouterModel(
        model,
        provider=provider,
        profile=profile,
        settings=OpenRouterModelSettings(openrouter_provider={"only": [host], "allow_fallbacks": False}),
    )


def by_tool(agent: Agent[None, str]) -> bool:
    """Whether the agent's model answers by calling a tool."""
    return isinstance(agent.model, OpenRouterModel) and agent.model.model_name in BY_TOOL


def make_agent(model: Model | str) -> Agent[None, str]:
    """An agent that asks the model one question, once or until it gives a ranking."""
    if isinstance(model, str) and model.startswith(f"{OPENROUTER}:"):
        model = openrouter_model(model.partition(":")[2], OpenRouterProvider())
    elif isinstance(model, str) and (name := model.partition(":")[2]) in REASONS_LIKE:
        if model.startswith("anthropic:"):
            model = claude_model(name, AnthropicProvider())
        else:
            model = openai_model(name, OpenAIProvider())
    return Agent(
        model,
        retries={"output": AGAIN},
        # thinking False: no reasoning, or the least the model allows where it can't be turned off.
        # framing_announcement never: a model is told the prompt and nothing else. Pydantic AI otherwise adds
        # a paragraph of its own, for Claude Sonnet 4.6 always and for most of Claude and Gemini once an
        # answer is sent back.
        # openai_store False: OpenAI keeps no copy of the question or its answer, which the paid service owes
        # its customers' text. The other labs ignore it.
        model_settings=OpenAIResponsesModelSettings(
            thinking=False, max_tokens=MAX_TOKENS, framing_announcement="never", openai_store=False
        ),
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
    continuations = f"<continuations>\n{listed}\n</continuations>\n\n{LAST}"
    if text is None:
        return f"{HIDDEN} {ASK}\n\n{continuations}"
    return f"{SHOWN} {ASK}\n\n<passage>\n{passage(text, question.cut)}\n</passage>\n\n{continuations}"


async def ask(agent: Agent[None, str], content: str, shown: list[str]) -> Answer:
    """The model's answer: its ranking of the candidates, or why it gave none.

    It gave none if it can't give a full ranking, refuses or runs out of output. Any other failure (a
    rejected request, a spend or rate limit, the lab's servers, the network) isn't its answer: it's raised."""
    usage = RunUsage()
    ranking, error = None, None
    output = ToolOutput(ranking_of(shown)) if by_tool(agent) else NativeOutput(ranking_of(shown))
    with capture_run_messages() as messages:
        try:
            run = await agent.run(content, output_type=output, usage=usage)
            ranking = run.output.ranking
        except UnexpectedModelBehavior as failure:
            error = f"{type(failure).__name__}: {failure}"
    tokens = Usage(
        usage.input_tokens,
        usage.cache_read_tokens,
        usage.cache_write_tokens,
        usage.output_tokens,
        usage.output_reasoning_tokens,
    )
    saved = ModelMessagesTypeAdapter.dump_python(messages, mode="json", exclude_none=True)
    return Answer(ranking, error, usage.requests, tokens, saved)
