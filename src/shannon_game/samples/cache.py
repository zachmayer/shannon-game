"""outputs/samples/: one JSON file per (document, model) pair, holding what the model sampled at each cut it
was asked about. A file's samples are current until the document's text, the model's spec or SAMPLING changes;
a cut it doesn't cover is added to it."""

import json
from collections.abc import Iterable, Iterator
from dataclasses import asdict
from pathlib import Path

from everything_is_tokens import atomic
from everything_is_tokens.inputs import Document, Model

from shannon_game.samples import NEW_TOKENS, SAMPLES_PER_CUT, SAMPLING, Sample, Sampler

SAMPLES = Path("outputs/samples")


def path(doc_id: str, model_name: str) -> Path:
    return SAMPLES / doc_id / f"{model_name}.json"


def cached(document: Document, model: Model) -> dict[int, list[Sample]]:
    """What the model has sampled at each cut of the document so far: nothing, unless the file was made from
    this exact text and this exact model spec, under the current SAMPLING."""
    file = path(document.doc_id, model.name)
    if not file.exists():
        return {}
    record = json.loads(file.read_text())
    current = (document.sha256, model.spec, SAMPLING)
    if (record["text_sha256"], record["model_config"], record["sampling"]) != current:
        return {}
    return {int(cut): [Sample(**sample) for sample in saved] for cut, saved in record["samples"].items()}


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
    by_document = sampler(model.spec, [(document.text, cuts) for document, cuts in todo.items()])
    for (document, cuts), samples in zip(todo.items(), by_document, strict=True):
        if any(len(drawn) != SAMPLES_PER_CUT for drawn in samples):
            msg = f"{model.name} didn't write {SAMPLES_PER_CUT} samples at every cut of {document.doc_id}"
            raise ValueError(msg)
        save(model, document, dict(zip(cuts, samples, strict=True)))
        yield f"{model.name}  {document.doc_id}  cuts={len(cuts)} samples={SAMPLES_PER_CUT}"


def save(model: Model, document: Document, samples: dict[int, list[Sample]]) -> None:
    """Add the model's samples to the pair's file."""
    samples = cached(document, model) | samples
    record = {
        "doc_id": document.doc_id,
        "text_sha256": document.sha256,
        "model": model.name,
        "model_config": model.spec,
        "sampling": SAMPLING,
        "samples": {str(cut): [asdict(sample) for sample in samples[cut]] for cut in sorted(samples)},
    }
    atomic.write(path(document.doc_id, model.name), f"{json.dumps(record, ensure_ascii=False)}\n".encode())
