"""What the tests use in place of the real thing."""

import json
import re
from collections.abc import Callable
from datetime import UTC, date, datetime
from typing import Any

import pytest
from pydantic_ai import Agent
from pydantic_ai.messages import ModelMessage, ModelResponse, TextPart, UserPromptPart
from pydantic_ai.models.function import AgentInfo, FunctionModel
from tokenizers import Tokenizer, models, pre_tokenizers

from shannon_game.answers import engine
from shannon_game.answers.engine import make_agent
from shannon_game.closed import ClosedModel, Usage
from shannon_game.month import Document, OpenModel
from shannon_game.samples import Sample

OPEN_MODEL = OpenModel("tiny", "org/tiny", "0" * 40, "L4", "<s>")


def post(doc_id: str, text: str) -> Document:
    """A document of November 2026."""
    return Document(
        doc_id, f"https://example.com/{doc_id}", datetime(2026, 11, 17, tzinfo=UTC), text, "Zvi Mowshowitz"
    )


def whitespace_tokenizer(_hf: str, _revision: str) -> Tokenizer:
    """In place of month.tokenizer: a token for each run of letters and digits and each of punctuation, with
    the whitespace left out of every offset."""
    tokenizer = Tokenizer(models.WordLevel({"?": 0}, unk_token="?"))
    tokenizer.pre_tokenizer = pre_tokenizers.Whitespace()
    return tokenizer


def labs_answer(monkeypatch: pytest.MonkeyPatch, rank: Callable[[str, str], list[str]]) -> None:
    """Has rank answer every question in place of the labs' APIs: from a model's API name and the prompt it is
    sent, its ranking."""

    def make_stand_in(api: str) -> Agent[None, str]:
        def reply(messages: list[ModelMessage], _info: AgentInfo) -> ModelResponse:
            (part,) = messages[0].parts
            assert isinstance(part, UserPromptPart)
            assert isinstance(part.content, str)
            return ModelResponse(parts=[TextPart(json.dumps({"ranking": rank(api, part.content)}))])

        return make_agent(FunctionModel(reply))

    monkeypatch.setattr(engine, "make_agent", make_stand_in)


def candidates(prompt: str) -> list[str]:
    """The candidates a prompt shows, in order."""
    return re.findall("<continuation>(.*)</continuation>", prompt)


class Store:
    """In place of a modal.Dict: a dict, with the methods the paid service uses."""

    def __init__(self) -> None:
        self.kept: dict[str, Any] = {}

    def get(self, key: str, default: Any = None) -> Any:  # noqa: ANN401 -- what was kept
        return self.kept.get(key, default)

    def put(self, key: str, value: Any, *, skip_if_exists: bool = False) -> bool:  # noqa: ANN401 -- what to keep
        if skip_if_exists and key in self.kept:
            return False
        self.kept[key] = value
        return True

    def pop(self, key: str) -> Any:  # noqa: ANN401 -- what was kept
        return self.kept.pop(key)

    def items(self) -> list[tuple[str, Any]]:
        return list(self.kept.items())


BOUNDARY = b"----FormBoundary7MA4YWxkTrZu0gW"


def form(files: list[tuple[str, str, bytes]], *, end: bool = True) -> bytes:
    """A multipart form's body, as a browser sends it: a part for each field name, file name and content."""
    body = b""
    for name, filename, data in files:
        body += b"--" + BOUNDARY + b"\r\n"
        body += f'Content-Disposition: form-data; name="{name}"; filename="{filename}"\r\n'.encode()
        body += b"Content-Type: text/plain\r\n\r\n" + data + b"\r\n"
    return body + (b"--" + BOUNDARY + b"--\r\n" if end else b"")


def words(count: int, first: int = 0) -> str:
    """A text of count different words, with as many phrases."""
    return " ".join(f"w{number}" for number in range(first, first + count))


# A panel of three: one ranks the candidates in alphabetical order, one in reverse, and one gives no ranking.
PANEL = [
    ClosedModel("alphabetical", "anthropic:alphabetical", date(2026, 1, 1), 1.0, 0.1, 1.25, 5.0),
    ClosedModel("reverse", "openai:reverse", date(2026, 2, 1), 2.0, 0.2, 2.0, 8.0),
    ClosedModel("silent", "google:silent", date(2026, 3, 1), 0.5, 0.05, 0.5, 2.0),
]
USAGE = Usage(100, 0, 0, 20, 0)


def panel_ranking(model: str, shown: list[str]) -> list[str] | None:
    """A panel model's ranking."""
    return {"alphabetical": sorted(shown), "reverse": sorted(shown, reverse=True), "silent": None}[model]


async def gemma_writes(windows: list[str]) -> list[list[Sample]]:
    """In place of Gemma: at each window's end, WRITTEN different phrases, likeliest first."""
    return [
        [Sample(f" alt{number} x{len(window)}", " and", -float(number)) for number in range(8)]
        for window in windows
    ]
