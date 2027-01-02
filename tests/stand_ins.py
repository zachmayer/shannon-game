"""What the tests use in place of the real thing."""

import json
import re
from collections.abc import Callable
from datetime import UTC, datetime

import pytest
from pydantic_ai import Agent
from pydantic_ai.messages import ModelMessage, ModelResponse, TextPart, UserPromptPart
from pydantic_ai.models.function import AgentInfo, FunctionModel
from tokenizers import Tokenizer, models, pre_tokenizers

from shannon_game.answers import engine
from shannon_game.answers.engine import make_agent
from shannon_game.month import Document, OpenModel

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
