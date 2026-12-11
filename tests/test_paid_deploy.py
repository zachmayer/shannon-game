import httpx2
import modal
import pytest
from click.testing import CliRunner

from shannon_game import cli
from shannon_game.paid import APP

SITE = "https://site.example"


class Found:
    """modal.Server.from_name's server: its address, or NotFoundError before the first deploy."""

    def __init__(self, url: str | None) -> None:
        self.url = url

    def get_url(self) -> str | None:
        if self.url is None:
            msg = "No deployed app"
            raise modal.exception.NotFoundError(msg)
        return self.url


def check(monkeypatch: pytest.MonkeyPatch, url: str | None, status: str) -> tuple[int, list[str]]:
    """paid-idle's exit code, and the addresses it asked."""
    asked: list[str] = []

    def found(app: str, name: str) -> Found:
        assert (app, name) == (APP, "Site")
        return Found(url)

    def get(address: str, *, timeout: float) -> httpx2.Response:
        assert timeout > 0
        asked.append(address)
        return httpx2.Response(200, text=status, request=httpx2.Request("GET", address))

    monkeypatch.setattr(modal.Server, "from_name", found)
    monkeypatch.setattr(httpx2, "get", get)
    return CliRunner().invoke(cli.main, ["paid-idle"]).exit_code, asked


@pytest.mark.parametrize(("status", "code"), [("idle", 0), ("running", 1)])
def test_a_deploy_waits_while_a_run_is_under_way(
    monkeypatch: pytest.MonkeyPatch, status: str, code: int
) -> None:
    assert check(monkeypatch, SITE, status) == (code, [f"{SITE}/status"])


def test_the_first_deploy_has_no_run_to_wait_for(monkeypatch: pytest.MonkeyPatch) -> None:
    assert check(monkeypatch, None, "running") == (0, [])
