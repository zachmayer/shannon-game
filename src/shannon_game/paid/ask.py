"""The labs' only caller: POST /ask puts one question to one panel model. It holds the labs' keys, which
nothing else in the service does, and it asks no more than a_day questions a day, whoever sends them. Modal's
proxy lets in only requests with the workspace's proxy token: the site's."""

import asyncio
import json
import threading
from collections.abc import Callable
from dataclasses import asdict
from datetime import datetime
from http import HTTPStatus
from typing import Any, Protocol

from pydantic_ai import Agent
from pydantic_ai.exceptions import ModelAPIError, ModelHTTPError
from starlette.applications import Starlette
from starlette.exceptions import HTTPException
from starlette.requests import Request
from starlette.responses import JSONResponse
from starlette.routing import Route

from shannon_game.answers import engine
from shannon_game.closed import ClosedModel
from shannon_game.paid import web
from shannon_game.paid.panel import QUESTIONS
from shannon_game.questions import WRITTEN

RUNS_A_DAY = 10  # of all customers' jobs
BLOCK = 100  # questions counted at a time
MOST_BODY = 64 * 1024
MOST_PROMPT = 8_000  # characters: a passage of 900 and ten candidates, with room to spare
MOST_CANDIDATE = 400


def a_day(models: int) -> int:
    """The questions a day may ask: RUNS_A_DAY runs of a panel of this many models, and a tenth more for
    questions asked again."""
    return RUNS_A_DAY * QUESTIONS * models * 11 // 10


class Store(Protocol):
    """What the ceiling uses of a modal.Dict."""

    def get(self, key: str, default: int) -> int: ...
    def put(self, key: str, value: int) -> bool: ...


class Ceiling:
    """At most `per_day` questions a UTC day, counted in a store that outlives the container. The count is
    taken BLOCK at a time, so the store is touched once a block."""

    def __init__(self, store: Store, per_day: int, now: Callable[[], datetime]) -> None:
        self.store, self.per_day, self.now = store, per_day, now
        self.day, self.left = "", 0
        self.lock = threading.Lock()

    def take(self) -> bool:
        """Whether one more question may be asked today, counting it if so."""
        with self.lock:
            today = f"{self.now():%Y-%m-%d}"
            if today != self.day:
                self.day, self.left = today, 0
            if self.left == 0:
                used = self.store.get(today, 0)
                if used + BLOCK > self.per_day:
                    return False
                self.store.put(today, used + BLOCK)
                self.left = BLOCK
            self.left -= 1
            return True


def question(data: Any, models: dict[str, ClosedModel]) -> tuple[ClosedModel, str, list[str]]:  # noqa: ANN401 -- parsed JSON, checked here
    """The model, prompt and candidates a request names. HTTPException 400 for anything else."""
    if not (
        isinstance(data, dict)
        and set(data) == {"model", "prompt", "shown"}
        and data["model"] in models
        and isinstance(data["prompt"], str)
        and len(data["prompt"]) <= MOST_PROMPT
        and isinstance(data["shown"], list)
        and len(data["shown"]) == WRITTEN + 2
        and all(isinstance(shown, str) and 0 < len(shown) <= MOST_CANDIDATE for shown in data["shown"])
        and len(set(data["shown"])) == WRITTEN + 2
    ):
        raise HTTPException(400)
    return models[data["model"]], data["prompt"], data["shown"]


def make_app(models: list[ClosedModel], agents: dict[str, Agent[None, str]], ceiling: Ceiling) -> Starlette:
    """The app: the panel's models, an agent for each, and the day's ceiling."""
    by_name = {model.name: model for model in models}

    async def ask(request: Request) -> JSONResponse:
        """{"ranking": the candidates, best first, or null, "usage": the tokens}. 429 once the day's ceiling
        is reached. If the lab's API fails, the type of the failure: 503 if asking again may work, after a
        rate limit, a failing server or a dropped connection, and 424 if not. A rejected request is a failure,
        not an answer, as in the benchmark: Anthropic rejects one when its spend limit is reached, so scoring
        it zero would turn a capped lab into a row of zeros."""
        try:
            data = json.loads(await web.body(request, MOST_BODY))
        except json.JSONDecodeError:
            raise HTTPException(400) from None
        model, prompt, shown = question(data, by_name)
        if not await asyncio.to_thread(ceiling.take):
            return JSONResponse({"error": "the day's ceiling"}, status_code=429)
        try:
            answer = await engine.ask(agents[model.name], prompt, shown)
        except ModelAPIError as failure:  # its message may quote the question: it goes back by its type alone
            status = failure.status_code if isinstance(failure, ModelHTTPError) else None
            web.LOG.warning("%s %s from %s", type(failure).__name__, status, model.name)
            again = (
                status is None
                or status == HTTPStatus.TOO_MANY_REQUESTS
                or status >= HTTPStatus.INTERNAL_SERVER_ERROR
            )
            status = HTTPStatus.SERVICE_UNAVAILABLE if again else HTTPStatus.FAILED_DEPENDENCY
            return JSONResponse({"error": type(failure).__name__}, status_code=status)
        return JSONResponse({"ranking": answer.ranking, "usage": asdict(answer.usage)})

    return Starlette(routes=[Route("/ask", ask, methods=["POST"])])
