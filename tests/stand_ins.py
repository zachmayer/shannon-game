"""What the tests use in place of the real thing."""

import json
import re
from collections.abc import Callable
from datetime import UTC, datetime
from pathlib import Path

import pytest
from everything_is_tokens import inputs
from everything_is_tokens.score import SCORING
from pydantic_ai import Agent
from pydantic_ai.messages import (
    ModelMessage,
    ModelRequest,
    ModelResponse,
    TextPart,
    UserContent,
    UserPromptPart,
)
from pydantic_ai.models.function import AgentInfo, FunctionModel
from tokenizers import Tokenizer, models, pre_tokenizers

from shannon_game.answers import engine
from shannon_game.answers.engine import make_agent

# An open model, as the submodule's inputs/models.toml lists one.
OPEN_MODEL = inputs.Model(
    name="tiny",
    hf="org/tiny",
    revision="0" * 40,
    gpu="L4",
    start_token="<s>",
    trust_remote_code=False,
    base=True,
    gated=False,
    size_gb=1.0,
    precision="bfloat16",
    moe=False,
)


def post(doc_id: str, text: str) -> inputs.Document:
    """A document of November 2026."""
    return inputs.Document(doc_id, text, datetime(2026, 11, 17, tzinfo=UTC), "commentary")


def whitespace_tokenizer(_hf: str, _revision: str) -> Tokenizer:
    """In place of panel.tokenizer: a token for each run of letters and digits and each of punctuation, with
    the whitespace left out of every offset."""
    tokenizer = Tokenizer(models.WordLevel({"?": 0}, unk_token="?"))
    tokenizer.pre_tokenizer = pre_tokenizers.Whitespace()
    return tokenizer


def save_score(scores: Path, document: inputs.Document, model: inputs.Model, logprobs: list[float]) -> Path:
    """A document's score by an open model, as everything-is-tokens saves one: its file."""
    record = {
        "text_sha256": document.sha256,
        "model_config": model.spec,
        "scoring": SCORING,
        "logprob": logprobs,
    }
    file = scores / document.doc_id / f"{model.name}.json"
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(json.dumps(record))
    return file


def labs_answer(monkeypatch: pytest.MonkeyPatch, rank: Callable[[str, ModelRequest], list[str]]) -> None:
    """Has rank answer every question in place of the labs' APIs: from a model's API name and the request it
    is sent, its ranking."""

    def make_stand_in(api: str, instructions: str) -> Agent[list[str], engine.Ranking]:
        def reply(messages: list[ModelMessage], _info: AgentInfo) -> ModelResponse:
            request = messages[0]
            assert isinstance(request, ModelRequest)
            return ModelResponse(parts=[TextPart(json.dumps({"ranking": rank(api, request)}))])

        return make_agent(FunctionModel(reply), instructions)

    monkeypatch.setattr(engine, "make_agent", make_stand_in)


def content(request: ModelRequest) -> list[UserContent]:
    """What a request shows the model: text, and marks for the prompt cache."""
    (part,) = [part for part in request.parts if isinstance(part, UserPromptPart)]
    return list(part.content)


def candidates(request: ModelRequest) -> list[str]:
    """The candidates a request shows, in order."""
    text = "".join(piece for piece in content(request) if isinstance(piece, str))
    return re.findall("<candidate>(.*)</candidate>", text)
