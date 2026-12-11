"""The public service, in one container that is always on. Its routes:

- POST /stripe: Stripe's webhook. A paid checkout of the Payment Link opens a job, kept under a hash of its
  session's ID. Nothing else about the buyer is kept.
- GET /j?session_id=…: the job page, where Stripe sends the buyer. It shows the upload form, a run's progress,
  or the chart.
- POST /j?session_id=…: the upload. A run starts in a thread of this container, so a closed tab doesn't end
  it.
- GET /v1.svg?…: the chart its link describes.

One run goes at a time, and at most RUNS_A_DAY a day. A payment's runs go until one works, three a day, for a
week. Its job is forgotten a week after it finished, or a week after the payment if it never did."""

import asyncio
import functools
import hashlib
import json
import re
import threading
import time
from collections.abc import Awaitable, Callable, Iterable, Mapping
from dataclasses import asdict, dataclass, replace
from datetime import UTC, datetime, timedelta
from html import escape
from http import HTTPStatus
from typing import Any, Protocol

import httpx2
import stripe
from multipart import parse_options_header
from starlette.applications import Starlette
from starlette.exceptions import HTTPException
from starlette.requests import Request
from starlette.responses import HTMLResponse, PlainTextResponse, RedirectResponse, Response
from starlette.routing import Route
from tokenizers import Tokenizer

from shannon_game.closed import ClosedModel, Usage
from shannon_game.paid import job, link, web
from shannon_game.paid.ask import RUNS_A_DAY
from shannon_game.paid.job import PLACES, Corpus, Failed, Reply
from shannon_game.paid.link import Chart
from shannon_game.paid.panel import QUESTIONS
from shannon_game.paid.upload import FIELD, MAX_BODY, MAX_FILES, read_corpus
from shannon_game.samples import Sample

WEEK = timedelta(days=7)
RUN = timedelta(minutes=45)
RUNS_A_JOB_A_DAY = 3
WAITS = 12  # refreshes of "confirming your payment", five seconds apart
SESSION = re.compile(r"cs_(test|live)_[A-Za-z0-9]{10,240}")
PAYMENT_LINK = re.compile(r"plink_[A-Za-z0-9]{10,240}")
ORIGIN = re.compile(r"https://[a-z0-9.-]{1,253}")  # no port, path or trailing slash
EMAIL = re.compile(r"[A-Za-z0-9._%+-]{1,64}@[A-Za-z0-9.-]{1,253}\.[A-Za-z]{2,}")
PAID = ("checkout.session.completed", "checkout.session.async_payment_succeeded")
MOST_EVENT = 256 * 1024
SWEEP = 3600  # seconds between sweeps
CUT_OFF = "The service restarted while it ran."
# A private server starting, restarting or failing, or a lab failing for now
RETRIED = {HTTPStatus.BAD_GATEWAY, HTTPStatus.SERVICE_UNAVAILABLE, HTTPStatus.GATEWAY_TIMEOUT}
BOUNDARY = 70  # RFC 2046's longest
FIRST_WAIT, LONGEST_WAIT = 1.0, 60.0  # seconds between tries


@dataclass(frozen=True)
class Settings:
    webhook_secret: str  # Stripe's signing secret for this endpoint: whsec_…
    payment_link: str  # the Payment Link's ID: plink_…
    live: bool  # whether its payments are real: Stripe's livemode
    support: str  # the address a customer writes to
    origin: str  # this site's address: https://…


