"""Questions: one per hard word. Its candidates are the real word, nine other hard words (decoys), the
open models' distinct guesses and one word picked at random from the document's words outside links,
in a fixed shuffled order. outputs/results/candidates.csv lists them, in git: the closed models' test
needs nothing else but the documents."""

import csv
import hashlib
import random
import unicodedata
from dataclasses import dataclass
from pathlib import Path

from everything_is_tokens import inputs

from shannon_game import hard, panel, words
from shannon_game.guess import cache

CANDIDATES = Path("outputs/results/candidates.csv")
OPEN_SCORES = panel.EIT / "outputs/results/models.csv"  # each open model's score on everything-is-tokens
REAL, GUESS, DECOY, RANDOM = "real", "guess", "decoy", "random"
DECOYS = 9  # with the real word, a question shows ten hard words
APOSTROPHES = str.maketrans({"\u2018": "'", "\u2019": "'", "\u02bc": "'"})  # typographic ones, made straight


@dataclass(frozen=True)
class Candidate:
    word: str  # normalized: how it is shown, and how an answer is matched to it
    kind: str  # REAL, GUESS, DECOY or RANDOM
    models: int  # how many open models guessed it
    best_model: str  # the best of them, by its everything-is-tokens score: "" if none guessed it
    best_score: float  # that model's score: 0.0 if none guessed it


@dataclass(frozen=True)
class Question:
    doc_id: str
    start: (
        int  # the byte offset where the text a model reads ends: the whitespace before the word, or the word
    )
    candidates: list[Candidate]  # in the order shown


def open_scores() -> dict[str, float]:
    """Each open model's score on everything-is-tokens, from the submodule's committed results."""
    with OPEN_SCORES.open(newline="") as handle:
        return {row["model"]: float(row["score"]) for row in csv.DictReader(handle)}


def normalized(word: str) -> str:
    """The word in the one form candidates are shown and compared in, so spellings that differ only in
    typography are one candidate, and a model that retypes a candidate still names it:

    - Invisible formatting characters, such as soft hyphens, are dropped.
    - Unicode's compatibility forms are folded (NFKC): a narrow no-break space is a space, a full-width
      digit a digit, a superscript 1 a 1.
    - Typographic apostrophes are straight ones.
    - Whitespace is single spaces, with none at either end.

    Case is kept: `The` and `the` are different text. Normalizing a normalized word changes nothing: the
    formatting characters go first, so none is left to keep a letter and its accent apart."""
    word = "".join(character for character in word if unicodedata.category(character) != "Cf")
    word = unicodedata.normalize("NFKC", word).translate(APOSTROPHES)
    return " ".join(word.split())


def candidates(  # noqa: PLR0913 -- a question's six ingredients: a bundle would only rename them
    real: str,
    guesses: dict[str, str],
    scores: dict[str, float],
    decoys: list[str],
    pool: list[str],
    *,
    seed: str,
) -> list[Candidate]:
    """One question's candidates, normalized and shuffled. guesses maps each open model that made a guess
    to its guess, and scores each open model to its score. decoys holds hard words that could stand
    beside the real one, most wanted first: the first DECOYS that no candidate matches are taken. pool
    holds the document's words, repeats included: the random word is the first of them, in a shuffled
    order, that no candidate matches. A match sets case aside. seed fixes both shuffles, so every closed
    model is shown the same order."""
    real = normalized(real)
    backers: dict[str, list[str]] = {real: []}
    for model, word in guesses.items():
        backers.setdefault(normalized(word), []).append(model)
    rng = random.Random(seed)  # noqa: S311 -- a reproducible shuffle, not a secret
    found = [
        Candidate(word, REAL if word == real else GUESS, len(models), *best(models, scores))
        for word, models in backers.items()
    ]
    taken = {word.casefold() for word in backers}
    for word in map(normalized, decoys):
        if len(found) < len(backers) + DECOYS and word.casefold() not in taken:
            found.append(Candidate(word, DECOY, 0, "", 0.0))
            taken.add(word.casefold())
    shuffled = (normalized(word) for word in rng.sample(pool, len(pool)))
    if spare := next((word for word in shuffled if word.casefold() not in taken), None):
        found.append(Candidate(spare, RANDOM, 0, "", 0.0))
    found.sort(key=lambda candidate: candidate.word)  # so the order shown depends on the seed alone
    rng.shuffle(found)
    return found


def best(models: list[str], scores: dict[str, float]) -> tuple[str, float]:
    """The best-scoring of the models and its score: ("", 0.0) of none."""
    if not models:
        return "", 0.0
    top = max(models, key=lambda model: scores[model])
    return top, scores[top]


