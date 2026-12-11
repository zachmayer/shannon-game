"""The paid service on Modal: three servers in an app of their own, in a Modal workspace of its own. make
paid-deploy deploys it. Never modal run this file: a second site would start beside the first.

- Site: the public pages, always on, in one container that runs each job in a thread. It reads the Modal
  Secret shannon-game-paid-site: STRIPE_WEBHOOK_SECRET, STRIPE_PAYMENT_LINK, STRIPE_LIVE (true or false),
  SUPPORT_EMAIL, SITE_ORIGIN (its own https:// address, which the first deploy prints), and PROXY_TOKEN_ID and
  PROXY_TOKEN_SECRET: a proxy auth token of the workspace's, the only way into the other two.
- Gemma: Gemma's samples, on a GPU, while a job runs. Its first start downloads the weights to a Volume.
- Ask: the labs' only caller, while a job runs. It reads the Modal Secret shannon-game-paid-labs:
  ANTHROPIC_API_KEY, OPENAI_API_KEY and GOOGLE_API_KEY.

A deploy restarts the site, which cuts off a run under way: make paid-deploy refuses while one runs."""

import os
import threading
from collections.abc import Callable
from datetime import UTC, datetime
from functools import partial
from pathlib import Path

import modal

from shannon_game import month
from shannon_game.paid import APP, JOBS
from shannon_game.samples import TRANSFORMERS, VLLM

ROOT = Path(__file__).parent.parent
UV = "0.13.10"
HF_HOME = "/hf"  # the site's: Gemma's tokenizer, fetched as its image is built
WEIGHTS = "/weights"  # Gemma's: its weights, on a Volume
GEMMA = month.GEMMA
FETCH = (
    "from huggingface_hub import hf_hub_download; "
    f"hf_hub_download({GEMMA.hf!r}, 'tokenizer.json', revision={GEMMA.revision!r})"
)

site_image = (
    modal.Image.debian_slim(python_version="3.12")
    .uv_sync(str(ROOT), extra_options="--no-dev", uv_version=UV)
    .env({"HF_HOME": HF_HOME})
    .run_commands(f'python -c "{FETCH}"')
    .env({"HF_HUB_OFFLINE": "1"})
    .workdir("/root")
    # the files the panel is drawn from: closed.CLOSED_MODELS and report.CLOSED_SCORES
    .add_local_file(ROOT / "inputs/models.toml", "/root/inputs/models.toml")
    .add_local_file(ROOT / "outputs/results/models.csv", "/root/outputs/results/models.csv")
    .add_local_python_source("shannon_game")
)
gemma_image = (
    modal.Image.debian_slim(python_version="3.12")
    .uv_pip_install(f"vllm=={VLLM}", f"transformers=={TRANSFORMERS}")
    .env({"HF_HOME": WEIGHTS})
    .add_local_python_source("shannon_game")
)
app = modal.App(APP)
weights = modal.Volume.from_name(f"{APP}-weights", create_if_missing=True)
jobs = modal.Dict.from_name(JOBS, create_if_missing=True)
asked = modal.Dict.from_name(f"{APP}-asked", create_if_missing=True)  # questions asked, by day

with site_image.imports():
    import httpx2

    from shannon_game.answers import engine as answers
    from shannon_game.paid import ask, panel, site, web

with gemma_image.imports():
    from shannon_game.paid import gemma, web
    from shannon_game.samples import engine as samples


def address(name: str) -> Callable[[], str]:
    """What finds the address of one of the app's servers."""

    def found() -> str:
        url = modal.Server.from_name(APP, name).get_url()
        if url is None:
            msg = f"{name} has no address"
            raise RuntimeError(msg)
        return url

    return found


@app.server(
    image=site_image,
    secrets=[modal.Secret.from_name(f"{APP}-site")],
    # Always on, so billed all month at the larger of its request and its use, three times over for
    # nonpreemptible: an eighth of a core and 512 MiB is about $21 a month. It uses more when it's free.
    cpu=0.125,
    memory=(512, 4096),
    min_containers=1,
    max_containers=1,
    nonpreemptible=True,
    unauthenticated=True,  # the public site
    startup_timeout=120,
)
class Site:
    @modal.enter()
    def start(self) -> None:
        token = {"Modal-Key": os.environ["PROXY_TOKEN_ID"], "Modal-Secret": os.environ["PROXY_TOKEN_SECRET"]}
        client = partial(httpx2.AsyncClient, headers=token, timeout=httpx2.Timeout(600, connect=30))
        runner = site.remote(panel.models(), address("Gemma"), address("Ask"), client)
        tokenizer = month.tokenizer(GEMMA.hf, GEMMA.revision)
        self.service = site.Service(
            site.settings(os.environ), jobs, runner, tokenizer, partial(datetime.now, UTC)
        )
        self.service.recover()
        threading.Thread(target=self.service.sweep_forever, daemon=True).start()
        web.serve(self.service.app())

    @modal.exit()
    def stop(self) -> None:
        self.service.cut_off()


@app.server(
    image=gemma_image,
    gpu=GEMMA.gpu,
    volumes={WEIGHTS: weights},
    max_containers=1,
    scaledown_window=120,
    startup_timeout=1800,  # the first start downloads the weights
)
class Gemma:
    @modal.enter()
    def start(self) -> None:
        llm = samples.load(GEMMA)
        weights.commit()  # the weights, if this start downloaded them
        web.serve(gemma.make_app(partial(samples.continuations, llm, GEMMA)))


@app.server(
    image=site_image,
    secrets=[modal.Secret.from_name(f"{APP}-labs")],
    cpu=1.0,
    memory=(512, 2048),
    max_containers=1,
    scaledown_window=120,
    startup_timeout=120,
)
class Ask:
    @modal.enter()
    def start(self) -> None:
        models = panel.models()
        agents = {model.name: answers.make_agent(model.api) for model in models}
        ceiling = ask.Ceiling(asked, ask.a_day(len(models)), partial(datetime.now, UTC))
        web.serve(ask.make_app(models, agents, ceiling))
