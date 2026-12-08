"""What the tests use in place of the real thing."""

import json
import re
from collections.abc import Callable

import pytest
from everything_is_tokens import inputs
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
