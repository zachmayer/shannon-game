"""The closed models: inputs/models.toml, each with its API name, release date and list prices, and its
training cutoff where its lab states one."""

import tomllib
from collections.abc import Iterable
from dataclasses import dataclass
from datetime import date
from pathlib import Path

from everything_is_tokens.inputs import Document

CLOSED_MODELS = Path("inputs/models.toml")
LABS = {"anthropic": "Anthropic", "google": "Google", "openai": "OpenAI"}  # by Pydantic AI's provider
MILLION = 1_000_000


@dataclass(frozen=True)
class Usage:
    """The tokens an answer used, as its API reported them."""

    input_tokens: int  # every token read: those read from the cache and written to it included
    cache_read_tokens: int
    cache_write_tokens: int
    output_tokens: int  # every token written: reasoning included


@dataclass(frozen=True)
class ClosedModel:
    name: str  # the short name in reports and answer paths
    api: str  # Pydantic AI's name for it: provider, a colon, the provider's model id
    released: date
    input_usd: float  # list prices, per million tokens
    cache_read_usd: float
    cache_write_usd: float
    output_usd: float
    # the last day its lab says its training data reaches: None where inputs/models.toml records none
    cutoff: date | None = None

    @property
    def lab(self) -> str:
        return LABS[self.api.split(":", 1)[0]]

    def trained_before(self, day: date) -> bool:
        """Whether its training data ends before the day: it was released before then, or its lab states
        a cutoff before then."""
        return self.released < day or (self.cutoff is not None and self.cutoff < day)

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
        )
        for name, entry in tomllib.loads(text).items()
    ]


def month_began(documents: Iterable[Document]) -> date:
    """The first day of the month the documents were first published in."""
    months = {document.published[:7] for document in documents}
    if len(months) != 1:
        msg = f"The documents should all be from one month, not {sorted(months)}"
        raise ValueError(msg)
    return date.fromisoformat(f"{months.pop()}-01")


def choose(
    models: list[ClosedModel], names: tuple[str, ...], documents: Iterable[Document]
) -> list[ClosedModel]:
    """The named models, each trained only on text from before the documents' month began: a model trained
    later may have read them. A model released before the month was, and one released later needs its
    lab's stated cutoff to be before the month."""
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
