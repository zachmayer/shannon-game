import logging
from http import HTTPStatus

import pytest
from starlette.applications import Starlette
from starlette.requests import Request
from starlette.responses import PlainTextResponse
from starlette.routing import Route
from starlette.testclient import TestClient

from shannon_game.paid import web


async def fine(_request: Request) -> PlainTextResponse:
    return PlainTextResponse("fine")


async def broken(_request: Request) -> PlainTextResponse:
    msg = "the customer's secret text"
    raise RuntimeError(msg)


CLIENT = TestClient(
    web.Hardened(Starlette(routes=[Route("/fine", fine), Route("/broken", broken)])),
    raise_server_exceptions=False,
)


def test_every_response_keeps_its_page_to_itself() -> None:
    for response in (CLIENT.get("/fine"), CLIENT.get("/nowhere"), CLIENT.get("/broken")):
        assert response.headers["content-security-policy"].startswith("default-src 'none'")
        assert response.headers["referrer-policy"] == "no-referrer"
        assert response.headers["x-content-type-options"] == "nosniff"


def test_an_error_is_logged_by_its_type_and_path_alone(caplog: pytest.LogCaptureFixture) -> None:
    with caplog.at_level(logging.ERROR):
        response = CLIENT.get("/broken?session_id=cs_test_secret")
    assert response.status_code == HTTPStatus.INTERNAL_SERVER_ERROR
    assert "secret" not in response.text
    assert "RuntimeError at /broken" in caplog.text
    assert "secret" not in caplog.text
