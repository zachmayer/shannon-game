"""The GPU work on Modal: the best open model's sampled continuations at every picked word, with the
engine and cache a GPU of your own would use. Samples land in outputs/samples/ on your machine. It runs
everything-is-tokens' image, weights and GPU settings, so a sample is drawn by the stack that made the
scores."""

from collections.abc import Iterator
from pathlib import Path

import modal
from everything_is_tokens import inputs
from everything_is_tokens.score import ModelSpec

from shannon_game import panel, picks
from shannon_game.samples import SAMPLING, Cuts, Sampling, cache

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

    from shannon_game.samples import engine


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
def sampled_continuations(
    spec: ModelSpec, documents: list[Cuts], sampling: Sampling
) -> Iterator[list[list[str]]]:
    """engine.sampled_continuations on a GPU (the model's own, set per call)."""
    weights.reload()  # a container kept from an earlier model mounted the Volume before this one's download
    yield from engine.sampled_continuations(spec, documents, sampling)


@app.local_entrypoint()
def sample(
    model: str = "",
    cuts: str = str(picks.PICKED),
    samples: int = SAMPLING.samples,
    temperature: float = SAMPLING.temperature,
    new_tokens: int = SAMPLING.new_tokens,
) -> None:
    """One open model's sampled continuations at every cut of a CSV (its columns doc_id and start) not yet
    in outputs/samples/: by default the month's best open model, at every picked word, under the settings
    the questions are built from. It says what it will sample, then the model downloads and samples on its
    own GPU, and each document is saved as it arrives. It stops rather than replace samples made with
    other settings."""
    sampling = Sampling(samples=samples, new_tokens=new_tokens, temperature=temperature)
    entries = inputs.parse_models(panel.MODELS.read_text())
    by_name = {entry.name: entry for entry in entries}
    if model and model not in by_name:
        msg = f"Not in {panel.MODELS}: {model}"
        raise SystemExit(msg)
    entry = by_name[model] if model else panel.best(entries, panel.open_scores())
    wanted = cache.read_cuts(Path(cuts), inputs.read_documents(panel.DOCUMENTS))
    if stale := cache.stale(entry, wanted, sampling):
        msg = (
            f"{len(stale)} of these documents have samples by {entry.name} made with other settings, or from "
            f"another text or model entry, which sampling again would replace. Move them aside first: one "
            f"is {stale[0]}"
        )
        raise SystemExit(msg)
    todo = cache.missing(entry, wanted, sampling)
    print(cache.plan(entry, wanted, todo, sampling))
    if not todo:
        return
    downloader(gated=entry.gated).remote(entry.spec)
    sampler = sampled_continuations.with_options(gpu=entry.gpu).remote_gen
    for line in cache.run(entry, todo, sampling, sampler):
        print(line)
