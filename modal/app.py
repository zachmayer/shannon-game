"""The GPU work on Modal: the open model's samples at every document's places. They land in outputs/samples/
on your machine. This branch's model is Qwen, whose weights download first, on a CPU, into a volume."""

from collections.abc import Iterator

import modal
from huggingface_hub import snapshot_download

from shannon_game import month, phrases
from shannon_game.month import OpenModel
from shannon_game.samples import TRANSFORMERS, VLLM, Cuts, Sample, cache

# vLLM's build of one commit, for CUDA 13.2: Qwen 4 needs version 0.36, which isn't out.
WHEEL = (
    "https://wheels.vllm.ai/5c0925c5bb8139bee1f5298786a6bf33344f551f/"
    f"vllm-{VLLM.replace('+', '%2B')}-cp38-abi3-manylinux_2_28_x86_64.whl"
)
WEIGHTS = "/weights"  # where the volume is mounted: Hugging Face's cache
volume = modal.Volume.from_name("shannon-game-weights", create_if_missing=True)
python = modal.Image.debian_slim(python_version="3.12").env({"HF_HUB_CACHE": WEIGHTS})
downloader = python.uv_pip_install("huggingface-hub==2.6.0", "tokenizers==0.23.3")
image = (
    python.uv_pip_install(
        f"vllm @ {WHEEL}", f"transformers=={TRANSFORMERS}", extra_options="--torch-backend=cu132"
    )
    # Offline, so that a GPU never waits for a download.
    .env({"HF_HUB_OFFLINE": "1", "VLLM_ENGINE_READY_TIMEOUT_S": "3600"})
    .add_local_python_source("shannon_game")
)
app = modal.App("shannon-game", image=image)

with image.imports():
    from shannon_game.samples import engine


@app.function(
    image=downloader.add_local_python_source("shannon_game"),
    cpu=8,
    memory=16 * 1024,
    volumes={WEIGHTS: volume},
    timeout=3600,
)
def download() -> None:
    """Put the model in the volume."""
    snapshot_download(month.QWEN.hf, revision=month.QWEN.revision)
    volume.commit()


@app.function(gpu=month.QWEN.gpu, memory=64 * 1024, volumes={WEIGHTS: volume}, timeout=3600)
def sampled_continuations(model: OpenModel, documents: list[Cuts]) -> Iterator[list[list[Sample]]]:
    """engine.sampled_continuations on a GPU, with the model from the volume."""
    yield from engine.sampled_continuations(model, documents)


@app.local_entrypoint()
def sample() -> None:
    """The open model's samples at every document's places, those not yet in outputs/samples/. It says what it
    will sample, then samples, and each document is saved as it arrives. It stops rather than replace samples
    made with other settings."""
    model = month.QWEN
    tokenizer = month.tokenizer(month.GEMMA.hf, month.GEMMA.revision)  # the places stay Gemma's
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