def build(documents: list[inputs.Document], models: list[inputs.Model]) -> list[Question]:
    """A question for every hard word that every open model has continued from (make guesses), in the
    hard words' order."""
    scores = open_scores()
    by_id = {document.doc_id: document for document in documents}
    listed = hard.read()
    texts, handles = [], []  # each hard word as shown, and whether it follows an @
    for word in listed:
        data = by_id[word.doc_id].text.encode("utf-8")
        texts.append(normalized(data[word.word.first : word.word.end].decode("utf-8")))
        handles.append(data[: word.word.first].endswith(b"@"))
    written = {}
    pools: dict[str, list[str]] = {}
    read: dict[str, list[tuple[int, str]]] = {}
    built = []
    for index, word in enumerate(listed):
        document = by_id[word.doc_id]
        if document.doc_id not in written:
            written[document.doc_id] = {model.name: cache.cached(document, model) for model in models}
            pools[document.doc_id] = pool(document.text)
            read[document.doc_id] = read_by(document.text)
        start = word.word.start
        if any(start not in cuts for cuts in written[document.doc_id].values()):
            continue
        spaced = word.word.first > start
        guesses = {
            model: guess
            for model, cuts in written[document.doc_id].items()
            if (guess := cache.guess(cuts[start], spaced=spaced)) is not None
        }
        seed = hashlib.sha256(f"{document.doc_id}:{start}".encode()).hexdigest()
        met = {text for end, text in read[document.doc_id] if end <= start}
        own, others = beside(index, listed, texts, handles)
        decoys = alike(own, others, met, used=texts[index].casefold() in met, seed=seed)
        found = candidates(texts[index], guesses, scores, decoys, pools[document.doc_id], seed=seed)
        built.append(Question(document.doc_id, start, found))
    return built


def beside(
    index: int, listed: list[hard.HardWord], texts: list[str], handles: list[bool]
) -> tuple[list[str], list[str]]:
    """The hard words other than the index-th, as shown: its document's, hardest first, and the other
    documents', sorted. Only handles if it is a handle (handles says which hard words follow an @), and
    no handle if it isn't: a reader can tell the two apart by the @ alone."""
    doc_id = listed[index].doc_id
    peers = [place for place in range(len(listed)) if place != index and handles[place] == handles[index]]
    own = [texts[place] for place in peers if listed[place].doc_id == doc_id]
    others = sorted({texts[place] for place in peers if listed[place].doc_id != doc_id})
    return own, others


def alike(own: list[str], others: list[str], met: set[str], *, used: bool, seed: str) -> list[str]:
    """The hard words that could stand beside a question's real one, most wanted first: its document's
    other hard words, then the other documents' in a shuffled order. Each is like the real word in
    whether the text so far has used it (met holds the text's words, case folded, and used says whether
    the real word is one). A hard word is nearly always a word's first use, so a decoy already read
    would point to the real word as the one that hasn't been."""
    rng = random.Random(f"{seed}:decoys")  # noqa: S311 -- a reproducible shuffle, not a secret
    wanted = [*own, *rng.sample(others, len(others))]
    return [word for word in wanted if (word.casefold() in met) == used]


def read_by(text: str) -> list[tuple[int, str]]:
    """Each word of a text, case folded, with the byte offset it ends at: a reader stopped at an offset
    has met the words that end by it."""
    data = text.encode("utf-8")
    return [
        (word.end, normalized(data[word.first : word.end].decode("utf-8")).casefold())
        for word in words.split(text)
    ]


def pool(text: str) -> list[str]:
    """The words a document's random words are drawn from: every word outside a link, repeats included."""
    data = text.encode("utf-8")
    found = words.split(text)
    return [
        data[word.first : word.end].decode("utf-8")
        for word, inside in zip(found, words.in_link(text, found), strict=True)
        if not inside
    ]


def write(questions: list[Question]) -> None:
    CANDIDATES.parent.mkdir(parents=True, exist_ok=True)
    with CANDIDATES.open("w", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(["doc_id", "start", "number", "word", "kind", "models", "best_model", "best_score"])
        for question in questions:
            for number, candidate in enumerate(question.candidates, start=1):
                writer.writerow(
                    [
                        question.doc_id,
                        question.start,
                        number,
                        candidate.word,
                        candidate.kind,
                        candidate.models,
                        candidate.best_model,
                        repr(candidate.best_score),  # exact: rounding would tie two open models' scores
                    ]
                )


def read() -> list[Question]:
    """outputs/results/candidates.csv's questions, in its order."""
    found: dict[tuple[str, int], list[Candidate]] = {}
    with CANDIDATES.open(newline="") as handle:
        for row in csv.DictReader(handle):
            found.setdefault((row["doc_id"], int(row["start"])), []).append(
                Candidate(
                    row["word"], row["kind"], int(row["models"]), row["best_model"], float(row["best_score"])
                )
            )
    return [Question(doc_id, start, listed) for (doc_id, start), listed in found.items()]
