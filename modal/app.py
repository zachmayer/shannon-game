"""The GPU work on Modal: the open model's samples at every document's places. They land in outputs/samples/
on your machine."""

from collections.abc import Iterator

import modal

from shannon_game import month, phrases
from shannon_game.month import OpenModel
from shannon_game.samples import TRANSFORMERS, VLLM, Cuts, Sample, cache

image = (
    modal.Image.debian_slim(python_version="3.12")
    .uv_pip_install(f"vllm=={VLLM}", f"transformers=={TRANSFORMERS}")
    .add_local_python_source("shannon_game")
)
app = modal.App("shannon-game", image=image)

with image.imports():
    from shannon_game.samples import engine


@app.function(gpu=month.GEMMA.gpu, timeout=3600)
def sampled_continuations(model: OpenModel, documents: list[Cuts]) -> Iterator[list[list[Sample]]]:
    """engine.sampled_continuations on a GPU, which downloads the model first."""
    yield from engine.sampled_continuations(model, documents)


@app.local_entrypoint()
def sample() -> None:
    """The open model's samples at every document's places, those not yet in outputs/samples/. It says what it
    will sample, then samples, and each document is saved as it arrives. It stops rather than replace samples
    made with other settings."""
    model = month.GEMMA
    tokenizer = month.tokenizer(model.hf, model.revision)
    cuts = {}
    for document in month.documents().values():
        places = phrases.pick(document.doc_id, phrases.find(document.text, tokenizer))
        cuts[document] = [place.start for place in places]
    if stale := cache.stale(model, cuts):
        msg = (
            f"{len(stale)} of the documents have samples by {model.name} made with other settings, or from "
            f"another text or model, which sampling again would replace. Move them aside first: one "
            f"is {stale[0]}"
        )
        raise SystemExit(msg)
    todo = cache.missing(model, cuts)
    print(cache.plan(model, cuts, todo))
    if not todo:
        return
    for line in cache.run(model, todo, sampled_continuations.remote_gen):
        print(line)