def settings(environ: Mapping[str, str]) -> Settings:
    """The site's settings, from its Modal Secret: STRIPE_WEBHOOK_SECRET, STRIPE_PAYMENT_LINK, STRIPE_LIVE
    (true or false), SUPPORT_EMAIL and SITE_ORIGIN. KeyError or ValueError, which names the setting but not
    its value, if one is missing or malformed."""
    found = Settings(
        environ["STRIPE_WEBHOOK_SECRET"],
        environ["STRIPE_PAYMENT_LINK"],
        {"true": True, "false": False}[environ["STRIPE_LIVE"]],
        environ["SUPPORT_EMAIL"],
        environ["SITE_ORIGIN"],
    )
    checks = {
        "STRIPE_WEBHOOK_SECRET": found.webhook_secret.startswith("whsec_"),
        "STRIPE_PAYMENT_LINK": PAYMENT_LINK.fullmatch(found.payment_link),
        "SUPPORT_EMAIL": EMAIL.fullmatch(found.support),
        "SITE_ORIGIN": ORIGIN.fullmatch(found.origin),
    }
    if wrong := [name for name, passed in checks.items() if not passed]:
        msg = f"malformed: {', '.join(wrong)}"
        raise ValueError(msg)
    return found


@dataclass(frozen=True)
class Job:
    """A payment's job, as the store keeps it."""

    paid: datetime
    runs: tuple[datetime, ...] = ()  # when each run started
    running: bool = False
    link: str | None = None  # the chart's query, once a run works
    finished: datetime | None = None
    failed: str | None = None  # why the last run failed, in sentences for the customer


class Store(Protocol):
    """What the site uses of a modal.Dict."""

    def get(self, key: str) -> dict[str, Any] | None: ...
    def put(self, key: str, value: dict[str, Any], *, skip_if_exists: bool = False) -> bool: ...
    def pop(self, key: str) -> Any: ...  # noqa: ANN401 -- what was kept
    def items(self) -> Iterable[tuple[str, dict[str, Any]]]: ...


# A run of a customer's corpus, which reports its progress: the chart.
Runner = Callable[[Corpus, Callable[[str], None]], Awaitable[Chart]]


@dataclass
class Running:
    key: str
    started: datetime
    progress: str = "Starting"


def hashed(session: str) -> str:
    """A job's key: the hash of its session's ID, so the store doesn't hold an ID that Stripe can look up."""
    return hashlib.sha256(session.encode()).hexdigest()


