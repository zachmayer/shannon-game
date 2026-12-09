"""Questions: ten candidates for the phrase at each of a document's places: the real phrase, eight that the
open model wrote there, and one from elsewhere in the document.
outputs/results/candidates.csv lists them, in git: the closed models' test needs nothing else but the
documents."""

import csv
import random
import unicodedata
from collections.abc import Iterable
from dataclasses import dataclass
from pathlib import Path

from tokenizers import Tokenizer

from shannon_game import month, phrases
from shannon_game.month import Document, OpenModel
from shannon_game.phrases import PASSAGE, Phrase
from shannon_game.samples import Sample, cache

CANDIDATES = Path("outputs/results/candidates.csv")
COUNT = 10  # questions a document: any number the PLACES sampled can fill
WRITTEN = 8  # candidates the open model wrote
# Apostrophes and quotation marks, made straight single ones: OpenAI's API rejects an answer's choices if one
# holds a double one.
STRAIGHT = str.maketrans(dict.fromkeys('\u2018\u2019\u02bc"\u201c\u201d\u201e\u201f', "'"))


@dataclass(frozen=True)
class Question:
    doc_id: str
    cut: int  # the character offset where the text before the phrase ends
    # The candidates in the official order: the real phrase, the open model's, likeliest first, and the one
    # from elsewhere. Each is normalized: that is how it is shown, and how an answer spells it.
    official: tuple[str, ...]

    @property
    def shown(self) -> list[str]:
        """The candidates in the order every closed model is shown them: shuffled, and the same each time."""
        shuffled = sorted(self.official)
        seed = f"{self.doc_id} {self.cut} shown"
        random.Random(seed).shuffle(shuffled)  # noqa: S311 -- a reproducible shuffle, not a secret
        return shuffled


def normalized(phrase: str) -> str:
    """The phrase in the one form candidates are shown and compared in, so spellings that differ only in
    typography are one candidate:

    - Invisible formatting characters, such as soft hyphens, are dropped.
    - Unicode's compatibility forms are folded (NFKC): a narrow no-break space is a space, a full-width
      digit a digit, a superscript 1 a 1.
    - Apostrophes and quotation marks are straight single ones.
    - Whitespace is single spaces, with none at either end.

    Case is kept: `The` and `the` are different text. Normalizing a normalized phrase changes nothing: the
    formatting characters go first, so none is left to keep a letter and its accent apart."""
    phrase = "".join(character for character in phrase if unicodedata.category(character) != "Cf")
    phrase = unicodedata.normalize("NFKC", phrase).translate(STRAIGHT)
    return " ".join(phrase.split())


def same(candidate: str) -> str:
    """What two candidates share when they differ only in case or punctuation: `the setup,` and `The setup.`
    are one candidate, and the first met is kept."""
    kept = "".join(
        character for character in candidate.casefold() if character.isalnum() or character.isspace()
    )
    return " ".join(kept.split())


def written(real: str, samples: list[Sample]) -> list[str]:
    """The open model's candidates, likeliest first: the first WRITTEN different phrases it drew that are
    whole words, as the real phrase is, and aren't the real phrase. Fewer, if its samples hold fewer."""
    different: dict[str, tuple[float, str]] = {}
    for sample in samples:
        phrase = normalized(sample.phrase)
        if phrases.whole_words(sample.phrase, sample.after) and same(phrase) != same(real):
            different.setdefault(same(phrase), (sample.logprob, phrase))
    return [phrase for _, phrase in sorted(list(different.values())[:WRITTEN], reverse=True)]


def elsewhere(document: Document, place: Phrase, found: list[Phrase], others: list[str]) -> str:
    """A random phrase from elsewhere in the document: one of those found in it, outside the passage shown
    before this place, that isn't the same as another candidate. No other place plays a part, so asking at
    more of them changes no question."""
    used = {same(candidate) for candidate in others}
    far = [phrase for phrase in found if phrase.stop <= place.start - PASSAGE or phrase.start >= place.stop]
    seed = f"{document.doc_id} {place.start} elsewhere"
    drawn = random.Random(seed).sample(far, len(far))  # noqa: S311 -- reproducible, not a secret
    texts = (normalized(document.text[phrase.start : phrase.stop]) for phrase in drawn)
    return next(text for text in texts if same(text) not in used)


def in_document(
    document: Document, model: OpenModel, tokenizer: Tokenizer, asked: set[tuple[str, int]]
) -> list[Question]:
    """The document's questions, in the text's order: at the first COUNT of its places where the open model's
    samples (make samples) hold enough different phrases, those asked about before coming first."""
    samples = cache.cached(document, model)
    found = phrases.find(document.text, tokenizer)
    places = phrases.pick(document.doc_id, found)
    places.sort(key=lambda place: (document.doc_id, place.start) not in asked)
    questions: list[Question] = []
    for place in places:
        if place.start not in samples:
            msg = f"{model.name} has no current samples of {document.doc_id} at {place.start}: make samples"
            raise ValueError(msg)
        real = normalized(document.text[place.start : place.stop])
        others = written(real, samples[place.start])
        if len(others) == WRITTEN:
            other = elsewhere(document, place, found, [real, *others])
            questions.append(Question(document.doc_id, place.start, (real, *others, other)))
    if len(questions) < COUNT:
        msg = (
            f"{model.name}'s samples hold {WRITTEN} different phrases at only {len(questions)} places of "
            f"{document.doc_id}, which needs {COUNT}"
        )
        raise ValueError(msg)
    return sorted(questions[:COUNT], key=lambda question: question.cut)


def build(documents: Iterable[Document], model: OpenModel) -> list[Question]:
    """Every document's questions, with candidates by the open model, at Gemma's places: those that
    candidates.csv asks at already, as far as it can."""
    tokenizer = month.tokenizer(month.GEMMA.hf, month.GEMMA.revision)
    asked = {(question.doc_id, question.cut) for question in read()} if CANDIDATES.exists() else set()
    return [question for document in documents for question in in_document(document, model, tokenizer, asked)]


def write(questions: list[Question]) -> None:
    CANDIDATES.parent.mkdir(parents=True, exist_ok=True)
    with CANDIDATES.open("w", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(["doc_id", "cut", "rank", "candidate"])
        for question in questions:
            for rank, candidate in enumerate(question.official, start=1):
                writer.writerow([question.doc_id, question.cut, rank, candidate])


def by_document(questions: list[Question]) -> dict[str, list[Question]]:
    """Each document's questions, in the text's order, by doc_id."""
    grouped: dict[str, list[Question]] = {question.doc_id: [] for question in questions}
    for question in sorted(questions, key=lambda question: question.cut):
        grouped[question.doc_id].append(question)
    return grouped


def read() -> list[Question]:
    """outputs/results/candidates.csv's questions, in its order."""
    official: dict[tuple[str, int], list[str]] = {}
    with CANDIDATES.open(newline="") as handle:
        for row in csv.DictReader(handle):
            official.setdefault((row["doc_id"], int(row["cut"])), []).append(row["candidate"])
    return [Question(doc_id, cut, tuple(listed)) for (doc_id, cut), listed in official.items()]
