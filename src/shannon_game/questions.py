"""Questions: one per hard word. Its candidates are the real word, the open models' distinct guesses and
one word picked at random from the document's words outside link addresses, in a fixed shuffled order.
outputs/results/candidates.csv lists them, in git: the closed models' test needs nothing else but the
documents."""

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
REAL, GUESS, RANDOM = "real", "guess", "random"
APOSTROPHES = str.maketrans({"\u2018": "'", "\u2019": "'", "\u02bc": "'"})  # typographic ones, made straight


@dataclass(frozen=True)
class Candidate:
    word: str  # normalized: how it is shown, and how an answer is matched to it
    kind: str  # REAL, GUESS or RANDOM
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


def candidates(
    real: str, guesses: dict[str, str], scores: dict[str, float], pool: list[str], seed: str
) -> list[Candidate]:
    """One question's candidates, normalized and shuffled. guesses maps each open model that made a guess
    to its guess, scores each open model to its score, and pool holds the document's words, repeats
    included: the random word is the first of them, in a shuffled order, that isn't already a candidate.
    seed fixes both shuffles, so every closed model is shown the same order."""
    real = normalized(real)
    backers: dict[str, list[str]] = {real: []}
    for model, word in guesses.items():
        backers.setdefault(normalized(word), []).append(model)
    rng = random.Random(seed)  # noqa: S311 -- a reproducible shuffle, not a secret
    found = [
        Candidate(word, REAL if word == real else GUESS, len(models), *best(models, scores))
        for word, models in backers.items()
    ]
    shuffled = (normalized(word) for word in rng.sample(pool, len(pool)))
    if spare := next((word for word in shuffled if word not in backers), None):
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
    written = {}
    pools: dict[str, list[str]] = {}
    built = []
    for word in hard.read():
        document = by_id[word.doc_id]
        if document.doc_id not in written:
            written[document.doc_id] = {model.name: cache.cached(document, model) for model in models}
            pools[document.doc_id] = pool(document.text)
        start = word.word.start
        if any(start not in cuts for cuts in written[document.doc_id].values()):
            continue
        data = document.text.encode("utf-8")
        spaced = word.word.first > start
        guesses = {
            model: guess
            for model, cuts in written[document.doc_id].items()
            if (guess := cache.guess(cuts[start], spaced=spaced)) is not None
        }
        real = data[word.word.first : word.word.end].decode("utf-8")
        seed = hashlib.sha256(f"{document.doc_id}:{start}".encode()).hexdigest()
        found = candidates(real, guesses, scores, pools[document.doc_id], seed)
        built.append(Question(document.doc_id, start, found))
    return built


def pool(text: str) -> list[str]:
    """The words a document's random words are drawn from: every word outside a link's address, repeats
    included."""
    data = text.encode("utf-8")
    found = words.split(text)
    return [
        data[word.first : word.end].decode("utf-8")
        for word, inside in zip(found, words.in_address(text, found), strict=True)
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
