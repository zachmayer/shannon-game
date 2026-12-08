"""Questions: one per picked word. Its candidates are the real word and up to nine others: the first
distinct words the month's best open model wrote there, in continuations sampled from the text before
the word. They are shown in a fixed shuffled order. outputs/results/candidates.csv lists them, in git:
the closed models' test needs nothing else but the documents."""

import csv
import random
import unicodedata
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

from everything_is_tokens import inputs

from shannon_game import picks, words
from shannon_game.sample import SAMPLING, cache
from shannon_game.words import Word

CANDIDATES = Path("outputs/results/candidates.csv")
REAL, SAMPLED = "real", "sampled"
OTHERS = 9  # sampled candidates shown beside the real word, at most
FEWEST = 3  # a word with fewer distinct sampled candidates has no question
REACH = 1000  # bytes after a word's first that its end is looked for in
LINK = ("[", "](", "://")  # Markdown link syntax: a candidate that holds any is left out
# Typographic apostrophes and quotation marks, made straight: some models retype them that way.
STRAIGHT = str.maketrans(
    {"\u2018": "'", "\u2019": "'", "\u02bc": "'", "\u201c": '"', "\u201d": '"', "\u201e": '"', "\u201f": '"'}
)
NO_REAL_WORD = "the real word holds link syntax, or the text ends"
TOO_FEW = f"fewer than {FEWEST} sampled candidates"


@dataclass(frozen=True)
class Candidate:
    word: str  # normalized: how it is shown, and how an answer is matched to it
    kind: str  # REAL or SAMPLED


@dataclass(frozen=True)
class Question:
    doc_id: str
    # the byte offset where the text a model reads ends: the whitespace before the word, or the word
    start: int
    candidates: list[Candidate]  # in the order shown


def normalized(word: str) -> str:
    """The word in the one form candidates are shown and compared in, so spellings that differ only in
    typography are one candidate, and a model that retypes a candidate still names it:

    - Invisible formatting characters, such as soft hyphens, are dropped.
    - Unicode's compatibility forms are folded (NFKC): a narrow no-break space is a space, a full-width
      digit a digit, a superscript 1 a 1.
    - Typographic apostrophes and quotation marks are straight ones.
    - Whitespace is single spaces, with none at either end.

    Case is kept: `The` and `the` are different text. Normalizing a normalized word changes nothing: the
    formatting characters go first, so none is left to keep a letter and its accent apart."""
    word = "".join(character for character in word if unicodedata.category(character) != "Cf")
    word = unicodedata.normalize("NFKC", word).translate(STRAIGHT)
    return " ".join(word.split())


def first_word(text: str) -> str | None:
    """The text's first word as a candidate shows it: everything up to the next whitespace, so the
    punctuation written against a word comes with it (`setup,`), normalized. None if the text stops
    before whitespace ends the word, which may then be unfinished, or if the word holds link syntax."""
    found = text.split()
    if not text[-1:].isspace():
        found = found[:-1]
    if not found:
        return None
    candidate = normalized(found[0])
    return None if any(mark in candidate for mark in LINK) else candidate


def same(candidate: str) -> str:
    """What two candidates share when they differ only in case or punctuation: `setup,` and `Setup.` are
    one candidate, and the first met is kept."""
    kept = "".join(
        character for character in candidate.casefold() if character.isalnum() or character.isspace()
    )
    return " ".join(kept.split())


def begins_a_word(written: str, *, spaced: bool) -> bool:
    """Whether a continuation begins a word where the real word begins, and writes past it. spaced says
    whether whitespace comes before the real word. The continuation must start the same way: one with no
    space before it, where the real word has one, is the end of the word before, and one that starts
    with punctuation is writing a later word."""
    written = written.rstrip("\ufffd")  # the last token stopped inside a character
    found = words.split(written)
    data = written.encode("utf-8")
    return bool(found) and found[0].start == 0 and (found[0].first > 0) == spaced and found[0].end < len(data)


def candidates(real: str, sampled: list[str], *, seed: str) -> list[Candidate] | None:
    """One question's candidates: the real word and the first OTHERS distinct words among sampled, the
    first words of a cut's samples in the order they were drawn. A sampled word that is the real one,
    case and punctuation aside, isn't a candidate twice. None if fewer than FEWEST others are left. The
    seed fixes the shuffle, so every closed model is shown the same order."""
    others: dict[str, str] = {}
    for word in sampled:
        if same(word) != same(real):
            others.setdefault(same(word), word)
    if len(others) < FEWEST:
        return None
    found = [Candidate(real, REAL), *(Candidate(word, SAMPLED) for word in list(others.values())[:OTHERS])]
    found.sort(key=lambda candidate: candidate.word)  # so the order shown depends on the seed alone
    random.Random(seed).shuffle(found)  # noqa: S311 -- a reproducible shuffle, not a secret
    return found


def question(doc_id: str, word: Word, data: bytes, samples: list[str]) -> Question | str:
    """A picked word's question, from the document's bytes and the continuations sampled where the word
    starts: or why it has none."""
    real = first_word(data[word.first : word.first + REACH].decode("utf-8", errors="ignore"))
    if real is None:
        return NO_REAL_WORD
    begun = [text for text in samples if begins_a_word(text, spaced=word.first > word.start)]
    sampled = [found for text in begun if (found := first_word(text)) is not None]
    # k1: candidates of one word. The seed is the one the design pilot's questions were shuffled with.
    found = candidates(real, sampled, seed=f"{doc_id}:{word.start}:k1")
    return TOO_FEW if found is None else Question(doc_id, word.start, found)


def build(documents: list[inputs.Document], model: inputs.Model) -> tuple[list[Question], Counter[str]]:
    """A question for every picked word that has one, in the picks' order, from the samples the open
    model drew under SAMPLING (make samples); and how many picked words have none, by reason."""
    by_id = {document.doc_id: document for document in documents}
    drawn: dict[str, dict[int, list[str]]] = {}
    built: list[Question] = []
    skipped: Counter[str] = Counter()
    for pick in picks.read():
        document = by_id[pick.doc_id]
        if document.doc_id not in drawn:
            drawn[document.doc_id] = cache.cached(document, model, SAMPLING)
        if pick.word.start not in drawn[document.doc_id]:
            msg = (
                f"{model.name} has no current samples at byte {pick.word.start} of {document.doc_id}: "
                "run make samples"
            )
            raise ValueError(msg)
        samples = drawn[document.doc_id][pick.word.start]
        made = question(document.doc_id, pick.word, document.text.encode("utf-8"), samples)
        if isinstance(made, Question):
            built.append(made)
        else:
            skipped[made] += 1
    return built, skipped


def write(questions: list[Question]) -> None:
    CANDIDATES.parent.mkdir(parents=True, exist_ok=True)
    with CANDIDATES.open("w", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(["doc_id", "start", "number", "word", "kind"])
        for found in questions:
            for number, candidate in enumerate(found.candidates, start=1):
                writer.writerow([found.doc_id, found.start, number, candidate.word, candidate.kind])


def read() -> list[Question]:
    """outputs/results/candidates.csv's questions, in its order."""
    found: dict[tuple[str, int], list[Candidate]] = {}
    with CANDIDATES.open(newline="") as handle:
        for row in csv.DictReader(handle):
            found.setdefault((row["doc_id"], int(row["start"])), []).append(
                Candidate(row["word"], row["kind"])
            )
    return [Question(doc_id, start, listed) for (doc_id, start), listed in found.items()]
