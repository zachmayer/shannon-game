"""The GPU work on Modal: the best open model's samples at every document's places, with the engine and cache
a GPU of your own would use. Samples land in outputs/samples/ on your machine. It runs everything-is-tokens'
image, weights and GPU settings, so a sample is drawn by the stack that made the scores."""

from collections.abc import Iterator

import modal
from everything_is_tokens import on_modal
from everything_is_tokens.on_modal import GPU_ENV, HF_HOME, downloader, weights
from everything_is_tokens.score import ModelSpec

from shannon_game import month, phrases
from shannon_game.samples import Cuts, Sample, cache

image = on_modal.image.add_local_python_source("shannon_game")
app = modal.App("shannon-game", image=image).include(on_modal.app)

with image.imports():
    from shannon_game.samples import engine


@app.function(timeout=4 * 3600, volumes={HF_HOME: weights.read_only()}, env=GPU_ENV, block_network=True)
def sampled_continuations(spec: ModelSpec, documents: list[Cuts]) -> Iterator[list[list[Sample]]]:
    """engine.sampled_continuations on a GPU (the model's own, set per call)."""
    weights.reload()  # a container kept from an earlier model mounted the Volume before this one's download
    yield from engine.sampled_continuations(spec, documents)


@app.local_entrypoint()
def sample() -> None:
    """The month's best open model's samples at every document's places, those not yet in outputs/samples/.
    It says what it will sample, then the model downloads and samples on its own GPU, and each document is
    saved as it arrives. It stops rather than replace samples made with other settings."""
    model = month.best_open_model()
    tokenizer = month.tokenizer(model.hf, model.revision)
    cuts = {}
    for document in month.documents().values():
        places = phrases.pick(document.doc_id, phrases.find(document.text, tokenizer))
        cuts[document] = [place.start for place in places]
    if stale := cache.stale(model, cuts):
        msg = (
            f"{len(stale)} of the documents have samples by {model.name} made with other settings, or from "
            f"another text or model entry, which sampling again would replace. Move them aside first: one "
            f"is {stale[0]}"
        )
        raise SystemExit(msg)
    todo = cache.missing(model, cuts)
    print(cache.plan(model, cuts, todo))
    if not todo:
        return
    downloader(gated=model.gated).remote(model.spec)
    sampler = sampled_continuations.with_options(gpu=model.gpu).remote_gen
    for line in cache.run(model, todo, sampler):
        print(line)
