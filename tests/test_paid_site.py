import asyncio
import hashlib
import json
import logging
import threading
from dataclasses import replace
from datetime import UTC, datetime, timedelta
from html import unescape
from http import HTTPStatus
from typing import Any

import httpx2
import pandas as pd
import pytest
import stripe
from stand_ins import BOUNDARY, Store, form, whitespace_tokenizer, words
from starlette.testclient import TestClient

from shannon_game.paid import link, site, web
from shannon_game.paid.ask import RUNS_A_DAY
from shannon_game.paid.job import Corpus, Failed
from shannon_game.paid.link import Chart
from shannon_game.paid.site import CUT_OFF, Job, Service, Settings

SETTINGS = Settings(
    "whsec_test",
    "plink_test0123456789",
    live=False,
    support="help@example.com",
    origin="https://paid.example.com",
)
SESSION = "cs_test_a1B2c3D4e5F6g7H8i9"
HERE = f"/j?session_id={SESSION}"
KEY = hashlib.sha256(SESSION.encode()).hexdigest()
PAID = datetime(2026, 12, 1, 12, tzinfo=UTC)
TEXT = words(3000).encode()
CHART = Chart(
    "2026-11",
    1,
    200,
    pd.DataFrame(
        {"lab": ["Anthropic"], "usd_per_1000": [1.5], "score": [0.5], "low": [0.45], "high": [0.55]},
        index=["claude-x"],
    ),
)


class Setup:
    """The site, with a clock, a store, and a runner that runs as each test says."""

    def __init__(self) -> None:
        self.now = PAID
        self.store = Store()
        self.outcomes: list[Chart | Exception] = []  # what each run ends in: CHART once these run out
        self.go = threading.Event()  # set: runs end
        self.go.set()
        self.service = Service(
            SETTINGS, self.store, self.runner, whitespace_tokenizer("", ""), lambda: self.now
        )
        self.client = TestClient(web.Hardened(self.service.app()), follow_redirects=False)

    async def runner(self, _corpus: Corpus, progress: Any) -> Chart:  # noqa: ANN401 -- the site's callback
        progress("Gemma 4 has written alternatives at 30 of 300 places")
        while not self.go.is_set():
            await asyncio.sleep(0.01)
        outcome = self.outcomes.pop(0) if self.outcomes else CHART
        if isinstance(outcome, Exception):
            raise outcome
        return outcome

    def deliver(self, *, session: str = SESSION, **changes: Any) -> httpx2.Response:  # noqa: ANN401 -- the event's fields
        """Stripe's webhook, sending a paid checkout of the Payment Link, with any field changed."""
        checkout = {
            "object": "checkout.session",
            "id": session,
            "payment_status": "paid",
            "payment_link": SETTINGS.payment_link,
            **changes.pop("checkout", {}),
        }
        event = {
            "id": "evt_test",
            "object": "event",
            "type": "checkout.session.completed",
            "livemode": False,
            "created": int(self.now.timestamp()),
            "data": {"object": checkout},
            **changes,
        }
        payload = json.dumps(event)
        secret = changes.get("secret", SETTINGS.webhook_secret)
        header = stripe.WebhookSignature.generate_signature_header(payload, secret)
        return self.client.post("/stripe", content=payload, headers={"stripe-signature": header})

    def upload(self, *files: bytes, session: str = SESSION) -> httpx2.Response:
        body = form([("documents", f"{number}.txt", data) for number, data in enumerate(files or (TEXT,))])
        content_type = f"multipart/form-data; boundary={BOUNDARY.decode()}"
        return self.client.post(
            f"/j?session_id={session}", content=body, headers={"content-type": content_type}
        )

    def finish(self) -> None:
        """Wait for the run under way to end."""
        self.go.set()
        assert self.service.thread is not None
        self.service.thread.join(10)
        assert not self.service.thread.is_alive()

    def job(self, key: str = KEY) -> Job:
        return Job(**self.store.kept[key])

    def page(self, url: str = HERE) -> str:
        response = self.client.get(url)
        assert response.status_code == HTTPStatus.OK
        assert response.headers["cache-control"] == "no-store"
        return response.text


@pytest.fixture
def setup() -> Setup:
    return Setup()


def test_a_paid_checkout_opens_a_job_kept_under_a_hash_whose_page_takes_an_upload(setup: Setup) -> None:
    assert setup.deliver().status_code == HTTPStatus.OK
    assert setup.store.kept == {KEY: {**vars(Job(PAID)), "runs": ()}}
    assert SESSION not in repr(setup.store.kept)
    page = setup.page()
    assert f'<form method="post" action="{HERE}" enctype="multipart/form-data">' in page
    assert "Upload 1 to 50 plain-text files" in page
    assert "help@example.com" in page