class Service:
    """The site: its settings, the jobs' store, what runs a job, Gemma's tokenizer, and a clock."""

    def __init__(
        self,
        settings: Settings,
        jobs: Store,
        runner: Runner,
        tokenizer: Tokenizer,
        now: Callable[[], datetime],
    ) -> None:
        self.settings, self.jobs, self.runner, self.tokenizer, self.now = (
            settings,
            jobs,
            runner,
            tokenizer,
            now,
        )
        self.lock = threading.Lock()  # around self.running and every change to a job
        self.running: Running | None = None  # the one run under way
        self.thread: threading.Thread | None = None  # the last run's
        self.drawn = functools.lru_cache(maxsize=64)(self.draw)
        self.drawing = threading.Lock()  # one chart drawn at a time

    # The store

    def job(self, key: str) -> Job | None:
        kept = self.jobs.get(key)
        return None if kept is None else Job(**kept)

    def change(self, key: str, change: Callable[[Job], Job]) -> None:
        with self.lock:
            kept = self.job(key)
            if kept is not None:
                self.jobs.put(key, asdict(change(kept)))

    def open(self, session: str, paid: datetime) -> None:
        """A paid checkout's job, if it hasn't one."""
        self.jobs.put(hashed(session), asdict(Job(paid)), skip_if_exists=True)

    def runs_today(self) -> int:
        today = self.now().date()
        return sum(run.date() == today for _, kept in self.jobs.items() for run in Job(**kept).runs)

    def recover(self) -> None:
        """At start: a run the store thinks is under way was cut off."""
        for key, kept in list(self.jobs.items()):
            if kept["running"]:
                self.change(key, lambda cut: replace(cut, running=False, failed=CUT_OFF))

    def cut_off(self) -> None:
        """At exit: the run under way is cut off."""
        if (running := self.running) is not None:
            self.change(running.key, lambda cut: replace(cut, running=False, failed=CUT_OFF))

    def sweep(self) -> None:
        """Forget each job a week after it finished, or a week after its payment if it never did. Not the one
        whose upload is being read, which has claimed the run's slot but isn't yet running."""
        now = self.now()
        for key, kept in list(self.jobs.items()):
            done = Job(**kept)
            with self.lock:
                claimed = self.running is not None and self.running.key == key
                if not claimed and not done.running and now >= (done.finished or done.paid) + WEEK:
                    self.jobs.pop(key)

    def sweep_forever(self) -> None:
        while True:
            try:
                self.sweep()
            except Exception as error:  # noqa: BLE001 -- logged, and the next sweep tries again
                web.LOG.error("sweep failed: %s", type(error).__name__)
            time.sleep(SWEEP)

    # A run

    def refusal(self, kept: Job) -> str | None:
        """Why the job can't run now, for its page: None if it can."""
        now = self.now()
        if self.running is not None:
            return "Another run is under way. This page will refresh until it's done."
        if now >= kept.paid + WEEK:
            return f"This payment's week of runs ended on {kept.paid + WEEK:%B %-d}."
        if sum(run.date() == now.date() for run in kept.runs) >= RUNS_A_JOB_A_DAY:
            return f"This payment has had {RUNS_A_JOB_A_DAY} runs today. Upload again from midnight UTC."
        if self.runs_today() >= RUNS_A_DAY:
            return "The service has had all the runs it takes in a day. Upload again from midnight UTC."
        return None

    def claim(self, key: str) -> bool:
        """Take the one run's slot for the key, if it's free and the job may run: read afresh under the lock,
        so a run that has just finished the job can't be followed by a second."""
        with self.lock:
            if self.running is not None:
                return False
            kept = self.job(key)
            if kept is None or kept.link is not None or self.refusal(kept) is not None:
                return False
            self.running = Running(key, self.now())
            return True

    def release(self) -> None:
        with self.lock:
            self.running = None

    def progress(self, text: str) -> None:
        with self.lock:
            if self.running is not None:
                self.running.progress = text

    def start(self, key: str, corpus: Corpus) -> None:
        """Count the run, and start it in a thread of its own, which holds the slot until it's done."""
        started = self.now()
        self.change(
            key, lambda before: replace(before, runs=(*before.runs, started), running=True, failed=None)
        )
        self.thread = threading.Thread(target=self.run, args=(key, corpus), daemon=True)
        self.thread.start()

    def run(self, key: str, corpus: Corpus) -> None:
        """A run, to its end: the chart's link, or why it failed. Then the slot is free."""
        try:
            chart = asyncio.run(self.timed(corpus))
            found = link.query(chart)
            # ValueError for a link the chart's route would refuse, which would end the job with no chart
            link.parse(list(httpx2.QueryParams(found).multi_items()))
            done = self.now()
            self.change(key, lambda ran: replace(ran, running=False, link=found, finished=done))
        except Failed as failure:
            self.failed(key, str(failure))
        except TimeoutError:
            self.failed(key, "It ran out of time.")
        except Exception as error:  # noqa: BLE001 -- recorded by its type alone: its message may quote the text
            web.LOG.error("run failed: %s", type(error).__name__)
            self.failed(key, f"Something went wrong ({type(error).__name__}).")
        finally:
            self.release()

    def failed(self, key: str, why: str) -> None:
        self.change(key, lambda ran: replace(ran, running=False, failed=why))

    async def timed(self, corpus: Corpus) -> Chart:
        async with asyncio.timeout(RUN.total_seconds()):
            return await self.runner(corpus, self.progress)

    # The pages

    def session(self, request: Request) -> str:
        """The page's session's ID. 404 for one Stripe wouldn't send here."""
        session = request.query_params.get("session_id", "")
        prefix = "cs_live_" if self.settings.live else "cs_test_"
        if not (SESSION.fullmatch(session) and session.startswith(prefix)):
            raise HTTPException(404)
        return session

    def paid(self, event: Any) -> str | None:  # noqa: ANN401 -- Stripe's event, signed
        """The session's ID, if the event is a paid checkout of this Payment Link in the past week."""
        session = event.get("data", {}).get("object", {})
        created = event.get("created")
        prefix = "cs_live_" if self.settings.live else "cs_test_"
        if (
            event.get("type") in PAID
            and event.get("livemode") is self.settings.live
            and session.get("object") == "checkout.session"
            and session.get("payment_status") == "paid"
            and session.get("payment_link") == self.settings.payment_link
            and isinstance(session.get("id"), str)
            and SESSION.fullmatch(session["id"])
            and session["id"].startswith(prefix)
            and isinstance(created, int)
            and self.now() - datetime.fromtimestamp(created, UTC) < WEEK
        ):
            return session["id"]
        return None

    async def webhook(self, request: Request) -> Response:
        payload = await web.body(request, MOST_EVENT)
        try:
            stripe.WebhookSignature.verify_header(
                payload,
                request.headers.get("stripe-signature"),
                self.settings.webhook_secret,
                stripe.Webhook.DEFAULT_TOLERANCE,
            )
            event = json.loads(payload)
        except (stripe.SignatureVerificationError, UnicodeDecodeError, json.JSONDecodeError):
            raise HTTPException(400) from None
        if isinstance(event, dict) and (session := self.paid(event)) is not None:
            await asyncio.to_thread(self.open, session, datetime.fromtimestamp(event["created"], UTC))
        return Response(status_code=200)

    def job_page(self, request: Request) -> Response:
        session = self.session(request)
        key = hashed(session)
        kept = self.job(key)
        here = f"/j?session_id={session}"
        if kept is None:
            waited = request.query_params.get("waited", "0")
            waited = int(waited) if waited in {str(count) for count in range(WAITS)} else WAITS
            if waited < WAITS:
                text = "<p>Confirming your payment…</p>"
                return page("Confirming your payment", text, refresh=f"5; url={here}&waited={waited + 1}")
            text = f"<p>We can't find this payment. If you paid, write to {self.support()}.</p>"
            return page("Payment not found", text)
        running = self.running
        if running is not None and running.key == key:
            text = (
                f"<p>Your run started at {running.started:%H:%M} UTC. {escape(running.progress)}.</p>"
                "<p>It takes about 20 minutes. This page refreshes itself: you can close it, and come back "
                "to this address.</p>"
            )
            return page("Your run is under way", text, refresh="10")
        if kept.link is not None:
            return page("Your chart", self.chart_text(kept))
        failed = (
            ""
            if kept.failed is None
            else f"<p><strong>Your last run failed.</strong> {escape(kept.failed)}</p>"
        )
        if (why := self.refusal(kept)) is not None:
            text = f"{failed}<p>{escape(why)}</p><p>Questions: {self.support()}.</p>"
            return page("Your chart", text, refresh="30" if self.running is not None else None)
        return page("Your chart", failed + self.form(here))

    def chart_text(self, kept: Job) -> str:
        address = f"{self.settings.origin}{link.PATH}?{kept.link}"
        forgotten = (kept.finished or kept.paid) + WEEK
        return (
            f'<p><img src="{escape(address)}" alt="Your chart: each model\'s score against its cost"></p>'
            "<p>Its link holds every number on the chart: "
            f'<a href="{escape(address)}">{escape(address)}</a>. '
            "Keep it, or save the SVG, which holds the link too. This page forgets your job on "
            f"{forgotten:%B %-d}.</p>"
        )

    def form(self, here: str) -> str:
        return (
            f'<form method="post" action="{here}" enctype="multipart/form-data">'
            f'<p><input type="file" name="{FIELD}" multiple required accept=".txt,.md,text/plain"> '
            '<button type="submit">Run</button></p></form>'
            f"<p>Upload 1 to {MAX_FILES} plain-text files, in UTF-8, of {MAX_BODY // 1024**2} MB in all. "
            "They need about 5,000 words between them, beyond the first 900 characters of each.</p>"
            f"<p>At {QUESTIONS} random places in them, each of the models ranks the real next phrase against "
            "nine alternatives: Gemma 4 31B writes eight, and one is from elsewhere in the text. A run takes "
            "about 20 minutes, and this page shows how it's going.</p>"
            "<p>Your files stay in memory and are never saved. The 900 characters before each place, with "
            "its alternatives, go to OpenAI, Anthropic and Google. They keep them for 30 days (Google 55) "
            "to check for abuse, and longer if they flag them: up to 2 years at Anthropic. For a short "
            "file, those excerpts cover most of it, so don't upload health records or anything else you "
            "mustn't share with these labs.</p>"
            f"<p>If a run fails, upload again, free: up to {RUNS_A_JOB_A_DAY} runs a day, for a week after "
            f"your payment. Questions: {self.support()}.</p>"
        )

    def support(self) -> str:
        address = escape(self.settings.support)
        return f'<a href="mailto:{address}">{address}</a>'

    async def upload(self, request: Request) -> Response:
        """Start a run of the upload's texts, and send the buyer back to the job page. Files that can't be
        read, or that hold too little text, run nothing and count nothing."""
        session = self.session(request)
        key = hashed(session)
        here = f"/j?session_id={session}"
        if await asyncio.to_thread(self.job, key) is None:
            raise HTTPException(404)
        if not await asyncio.to_thread(self.claim, key):
            return RedirectResponse(here, status_code=303)  # the page says why
        started = False
        try:
            try:
                corpus = await self.corpus(request)
            except HTTPException as refused:
                text = (
                    f"<p>Upload 1 to {MAX_FILES} plain-text files, in UTF-8, of {MAX_BODY // 1024**2} MB in "
                    f'all. Nothing was run, and nothing counted. <a href="{here}">Try again</a>.</p>'
                )
                return page("We couldn't read your files", text, status=refused.status_code)
            if len(corpus.places) < PLACES:
                text = (
                    f"<p>Your files have room for {len(corpus.places)} of the {PLACES} places a run needs: "
                    "about 5,000 words in all, beyond the first 900 characters of each file. Nothing was "
                    f'run, and nothing counted. <a href="{here}">Upload more text</a>.</p>'
                )
                return page("Not enough text", text, status=422)
            await asyncio.to_thread(self.start, key, corpus)
            started = True
        finally:
            if not started:
                self.release()
        return RedirectResponse(here, status_code=303)

    async def corpus(self, request: Request) -> Corpus:
        """The upload's texts and their places. HTTPException if they can't be read."""
        length = web.declared_length(request, MAX_BODY)
        texts = await read_corpus(request, length, form_boundary(request))
        return await asyncio.to_thread(job.corpus, texts, self.tokenizer)

    def chart(self, request: Request) -> Response:
        try:
            chart = link.parse(request.query_params.multi_items())
        except ValueError:
            raise HTTPException(400) from None
        svg = self.drawn(link.query(chart))
        return Response(svg, media_type="image/svg+xml", headers={"cache-control": "public, max-age=86400"})

    def draw(self, query: str) -> str:
        """The SVG of a chart's query, which the link parses back to the same query. 503 while another chart
        is drawn, so that a flood of links can't take the threads that serve the job pages."""
        chart = link.parse(list(httpx2.QueryParams(query).multi_items()))
        if not self.drawing.acquire(blocking=False):
            raise HTTPException(503, headers={"retry-after": "2"})
        try:
            return link.draw(chart, f"{self.settings.origin}{link.PATH}?{query}")
        finally:
            self.drawing.release()

    def status(self, _request: Request) -> Response:
        """Whether a run is under way: a deploy would cut it off."""
        state = "running" if self.running is not None else "idle"
        return PlainTextResponse(state, headers={"cache-control": "no-store"})

    def app(self) -> Starlette:
        return Starlette(
            routes=[
                Route("/stripe", self.webhook, methods=["POST"]),
                Route("/j", self.job_page, methods=["GET"]),
                Route("/j", self.upload, methods=["POST"]),
                Route(link.PATH, self.chart, methods=["GET"]),
                Route("/status", self.status, methods=["GET"]),
            ]
        )


