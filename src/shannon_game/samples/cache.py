"""outputs/samples/: one JSON file per (document, model) pair, holding the continuations the model sampled
at each cut it was asked about. A file's samples are current until the document's text, the model's spec
or the sampling settings change; a cut it doesn't cover is added to it. The cuts come from a CSV."""

import csv
import json
import tempfile
from collections.abc import Iterator
from pathlib import Path

from everything_is_tokens import inputs

from shannon_game import words
from shannon_game.samples import Sampler, Sampling

SAMPLES = Path("outputs/samples")

# A document and the byte offsets to cut it at: where its words' whitespace starts.
Asked = tuple[inputs.Document, list[int]]


def read_cuts(file: Path, documents: list[inputs.Document]) -> list[Asked]:
    """Each document a CSV names, with the cuts it lists for it: in the documents' order, each cut once.
    The CSV's columns are doc_id and start, and any others are ignored. A start is the UTF-8 byte offset
    where the shown text stops, which must be where a word's whitespace starts, as in picked_words.csv."""
    listed: dict[str, dict[int, None]] = {}
    with file.open(newline="") as handle:
        reader = csv.DictReader(handle)
        if not {"doc_id", "start"} <= set(reader.fieldnames or ()):
            msg = f"{file} needs the columns doc_id and start"
            raise ValueError(msg)
        for row in reader:
            listed.setdefault(row["doc_id"], {})[int(row["start"])] = None
    if unknown := sorted(set(listed) - {document.doc_id for document in documents}):
        msg = f"{file} names documents that aren't in the inputs: {', '.join(unknown)}"
        raise ValueError(msg)
    asked = []
    for document in documents:
        if document.doc_id in listed:
            starts = {word.start for word in words.split(document.text)}
            if elsewhere := [cut for cut in listed[document.doc_id] if cut not in starts]:
                msg = (
                    f"{file}: {len(elsewhere)} of the starts listed for {document.doc_id} aren't where a "
                    f"word's whitespace starts, the first at byte {elsewhere[0]}"
                )
                raise ValueError(msg)
            asked.append((document, list(listed[document.doc_id])))
    return asked


def path(doc_id: str, model_name: str) -> Path:
    return SAMPLES / doc_id / f"{model_name}.json"


def cached(document: inputs.Document, model: inputs.Model, sampling: Sampling) -> dict[int, list[str]]:
    """The continuations the model has sampled at each cut of the document so far: none, unless the file
    was made from this exact text, this exact model spec and these exact settings."""
    file = path(document.doc_id, model.name)
    if not file.exists():
        return {}
    record = json.loads(file.read_text())
    current = (document.sha256, model.spec, sampling.settings)
    if (record["text_sha256"], record["model_config"], record["sampling"]) != current:
        return {}
    return {int(cut): texts for cut, texts in record["samples"].items()}


def missing(model: inputs.Model, wanted: list[Asked], sampling: Sampling) -> list[Asked]:
    """The documents with the cuts the model hasn't sampled at yet, leaving out documents with none."""
    todo = []
    for document, cuts in wanted:
        done = cached(document, model, sampling)
        if left := [cut for cut in cuts if cut not in done]:
            todo.append((document, left))
    return todo


def stale(model: inputs.Model, wanted: list[Asked], sampling: Sampling) -> list[Path]:
    """The documents' files that hold samples made from another text, another model spec or other
    settings: saving new samples replaces what such a file holds."""
    return [
        file
        for document, _ in wanted
        if (file := path(document.doc_id, model.name)).exists() and not cached(document, model, sampling)
    ]


def plan(model: inputs.Model, wanted: list[Asked], todo: list[Asked], sampling: Sampling) -> str:
    """What a run will sample, to read before it starts: the model and its GPU, the documents and cuts
    left of those listed, and the settings."""
    listed = sum(len(cuts) for _, cuts in wanted)
    left = sum(len(cuts) for _, cuts in todo)
    return (
        f"{model.name} on {model.gpu}\n"
        f"  documents: {len(todo)}\n"
        f"  cuts: {left:,} of the {listed:,} listed ({listed - left:,} already sampled)\n"
        f"  samples at each cut: {sampling.samples}, of {sampling.new_tokens} tokens: "
        f"{left * sampling.samples:,} continuations\n"
        f"  temperature {float(sampling.temperature)}, seed {sampling.seed}"
    )


def run(model: inputs.Model, todo: list[Asked], sampling: Sampling, sampler: Sampler) -> Iterator[str]:
    """Have the model sample at each document's cuts, saving each document as it arrives; yields a line
    per document."""
    drawn = sampler(model.spec, [(document.text, cuts) for document, cuts in todo], sampling)
    for (document, cuts), texts in zip(todo, drawn, strict=True):
        if any(len(samples) != sampling.samples for samples in texts):
            msg = f"{model.name} didn't write {sampling.samples} samples at every cut of {document.doc_id}"
            raise ValueError(msg)
        save(model, document, sampling, dict(zip(cuts, texts, strict=True)))
        yield f"{model.name}  {document.doc_id}  cuts={len(cuts)} samples={sampling.samples}"


def save(
    model: inputs.Model, document: inputs.Document, sampling: Sampling, drawn: dict[int, list[str]]
) -> None:
    """Add the model's samples to the pair's file, written whole or not at all."""
    file = path(document.doc_id, model.name)
    file.parent.mkdir(parents=True, exist_ok=True)
    samples = sorted((cached(document, model, sampling) | drawn).items())
    record = {
        "doc_id": document.doc_id,
        "text_sha256": document.sha256,
        "model": model.name,
        "model_config": model.spec,
        "sampling": sampling.settings,
        "samples": {str(cut): texts for cut, texts in samples},
    }
    with tempfile.NamedTemporaryFile("w", dir=file.parent, suffix=".partial", delete=False) as partial:
        partial.write(json.dumps(record, ensure_ascii=False) + "\n")
    Path(partial.name).replace(file)