def test_a_job_opens_once_however_often_stripe_sends_it(setup: Setup) -> None:
    setup.deliver()
    setup.now += timedelta(hours=1)
    setup.deliver()
    assert setup.job().paid == PAID


@pytest.mark.parametrize(
    "changes",
    [
        {"secret": "whsec_another"},
        {"type": "checkout.session.expired"},
        {"livemode": True},
        {"created": int((PAID - timedelta(days=8)).timestamp())},
        {"checkout": {"payment_status": "unpaid"}},
        {"checkout": {"payment_link": "plink_another012345"}},
        {"checkout": {"object": "payment_intent"}},
        {"session": "cs_live_a1B2c3D4e5F6g7H8i9"},
        {"session": "cs_test_<script>"},
    ],
)
def test_only_a_signed_paid_checkout_of_the_payment_link_in_the_past_week_opens_a_job(
    setup: Setup, changes: dict[str, Any]
) -> None:
    setup.deliver(**changes)
    assert setup.store.kept == {}


def test_a_forged_event_is_refused(setup: Setup) -> None:
    assert setup.deliver(secret="whsec_forged").status_code == HTTPStatus.BAD_REQUEST


def test_a_payment_that_clears_later_opens_its_job_then(setup: Setup) -> None:
    setup.deliver(checkout={"payment_status": "unpaid"})
    assert setup.store.kept == {}
    setup.deliver(type="checkout.session.async_payment_succeeded")
    assert KEY in setup.store.kept


def test_a_page_waits_a_minute_for_stripe_then_says_where_to_write(setup: Setup) -> None:
    page = setup.page()
    assert "Confirming your payment" in page
    assert f'content="5; url={HERE}&amp;waited=1"' in page
    page = setup.page(f"{HERE}&waited={site.WAITS}")
    assert "We can't find this payment" in unescape(page)
    assert 'href="mailto:help@example.com"' in page
    assert "refresh" not in page


@pytest.mark.parametrize(
    "session", ["", "cs_test_short", "cs_live_a1B2c3D4e5F6g7H8i9", "cs_test_a1B2c3D4e5F6g7H8i9%3Cscript%3E"]
)
def test_a_page_for_a_session_stripe_wouldnt_send_here_is_not_found(setup: Setup, session: str) -> None:
    assert setup.client.get(f"/j?session_id={session}").status_code == HTTPStatus.NOT_FOUND


def test_an_upload_runs_while_its_page_shows_how_its_going_then_the_chart(setup: Setup) -> None:
    setup.deliver()
    setup.go.clear()
    response = setup.upload()
    assert response.status_code == HTTPStatus.SEE_OTHER
    assert response.headers["location"] == HERE
    page = setup.page()
    assert "Your run is under way" in page
    assert "Gemma 4 has written alternatives at 30 of 300 places" in page
    assert '<meta http-equiv="refresh" content="10">' in page
    setup.finish()
    page = setup.page()
    address = f"https://paid.example.com/v1.svg?{link.query(CHART)}".replace("&", "&amp;")
    assert f'<img src="{address}"' in page
    assert "This page forgets your job on December 8" in page
    assert setup.job() == Job(PAID, runs=(PAID,), link=link.query(CHART), finished=PAID)


def test_a_charts_link_draws_it_for_anyone_and_its_svg_holds_the_link(setup: Setup) -> None:
    response = setup.client.get(f"/v1.svg?{link.query(CHART)}")
    assert response.status_code == HTTPStatus.OK
    assert response.headers["content-type"] == "image/svg+xml"
    assert response.headers["cache-control"] == "public, max-age=86400"
    assert response.headers["content-security-policy"].startswith("default-src 'none'")
    source = f"https://paid.example.com/v1.svg?{link.query(CHART)}".replace("&", "&amp;")
    assert f"<dc:source>{source}</dc:source>" in response.text
    assert setup.client.get("/v1.svg?set=2026-11&d=1").status_code == HTTPStatus.BAD_REQUEST


def test_text_with_too_few_places_runs_nothing_and_counts_nothing(setup: Setup) -> None:
    setup.deliver()
    response = setup.upload(words(500).encode())
    assert response.status_code == HTTPStatus.UNPROCESSABLE_ENTITY
    assert "Your files have room for" in response.text
    assert setup.job().runs == ()
    assert setup.upload().status_code == HTTPStatus.SEE_OTHER  # the slot is free
    setup.finish()