def form_boundary(request: Request) -> bytes:
    """The multipart form's boundary. 400 if the body isn't a multipart form."""
    kind, options = parse_options_header(request.headers.get("content-type", ""))
    boundary = options.get("boundary", "")
    if kind != "multipart/form-data" or not 0 < len(boundary) <= BOUNDARY or not boundary.isascii():
        raise HTTPException(400)
    return boundary.encode()


def page(title: str, body: str, *, refresh: str | None = None, status: int = 200) -> HTMLResponse:
    """A page of the site: plain HTML, no script, kept by no cache."""
    meta = "" if refresh is None else f'<meta http-equiv="refresh" content="{escape(refresh)}">'
    html = (
        '<!doctype html><html lang="en"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1">'
        f"{meta}<title>{escape(title)}</title>"
        "<style>body{font:17px/1.5 system-ui,sans-serif;max-width:46em;margin:2em auto;padding:0 1em;"
        "color:#191919}img{max-width:100%}a{color:#1a5fb4}</style></head><body>"
        f"<h1>{escape(title)}</h1>{body}</body></html>"
    )
    return HTMLResponse(html, status_code=status, headers={"cache-control": "no-store"})


def remote(
    models: list[ClosedModel],
    gemma: Callable[[], str],
    asker: Callable[[], str],
    client: Callable[[], httpx2.AsyncClient],
) -> Runner:
    """The runner the service uses: Gemma's server and ask's, found by their addresses at each run's start,
    and called with a client that carries the proxy token's headers."""

    async def runner(corpus: Corpus, progress: Callable[[str], None]) -> Chart:
        gemma_at, ask_at = await asyncio.gather(asyncio.to_thread(gemma), asyncio.to_thread(asker))
        async with client() as opened:

            async def sample(windows: list[str]) -> list[list[Sample]]:
                data = await post(opened, f"{gemma_at}/sample", {"windows": windows})
                return [[Sample(**drawn) for drawn in listed] for listed in data["samples"]]

            async def ask(model: ClosedModel, prompt: str, shown: list[str]) -> Reply:
                body = {"model": model.name, "prompt": prompt, "shown": shown}
                data = await post(opened, f"{ask_at}/ask", body)
                return Reply(data["ranking"], Usage(**data["usage"]))

            return await job.run(corpus, models, sample, ask, progress)

    return runner


async def post(client: httpx2.AsyncClient, url: str, body: dict[str, Any]) -> Any:  # noqa: ANN401 -- the reply's JSON
    """The JSON a private server sends back, asked again while it is starting, restarting or failing, until
    the run's time is up. Failed once ask has reached the day's ceiling, or a lab fails for good."""
    wait = FIRST_WAIT
    while True:
        try:
            response = await client.post(url, json=body)
        except httpx2.TransportError:
            pass
        else:
            if response.status_code == HTTPStatus.OK:
                return response.json()
            if response.status_code == HTTPStatus.TOO_MANY_REQUESTS:  # ask's ceiling
                msg = "The service has asked all the questions it may today. Upload again from midnight UTC."
                raise Failed(msg)
            if response.status_code == HTTPStatus.FAILED_DEPENDENCY:  # a lab failing for good
                msg = "A lab's API failed in a way that asking again won't fix. Please write to us."
                raise Failed(msg)
            if response.status_code not in RETRIED:
                response.raise_for_status()
        await asyncio.sleep(wait)
        wait = min(2 * wait, LONGEST_WAIT)
