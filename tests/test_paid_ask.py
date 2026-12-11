import json
import logging
from datetime import UTC, datetime, timedelta
from http import HTTPStatus

import pytest
from pydantic_ai import Agent
from pydantic_ai.exceptions import ModelAPIError, ModelHTTPError
from pydantic_ai.messages import ModelMessage, ModelResponse, TextPart, UserPromptPart
from pydantic_ai.models.function import AgentInfo, FunctionModel
from stand_ins import PANEL, Store, candidates
from starlette.testclient import TestClient

from shannon_game.answers.engine import make_agent
from shannon_game.paid import ask
from shannon_game.paid.ask import BLOCK, Ceiling

SHOWN = [f"candidate {number}" for number in range(10)]
PROMPT = "The passage.\n\n" + "\n".join(f"<continuation>{shown}</continuation>" for shown in SHOWN)
DAY = datetime(2026, 12, 1, 12, tzinfo=UTC)


def ranked(messages: list[ModelMessage], _info: AgentInfo) -> ModelResponse:
    """The prompt's candidates in alphabetical order."""
    (part,) = messages[0].parts
    assert isinstance(part, UserPromptPart)
    return ModelResponse(parts=[TextPart(json.dumps({"ranking": sorted(candidates(str(part.content)))}))])


def failing(failure: Exception) -> Agent[None, str]:
    def fail(_messages: list[ModelMessage], _info: AgentInfo) -> ModelResponse:
        raise failure

    return Agent(FunctionModel(fail))


def client(agent: Agent[None, str], per_day: int = 10_000) -> TestClient:
    agents = {model.name: agent for model in PANEL}
    return TestClient(ask.make_app(PANEL, agents, Ceiling(Store(), per_day, lambda: DAY)))


def body(**changes: object) -> dict[str, object]:
    return {"model": "alphabetical", "prompt": PROMPT, "shown": SHOWN, **changes}


def test_a_question_gets_the_models_ranking_and_the_tokens_it_used() -> None:
    response = client(make_agent(FunctionModel(ranked))).post("/ask", json=body())
    assert response.status_code == HTTPStatus.OK
    answer = response.json()
    assert answer["ranking"] == sorted(SHOWN)
    assert set(answer["usage"]) == {
        "input_tokens",
        "cache_read_tokens",
        "cache_write_tokens",
        "output_tokens",
        "reasoning_tokens",
    }
    assert answer["usage"]["input_tokens"] > 0


@pytest.mark.parametrize(
    "sent",
    [
        body(model="claude-of-another-panel"),
        body(shown=SHOWN[:9]),
        body(shown=[*SHOWN[:9], SHOWN[0]]),
        body(shown=[*SHOWN[:9], ""]),
        body(shown=[*SHOWN[:9], "x" * (ask.MOST_CANDIDATE + 1)]),
        body(prompt="x" * (ask.MOST_PROMPT + 1)),
        body(prompt=None),
        body(more=1),
        [PROMPT],
    ],
)
def test_anything_else_is_refused(sent: object) -> None:
    assert (
        client(make_agent(FunctionModel(ranked))).post("/ask", content=json.dumps(sent)).status_code
        == HTTPStatus.BAD_REQUEST
    )


@pytest.mark.parametrize(
    ("failure", "status"),
    [
        (ModelHTTPError(429, "alphabetical"), 503),  # a rate limit
        (ModelHTTPError(529, "alphabetical"), 503),  # overloaded
        (ModelAPIError("alphabetical", "connection dropped"), 503),
        (
            ModelHTTPError(404, "alphabetical", {"error": "the customer's text"}),
            424,
        ),  # asking again won't help
        (ModelHTTPError(401, "alphabetical"), 424),
        (ModelHTTPError(400, "alphabetical", {"error": "the customer's text"}), 424),  # a rejected request
    ],
)
def test_a_failing_lab_says_whether_asking_again_may_work_and_quotes_nothing(
    failure: Exception, status: int, caplog: pytest.LogCaptureFixture
) -> None:
    with caplog.at_level(logging.WARNING):
        response = client(failing(failure)).post("/ask", json=body())
    assert response.status_code == status
    assert response.json() == {"error": type(failure).__name__}
    assert "customer" not in caplog.text
    assert "alphabetical" in caplog.text


def test_past_the_days_ceiling_nothing_is_asked() -> None:
    response = client(failing(AssertionError("asked")), per_day=0).post("/ask", json=body())
    assert response.status_code == HTTPStatus.TOO_MANY_REQUESTS


def test_the_ceiling_counts_a_block_at_a_time_and_starts_again_each_day() -> None:
    store, now = Store(), [DAY]
    ceiling = Ceiling(store, 2 * BLOCK, lambda: now[0])
    assert all(ceiling.take() for _ in range(2 * BLOCK))
    assert not ceiling.take()
    assert store.kept == {"2026-12-01": 2 * BLOCK}
    now[0] = DAY + timedelta(days=1)
    assert ceiling.take()
    assert store.kept["2026-12-02"] == BLOCK


def test_the_ceiling_is_shared_by_every_container_through_the_store() -> None:
    store = Store()
    first, second = Ceiling(store, BLOCK, lambda: DAY), Ceiling(store, BLOCK, lambda: DAY)
    assert first.take()
    assert not second.take()  # the first took the day's only block
