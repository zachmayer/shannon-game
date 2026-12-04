"""outputs/guesses/: one JSON file per (document, model) pair, holding what the model wrote at each of the
document's hard words. A file is kept until the document's text, the model's spec or GUESSING changes; a
hard word it doesn't cover is added to it."""

import json
import tempfile
from collections.abc import Iterator
from pathlib import Path

from everything_is_tokens import inputs

from shannon_game import hard, words
from shannon_game.guess import GUESSING, Guesser

GUESSES = Path("outputs/guesses")

# A document and the byte offsets where its hard words start, whitespace included.
Asked = tuple[inputs.Document, list[int]]


def asked(documents: list[inputs.Document], per_domain: int | None = None) -> list[Asked]:
    """Each document with the starts of its hard words, from outputs/results/hard_words.csv. With
    per_domain, only the first that many documents of each domain: a pilot."""
    starts: dict[str, list[int]] = {}
    for word in hard.read():
        starts.setdefault(word.doc_id, []).append(word.word.start)
    seen: dict[str, int] = {}
    chosen = []
    for document in documents:
        seen[document.domain] = seen.get(document.domain, 0) + 1
        if per_domain is None or seen[document.domain] <= per_domain:
            chosen.append((document, starts[document.doc_id]))
    return chosen


def path(doc_id: str, model_name: str) -> Path:
    return GUESSES / doc_id / f"{model_name}.json"


def cached(document: inputs.Document, model: inputs.Model) -> dict[int, str]:
    """What the model wrote at each cut of the document it has been asked about so far: none, unless the
    file was made from this exact text, this exact model spec and the current GUESSING."""
    file = path(document.doc_id, model.name)
    if not file.exists():
        return {}
    record = json.loads(file.read_text())
    current = (document.sha256, model.spec, GUESSING)
    if (record["text_sha256"], record["model_config"], record["guessing"]) != current:
        return {}
    return {int(cut): text for cut, text in record["written"].items()}


def missing(models: list[inputs.Model], wanted: list[Asked]) -> dict[inputs.Model, list[Asked]]:
    """Each model's documents with the cuts it hasn't continued yet, leaving out models with none."""
    todo = {}
    for model in models:
        rest = []
        for document, cuts in wanted:
            done = cached(document, model)
            if left := [cut for cut in cuts if cut not in done]:
                rest.append((document, left))
        if rest:
            todo[model] = rest
    return todo


def run(model: inputs.Model, todo: list[Asked], guesser: Guesser) -> Iterator[str]:
    """Have the model continue each document at its cuts, saving each document as it arrives; yields a
    line per document."""
    texts = guesser(model.spec, [(document.text, cuts) for document, cuts in todo])
    for (document, cuts), written in zip(todo, texts, strict=True):
        save(model, document, dict(zip(cuts, written, strict=True)))
        guesses = [guess(text, spaced=True) or guess(text, spaced=False) or "-" for text in written]
        yield f"{model.name}  {document.doc_id}  {' '.join(guesses)}"


def save(model: inputs.Model, document: inputs.Document, written: dict[int, str]) -> None:
    """Add what the model wrote to the pair's file, written whole or not at all."""
    file = path(document.doc_id, model.name)
    file.parent.mkdir(parents=True, exist_ok=True)
    record = {
        "doc_id": document.doc_id,
        "text_sha256": document.sha256,
        "model": model.name,
        "model_config": model.spec,
        "guessing": GUESSING,
        "written": {str(cut): text for cut, text in sorted((cached(document, model) | written).items())},
    }
    with tempfile.NamedTemporaryFile("w", dir=file.parent, suffix=".partial", delete=False) as partial:
        partial.write(json.dumps(record, ensure_ascii=False) + "\n")
    Path(partial.name).replace(file)


def guess(written: str, *, spaced: bool) -> str | None:
    """The model's guess at a word, from what it wrote where the word starts: the first word it wrote, if
    it wrote past it. spaced says whether whitespace comes before the real word. The guess must start the
    same way, or the model wasn't writing a word there: a guess with no space before it, where the real
    word has one, is the end of the word before, and one after punctuation is a later word."""
    written = written.rstrip(
        "\ufffd"
    )  # the last token stopped inside a character: nothing was written past it
    found = words.split(written)
    data = written.encode("utf-8")
    if not found or found[0].start != 0 or (found[0].first > 0) != spaced or found[0].end == len(data):
        return None
    return data[found[0].first : found[0].end].decode("utf-8")