@pytest.mark.parametrize("data", [b"abc\x00def", b"caf\xe9 in Latin-1"])
def test_files_that_cant_be_read_run_nothing_and_count_nothing(setup: Setup, data: bytes) -> None:
    setup.deliver()
    response = setup.upload(data)
    assert response.status_code == HTTPStatus.BAD_REQUEST
    assert "We couldn't read your files" in unescape(response.text)
    assert setup.job().runs == ()
    assert setup.service.running is None


def test_a_failed_run_says_why_and_takes_another_upload_free(setup: Setup) -> None:
    setup.deliver()
    setup.outcomes.append(Failed("Gemma's alternatives made 3 of the 200 questions a chart needs."))
    setup.upload()
    setup.finish()
    page = unescape(setup.page())
    assert "Your last run failed.</strong> Gemma's alternatives made 3 of the 200 questions" in page
    assert '<form method="post"' in page
    setup.upload()
    setup.finish()
    assert setup.job().link == link.query(CHART)
    assert setup.job().runs == (PAID, PAID)


def test_an_unexpected_failure_is_kept_and_logged_by_its_type_alone(
    setup: Setup, caplog: pytest.LogCaptureFixture
) -> None:
    setup.deliver()
    setup.outcomes.append(RuntimeError("the customer's own words"))
    with caplog.at_level(logging.ERROR):
        setup.upload()
        setup.finish()
    assert "Something went wrong (RuntimeError)." in setup.page()
    assert "run failed: RuntimeError" in caplog.text
    assert "customer" not in caplog.text


def test_a_payment_runs_three_times_a_day_for_a_week(setup: Setup) -> None:
    setup.deliver()
    for _ in range(site.RUNS_A_JOB_A_DAY):
        setup.outcomes.append(Failed("It ran out of time."))
        setup.upload()
        setup.finish()
    assert setup.upload().status_code == HTTPStatus.SEE_OTHER
    assert len(setup.job().runs) == site.RUNS_A_JOB_A_DAY
    page = setup.page()
    assert "Your last run failed.</strong> It ran out of time." in page  # still said, beside the limit
    assert "This payment has had 3 runs today" in page
    setup.now += timedelta(days=1)
    assert '<form method="post"' in setup.page()
    setup.now = PAID + site.WEEK
    assert "This payment's week of runs ended on December 8." in unescape(setup.page())


def test_the_service_takes_at_most_its_days_runs_in_all(setup: Setup) -> None:
    setup.deliver()
    setup.store.kept["other"] = vars(Job(PAID, runs=(PAID,) * RUNS_A_DAY))
    assert "all the runs it takes in a day" in setup.page()


def test_one_run_goes_at_a_time(setup: Setup) -> None:
    setup.deliver()
    other = "cs_test_z9Y8x7W6v5U4t3S2r1"
    setup.deliver(session=other)
    setup.go.clear()
    setup.upload()
    page = setup.page(f"/j?session_id={other}")
    assert "Another run is under way" in page
    assert '<meta http-equiv="refresh" content="30">' in page
    assert setup.upload(session=other).status_code == HTTPStatus.SEE_OTHER
    assert setup.job(hashlib.sha256(other.encode()).hexdigest()).runs == ()
    setup.finish()


def test_a_finished_job_takes_no_more_uploads(setup: Setup) -> None:
    setup.deliver()
    setup.upload()
    setup.finish()
    assert setup.upload().status_code == HTTPStatus.SEE_OTHER
    assert len(setup.job().runs) == 1


def test_each_job_is_forgotten_a_week_after_it_finished_or_else_a_week_after_its_payment(
    setup: Setup,
) -> None:
    week = site.WEEK
    setup.now = PAID + week
    setup.store.kept = {
        "finished a week ago": vars(Job(PAID - week, finished=PAID)),
        "finished six days ago": vars(Job(PAID - week, finished=PAID + timedelta(days=1))),
        "paid a week ago": vars(Job(PAID)),
        "paid six days ago": vars(Job(PAID + timedelta(days=1))),
        "running": vars(Job(PAID - week, running=True)),
    }
    setup.service.sweep()
    assert set(setup.store.kept) == {"finished six days ago", "paid six days ago", "running"}


def test_an_upload_that_read_its_job_before_its_run_finished_claims_no_second_run(setup: Setup) -> None:
    setup.deliver()
    setup.upload()
    setup.finish()
    assert not setup.service.claim(KEY)
    assert setup.service.running is None


