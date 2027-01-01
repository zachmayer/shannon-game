"""The closed models: inputs/models.toml, each with its API name, release date and list prices, and its
training cutoff where its lab states one."""

import tomllib
from collections.abc import Iterable
from dataclasses import dataclass
from datetime import date
from pathlib import Path

from shannon_game.month import Document

CLOSED_MODELS = Path("inputs/models.toml")
LABS = {"anthropic": "Anthropic", "google": "Google", "openai": "OpenAI"}  # by Pydantic AI's provider
OPENROUTER = "openrouter"  # the provider of the models that those labs' own APIs don't serve
# Whose they are, by OpenRouter's name for the lab, which starts the model's
OPENROUTER_LABS = {
    "amazon": "Amazon",
    "anthropic": "Anthropic",
    "deepseek": "DeepSeek",
    "meta": "Meta",
    "mistralai": "Mistral",
    "moonshotai": "Moonshot AI",
    "nvidia": "NVIDIA",
    "qwen": "Alibaba",
    "tencent": "Tencent",
    "thinkingmachines": "Thinking Machines",
    "x-ai": "xAI",
    "xiaomi": "Xiaomi",
    "z-ai": "Z.ai",
}
MILLION = 1_000_000


@dataclass(frozen=True)
class Usage:
    """The tokens an answer used, as its API reported them."""

    input_tokens: int  # every token read: those read from the cache and written to it included
    cache_read_tokens: int
    cache_write_tokens: int
    output_tokens: int  # every token written: reasoning included
    reasoning_tokens: int


@dataclass(frozen=True)
class ClosedModel:
    name: str  # the short name in reports and answer paths
    # Pydantic AI's name for it: provider, a colon, the provider's model id. OpenRouter's is followed by an @
    # and the one host asked, since a model's hosts differ in price and precision.
    api: str
    released: date
    input_usd: float  # list prices, per million tokens
    cache_read_usd: float
    cache_write_usd: float
    output_usd: float
    cutoff: date | None = None  # the last day its lab says its training data reaches
    supposed_cutoff: date | None = None  # Zach's guess at it, where the lab states none
    left_out: str = ""  # why this month's report leaves the model out, as the end of a sentence: empty if not

    @property
    def lab(self) -> str:
        provider, name = self.api.split(":", 1)
        return OPENROUTER_LABS[name.split("/")[0]] if provider == OPENROUTER else LABS[provider]

    @property
    def direct(self) -> bool:
        """Whether its lab's own API is asked, not OpenRouter."""
        return not self.api.startswith(f"{OPENROUTER}:")

    def trained_before(self, day: date) -> bool:
        """Whether its training data ends before the day: it was released before then, or its lab states
        a cutoff before then, or Zach supposes one."""
        return any(
            end is not None and end < day for end in (self.released, self.cutoff, self.supposed_cutoff)
        )

    def usd(self, usage: Usage) -> float:
        """What the usage costs at list prices."""
        plain = usage.input_tokens - usage.cache_read_tokens - usage.cache_write_tokens
        return (
            plain * self.input_usd
            + usage.cache_read_tokens * self.cache_read_usd
            + usage.cache_write_tokens * self.cache_write_usd
            + usage.output_tokens * self.output_usd
        ) / MILLION


def read() -> list[ClosedModel]:
    return parse(CLOSED_MODELS.read_text())


def parse(text: str) -> list[ClosedModel]:
    return [
        ClosedModel(
            name,
            entry["api"],
            entry["released"],
            entry["usd"]["input"],
            entry["usd"]["cache_read"],
            entry["usd"]["cache_write"],
            entry["usd"]["output"],
            entry.get("cutoff"),
            entry.get("supposed_cutoff"),
            entry.get("left_out", ""),
        )
        for name, entry in tomllib.loads(text).items()
    ]


def month_began(documents: Iterable[Document]) -> date:
    """The first day of the month the documents were first published in."""
    months = {f"{document.published:%Y-%m}" for document in documents}
    if len(months) != 1:
        msg = f"The documents should all be from one month, not {sorted(months)}"
        raise ValueError(msg)
    return date.fromisoformat(f"{months.pop()}-01")


def choose(
    models: list[ClosedModel], names: tuple[str, ...], documents: Iterable[Document]
) -> list[ClosedModel]:
    """The named models, each trained before the documents' month began: one trained later may have read
    them."""
    by_name = {model.name: model for model in models}
    began = month_began(documents)
    if unknown := [name for name in names if name not in by_name]:
        msg = f"Not in {CLOSED_MODELS}: {', '.join(unknown)}"
        raise ValueError(msg)
    if late := [name for name in names if not by_name[name].trained_before(began)]:
        msg = (
            f"Released on or after {began}, when the documents' month began, with no earlier training "
            f"cutoff in {CLOSED_MODELS}: {', '.join(late)}"
        )
        raise ValueError(msg)
    return [by_name[name] for name in dict.fromkeys(names)]  # each once, however often it was named
