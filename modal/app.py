"""The GPU work on Modal: the open models' guesses, with the engine and cache `sg` would use on a GPU of
your own. Guesses land in outputs/guesses/ on your machine. It runs everything-is-tokens' image, weights
and GPU settings, so a guess is made by the stack that made the scores."""

from collections.abc import Iterator
from concurrent.futures import ThreadPoolExecutor

import modal
from everything_is_tokens import inputs
from everything_is_tokens.score import ModelSpec

from shannon_game import panel
from shannon_game.guess import Cuts, cache

image = (
    modal.Image.debian_slim(python_version="3.12")
    .uv_sync("everything-is-tokens", extras=["gpu"], uv_version="0.13.9")  # the submodule's uv.lock
    .add_local_python_source("everything_is_tokens", "shannon_game")
)
# The models' weights, shared with everything-is-tokens, whose `make prune` deletes the Volume.
weights = modal.Volume.from_name("everything-is-tokens-weights", create_if_missing=True)
app = modal.App("shannon-game", image=image)
HF_HOME = "/root/.cache/huggingface"  # where the engine's Hugging Face downloads go
# As in everything-is-tokens: GPU containers mount the weights read-only and have no network, to limit what
# a model that runs its own code (trust_remote_code) can reach.
GPU_ENV: dict[str, str | None] = {
    "HF_HUB_OFFLINE": "1",
    "HF_MODULES_CACHE": "/root/hf_modules",
    "LD_LIBRARY_PATH": "/.uv/.venv/lib/python3.12/site-packages/nvidia/cu13/lib",
}

with image.imports():
    from everything_is_tokens.score import engine as scoring

    from shannon_game.guess import engine


@app.function(timeout=4 * 3600, volumes={HF_HOME: weights}, cpu=2.0, memory=4096)
def download(spec: ModelSpec) -> None:
    """The scoring engine's download, on a CPU-only container, so no GPU waits for it."""
    scoring.download(spec)
    weights.commit()


def downloader(*, gated: bool) -> modal.Function:
    """download, carrying the Hugging Face token (the Modal secret "huggingface", key HF_TOKEN) for a gated
    repo such as Gemma 3."""
    return download.with_options(secrets=[modal.Secret.from_name("huggingface")]) if gated else download


@app.function(timeout=4 * 3600, volumes={HF_HOME: weights.read_only()}, env=GPU_ENV, block_network=True)
def continuations(spec: ModelSpec, documents: list[Cuts]) -> Iterator[list[str]]:
    """engine.continuations on a GPU (the model's own, set per call)."""
    weights.reload()  # a container kept from an earlier model mounted the Volume before this one's download
    yield from engine.continuations(spec, documents)


@app.local_entrypoint()
def guess(model: str = "", per_domain: int = 0) -> None:
    """Every open model's guess at every hard word not yet in outputs/guesses/: each model downloads, then
    writes on its own GPU, all models at once. per_domain keeps to the first that many documents of each
    domain. A model that fails leaves the others' guesses in place."""
    models = [entry for entry in inputs.parse_models(panel.MODELS.read_text()) if model in ("", entry.name)]
    wanted = cache.asked(inputs.read_documents(panel.DOCUMENTS), per_domain or None)
    todo = cache.missing(models, wanted)
    if not todo:
        print("Every guess is already made.")
        return
    with ThreadPoolExecutor(max_workers=len(todo)) as pool:
        futures = {pool.submit(download_and_guess, entry, rest): entry for entry, rest in todo.items()}
    failed = {futures[future]: error for future in futures if (error := future.exception()) is not None}
    if failed:
        raise SystemExit(
            "Models failed:\n" + "\n".join(f"{entry.name}: {error!r}" for entry, error in failed.items())
        )


def download_and_guess(model: inputs.Model, todo: list[cache.Asked]) -> None:
    downloader(gated=model.gated).remote(model.spec)
    for line in cache.run(model, todo, continuations.with_options(gpu=model.gpu).remote_gen):
        print(line)
