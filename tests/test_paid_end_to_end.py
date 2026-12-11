"""The paid service end to end, on this machine: a payment, an upload, and the chart, with the site calling
Gemma's server and ask's through their HTTP APIs. Gemma and the labs are stand-ins."""

import json
from collections import Counter
from datetime import UTC, datetime
from functools import partial
from http import HTTPStatus

import httpx2
import stripe
from pydantic_ai.messages import ModelMessage, ModelResponse, TextPart, UserPromptPart
from pydantic_ai.models.function import AgentInfo, FunctionModel
from stand_ins import BOUNDARY, PANEL, Store, candidates, form, panel_ranking, whitespace_tokenizer, words
from starlette.testclient import TestClient
from starlette.types import Receive, Scope, Send

from shannon_game.answers.engine import make_agent
from shannon_game.paid import ask, gemma, link, site, web
from shannon_game.paid.ask import Ceiling
from shannon_game.paid.job import PLACES
from shannon_game.paid.panel import QUESTIONS
from shannon_game.paid.site import Service, Settings
from shannon_game.samples import Cuts, Sample

SETTINGS = Settings(
    "whsec_test",
    "plink_test0123456789",
    live=False,
    support="help@example.com",
    origin="https://paid.example.com",
)
SESSION = "cs_test_e2eE2Ee2eE2Ee2e"
NOW = datetime(2026, 12, 1, 12, tzinfo=UTC)


def continuations(documents: list[Cuts]) -> list[list[list[Sample]]]:
    """In place of Gemma: eight different phrases at each cut."""
    return [
        [[Sample(f" alt{number} x{cut}", " and", -float(number)) for number in range(8)] for cut in cuts]
        for _, cuts in documents
    ]


def lab(name: str) -> FunctionModel:
    """In place of a lab: the panel model's ranking of the prompt's candidates, as JSON."""

    def reply(messages: list[ModelMessage], _info: AgentInfo) -> ModelResponse:
        (part,) = messages[0].parts
        assert isinstance(part, UserPromptPart)
        ranking = panel_ranking(name, candidates(str(part.content)))
        return ModelResponse(parts=[TextPart(json.dumps({"ranking": ranking}))])

    return FunctionModel(reply)


def test_a_payment_and_an_upload_make_a_chart_of_every_panel_model() -> None:
    sampled: list[int] = []

    def counted(documents: list[Cuts]) -> list[list[list[Sample]]]:
        sampled.append(len(documents))
        return continuations(documents)

    gemma_app = web.Hardened(gemma.make_app(counted))
    agents = {model.name: make_agent(lab(model.name)) for model in PANEL}
    ask_app = web.Hardened(ask.make_app(PANEL, agents, Ceiling(Store(), 10_000, lambda: NOW)))
    asked: Counter[str] = Counter()

    async def private(scope: Scope, receive: Receive, send: Send) -> None:
        """Modal's proxy, routing to the private servers by their address."""
        asked[scope["server"][0]] += 1
        await (gemma_app if scope["server"][0] == "gemma.test" else ask_app)(scope, receive, send)

    client = partial(httpx2.AsyncClient, transport=httpx2.ASGITransport(app=private))
    runner = site.remote(PANEL, lambda: "http://gemma.test", lambda: "http://ask.test", client)
    service = Service(SETTINGS, Store(), runner, whitespace_tokenizer("", ""), lambda: NOW)
    public = TestClient(web.Hardened(service.app()), follow_redirects=False)

    event = {
        "type": "checkout.session.completed",
        "livemode": False,
        "created": int(NOW.timestamp()),
        "data": {
            "object": {
                "object": "checkout.session",
                "id": SESSION,
                "payment_status": "paid",
                "payment_link": SETTINGS.payment_link,
            }
        },
    }
    payload = json.dumps(event)
    signature = stripe.WebhookSignature.generate_signature_header(payload, SETTINGS.webhook_secret)
    assert (
        public.post("/stripe", content=payload, headers={"stripe-signature": signature}).status_code
        == HTTPStatus.OK
    )
    texts = form(
        [("documents", "a.txt", words(3000).encode()), ("documents", "b.md", words(2000, 5000).encode())]
    )
    response = public.post(
        f"/j?session_id={SESSION}",
        content=texts,
        headers={"content-type": f"multipart/form-data; boundary={BOUNDARY.decode()}"},
    )
    assert response.status_code == HTTPStatus.SEE_OTHER
    assert service.thread is not None
    service.thread.join(60)

    page = public.get(f"/j?session_id={SESSION}").text
    assert "Your chart" in page, page
    assert sum(sampled) == PLACES
    assert asked["ask.test"] == QUESTIONS * len(PANEL)
    kept = service.job(site.hashed(SESSION))
    assert kept is not None
    assert kept.link is not None
    chart = link.parse(list(httpx2.QueryParams(kept.link).multi_items()))
    assert (chart.documents, chart.questions) == (2, QUESTIONS)
    assert list(chart.models.index) == [model.name for model in PANEL]
    assert chart.models.at["silent", "score"] == 0
    svg = public.get(f"/v1.svg?{kept.link}")
    assert svg.status_code == HTTPStatus.OK
    assert "alphabetical: score" in svg.text
