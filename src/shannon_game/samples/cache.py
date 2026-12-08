"""outputs/samples/: one JSON file per (document, model) pair, holding the continuations the model sampled
at each cut it was asked about. A file's samples are current until the document's text, the model's spec
or SAMPLING changes; a cut it doesn't cover is added to it."""

import json
import tempfile
from collections.abc import Iterable, Iterator
from pathlib import Path

from everything_is_tokens.inputs import Document, Model

from shannon_game.samples import NEW_TOKENS, SAMPLES_PER_CUT, SAMPLING, Sampler

SAMPLES = Path("outputs/samples")


def path(doc_id: str, model_name: str) -> Path:
    return SAMPLES / doc_id / f"{model_name}.json"


def cached(document: Document, model: Model) -> dict[int, list[str]]:
    """The continuations the model has sampled at each cut of the document so far: none, unless the file
    was made from this exact text and this exact model spec, under the current SAMPLING."""
    file = path(document.doc_id, model.name)
    if not file.exists():
        return {}
    record = json.loads(file.read_text())
    current = (document.sha256, model.spec, SAMPLING)
    if (record["text_sha256"], record["model_config"], record["sampling"]) != current:
        return {}
    return {int(cut): samples for cut, samples in record["samples"].items()}


def missing(model: Model, cuts: dict[Document, list[int]]) -> dict[Document, list[int]]:
    """Each document's cuts the model hasn't sampled at yet, leaving out documents with none."""
    todo = {}
    for document, wanted in cuts.items():
        done = cached(document, model)
        if left := [cut for cut in wanted if cut not in done]:
            todo[document] = left
    return todo


def stale(model: Model, documents: Iterable[Document]) -> list[Path]:
    """The documents' files that hold samples made from another text, another model spec or other
    settings: saving new samples replaces what such a file holds."""
    return [
        file
        for document in documents
        if (file := path(document.doc_id, model.name)).exists() and not cached(document, model)
    ]


def plan(model: Model, cuts: dict[Document, list[int]], todo: dict[Document, list[int]]) -> str:
    """What a run will sample, to read before it starts."""
    wanted, left = sum(map(len, cuts.values())), sum(map(len, todo.values()))
    return (
        f"{model.name} on {model.gpu}\n"
        f"  documents: {len(todo)}\n"
        f"  cuts: {left:,} of {wanted:,} ({wanted - left:,} already sampled)\n"
        f"  samples at each cut: {SAMPLES_PER_CUT}, of {NEW_TOKENS} tokens: "
        f"{left * SAMPLES_PER_CUT:,} continuations"
    )


def run(model: Model, todo: dict[Document, list[int]], sampler: Sampler) -> Iterator[str]:
    """Have the model sample at each document's cuts, saving each document as it arrives; yields a line
    per document."""
    drawn = sampler(model.spec, [(document.text, cuts) for document, cuts in todo.items()])
    for (document, cuts), samples in zip(todo.items(), drawn, strict=True):
        if any(len(texts) != SAMPLES_PER_CUT for texts in samples):
            msg = f"{model.name} didn't write {SAMPLES_PER_CUT} samples at every cut of {document.doc_id}"
            raise ValueError(msg)
        save(model, document, dict(zip(cuts, samples, strict=True)))
        yield f"{model.name}  {document.doc_id}  cuts={len(cuts)} samples={SAMPLES_PER_CUT}"


def save(model: Model, document: Document, samples: dict[int, list[str]]) -> None:
    """Add the model's samples to the pair's file, written whole or not at all."""
    file = path(document.doc_id, model.name)
    file.parent.mkdir(parents=True, exist_ok=True)
    samples = cached(document, model) | samples
    record = {
        "doc_id": document.doc_id,
        "text_sha256": document.sha256,
        "model": model.name,
        "model_config": model.spec,
        "sampling": SAMPLING,
        "samples": {str(cut): samples[cut] for cut in sorted(samples)},
    }
    with tempfile.NamedTemporaryFile("w", dir=file.parent, suffix=".partial", delete=False) as partial:
        partial.write(json.dumps(record, ensure_ascii=False) + "\n")
    Path(partial.name).replace(file)
