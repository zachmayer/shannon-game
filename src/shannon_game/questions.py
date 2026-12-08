"""Questions: one per picked word. Its candidates are the real word and up to nine others: the first
distinct words the month's best open model wrote there, in continuations sampled from the text before
the word. They are shown in a fixed shuffled order. outputs/results/candidates.csv lists them, in git:
the closed models' test needs nothing else but the documents."""

import csv
import random
import unicodedata
from collections import Counter
from collections.abc import Iterable
from dataclasses import dataclass
from enum import StrEnum
from pathlib import Path

from everything_is_tokens.inputs import Document, Model

from shannon_game import picks, words
from shannon_game.samples import cache
from shannon_game.words import Word

CANDIDATES = Path("outputs/results/candidates.csv")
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


class Kind(StrEnum):
    REAL = "real"
    SAMPLED = "sampled"


@dataclass(frozen=True)
class Candidate:
    word: str  # normalized: how it is shown, and how an answer is matched to it
    kind: Kind


@dataclass(frozen=True)
class Question:
    doc_id: str
    cut: int  # the byte offset where the text a model reads ends: its word's cut
    candidates: tuple[Candidate, ...]  # in the order shown

    @property
    def words(self) -> list[str]:
        return [candidate.word for candidate in self.candidates]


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
    finished = text.split()
    if not text[-1:].isspace():
        finished = finished[:-1]
    if not finished:
        return None
    word = normalized(finished[0])
    return None if any(mark in word for mark in LINK) else word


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
    written_words = words.split(written)
    if not written_words:
        return False
    word = written_words[0]
    return word.cut == 0 and (word.first > 0) == spaced and word.end < len(written.encode("utf-8"))


def candidates(real: str, sampled: list[str], *, seed: str) -> tuple[Candidate, ...] | None:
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
    wrong = [Candidate(word, Kind.SAMPLED) for word in list(others.values())[:OTHERS]]
    shown = [Candidate(real, Kind.REAL), *wrong]
    shown.sort(key=lambda candidate: candidate.word)  # so the order shown depends on the seed alone
    random.Random(seed).shuffle(shown)  # noqa: S311 -- a reproducible shuffle, not a secret
    return tuple(shown)


def question_at(doc_id: str, word: Word, data: bytes, samples: list[str]) -> Question | str:
    """A picked word's question, from the document's bytes and the continuations sampled where the word
    starts: or why it has none."""
    real = first_word(data[word.first : word.first + REACH].decode("utf-8", errors="ignore"))
    if real is None:
        return NO_REAL_WORD
    begun = [text for text in samples if begins_a_word(text, spaced=word.first > word.cut)]
    sampled = [first for text in begun if (first := first_word(text)) is not None]
    # k1: candidates of one word. The seed is the one the design pilot's questions were shuffled with.
    shown = candidates(real, sampled, seed=f"{doc_id}:{word.cut}:k1")
    return TOO_FEW if shown is None else Question(doc_id, word.cut, shown)


def build(documents: Iterable[Document], model: Model) -> tuple[list[Question], Counter[str]]:
    """A question for every picked word that has one, in the picks' order, from the open model's samples
    (make samples); and how many picked words have none, by reason."""
    picked = picks.read()
    questions: list[Question] = []
    skipped: Counter[str] = Counter()
    for document in documents:
        samples = cache.cached(document, model)
        data = document.text.encode("utf-8")
        for word in picked[document.doc_id]:
            if word.cut not in samples:
                msg = (
                    f"{model.name} has no current samples at byte {word.cut} of {document.doc_id}: "
                    "run make samples"
                )
                raise ValueError(msg)
            question = question_at(document.doc_id, word, data, samples[word.cut])
            if isinstance(question, Question):
                questions.append(question)
            else:
                skipped[question] += 1
    return questions, skipped


def write(questions: list[Question]) -> None:
    CANDIDATES.parent.mkdir(parents=True, exist_ok=True)
    with CANDIDATES.open("w", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(["doc_id", "cut", "number", "word", "kind"])
        for question in questions:
            for number, candidate in enumerate(question.candidates, start=1):
                writer.writerow([question.doc_id, question.cut, number, candidate.word, candidate.kind])


def by_document(questions: list[Question]) -> dict[str, list[Question]]:
    """Each document's questions, in the text's order, by doc_id."""
    grouped: dict[str, list[Question]] = {question.doc_id: [] for question in questions}
    for question in sorted(questions, key=lambda question: question.cut):
        grouped[question.doc_id].append(question)
    return grouped


def read() -> list[Question]:
    """outputs/results/candidates.csv's questions, in its order."""
    shown: dict[tuple[str, int], list[Candidate]] = {}
    with CANDIDATES.open(newline="") as handle:
        for row in csv.DictReader(handle):
            candidate = Candidate(row["word"], Kind(row["kind"]))
            shown.setdefault((row["doc_id"], int(row["cut"])), []).append(candidate)
    return [Question(doc_id, cut, tuple(listed)) for (doc_id, cut), listed in shown.items()]