def test_the_sweep_spares_a_job_whose_upload_is_being_read(setup: Setup) -> None:
    setup.deliver()
    setup.now = PAID + site.WEEK - timedelta(seconds=1)
    assert setup.service.claim(KEY)
    setup.now = PAID + site.WEEK
    setup.service.sweep()
    assert KEY in setup.store.kept
    setup.service.release()
    setup.service.sweep()
    assert KEY not in setup.store.kept


def test_a_chart_whose_link_its_own_route_would_refuse_fails_the_run(setup: Setup) -> None:
    setup.deliver()
    setup.outcomes.append(replace(CHART, models=CHART.models.assign(usd_per_1000=0.0)))
    setup.upload()
    setup.finish()
    assert setup.job().link is None
    assert setup.job().failed == "Something went wrong (ValueError)."


def test_a_chart_asked_for_while_another_is_drawn_is_refused_for_now(setup: Setup) -> None:
    url = f"{link.PATH}?{link.query(CHART)}"
    with setup.service.drawing:
        busy = setup.client.get(url)
    assert busy.status_code == HTTPStatus.SERVICE_UNAVAILABLE
    assert busy.headers["retry-after"] == "2"
    assert setup.client.get(url).status_code == HTTPStatus.OK


def test_the_status_says_whether_a_run_is_under_way(setup: Setup) -> None:
    setup.deliver()
    assert setup.client.get("/status").text == "idle"
    setup.go.clear()
    setup.upload()
    assert setup.client.get("/status").text == "running"
    setup.finish()
    assert setup.client.get("/status").text == "idle"


def test_a_run_a_restart_cut_off_failed(setup: Setup) -> None:
    setup.store.kept = {"cut off": vars(Job(PAID, runs=(PAID,), running=True)), "idle": vars(Job(PAID))}
    setup.service.recover()
    assert setup.job("cut off") == Job(PAID, runs=(PAID,), failed=CUT_OFF)
    assert setup.job("idle") == Job(PAID)
    setup.deliver()
    setup.go.clear()
    setup.upload()
    setup.service.cut_off()
    assert setup.job().failed == CUT_OFF
    setup.finish()


def test_the_settings_are_whole_and_well_formed_or_name_whats_wrong() -> None:
    environ = {
        "STRIPE_WEBHOOK_SECRET": "whsec_abc",
        "STRIPE_PAYMENT_LINK": "plink_1AbCdEfGhIjKlMn",
        "STRIPE_LIVE": "true",
        "SUPPORT_EMAIL": "help@example.com",
        "SITE_ORIGIN": "https://paid.example.com",
    }
    assert site.settings(environ) == Settings(
        "whsec_abc",
        "plink_1AbCdEfGhIjKlMn",
        live=True,
        support="help@example.com",
        origin="https://paid.example.com",
    )
    with pytest.raises(KeyError):
        site.settings({**environ, "STRIPE_LIVE": "yes"})
    with pytest.raises(ValueError, match=r"^malformed: STRIPE_WEBHOOK_SECRET, SITE_ORIGIN$"):
        site.settings({**environ, "STRIPE_WEBHOOK_SECRET": "sk_live_secret", "SITE_ORIGIN": "https://x.com/"})


def replies(*statuses: int) -> httpx2.AsyncClient:
    """A client whose server replies with each status in turn, and {"ok": true} with a 200."""
    left = list(statuses)

    def reply(_request: httpx2.Request) -> httpx2.Response:
        status = left.pop(0)
        return httpx2.Response(status, json={"ok": True} if status == HTTPStatus.OK else {})

    return httpx2.AsyncClient(transport=httpx2.MockTransport(reply))


def test_a_private_server_is_asked_again_while_it_starts(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(site, "FIRST_WAIT", 0.0)
    assert asyncio.run(site.post(replies(503, 502, 504, 200), "http://ask.test/ask", {})) == {"ok": True}


@pytest.mark.parametrize(
    ("status", "said"),
    [(429, "all the questions it may today"), (424, "asking again won't fix")],
)
def test_the_days_ceiling_and_a_refusing_lab_fail_the_run_saying_so(status: int, said: str) -> None:
    with pytest.raises(Failed, match=said):
        asyncio.run(site.post(replies(status), "http://ask.test/ask", {}))


def test_any_other_status_fails_the_run() -> None:
    with pytest.raises(httpx2.HTTPStatusError):
        asyncio.run(site.post(replies(400), "http://ask.test/ask", {}))
