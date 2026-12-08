"""Phrases: where in a document the closed models are asked what comes next. A phrase is six tokens in a row,
as the month's best open model splits the text, that make whole words. A document's places are phrases of its
text picked at random."""

import random
import re
from dataclasses import dataclass
from itertools import accumulate

from tokenizers import Tokenizer

TOKENS = 6  # in a phrase
PASSAGE = 900  # characters of the text before a phrase that a closed model is shown, at most
PLACES = 15  # picked in a document: those the closed models are asked about, and spares
# What a phrase may not hold: a handle, a link, what could pass for a tag, or part of a character.
BARRED = re.compile(r"@\w|\]\(|://|[<>\ufffd]")


@dataclass(frozen=True)
class Phrase:
    """A phrase's place in a text, as character offsets. The space before its first word is part of it."""

    start: int
    stop: int

    def overlaps(self, other: "Phrase") -> bool:
        return self.start < other.stop and other.start < self.stop


def whole_words(written: str, after: str) -> bool:
    """Whether a phrase's text is whole words on one line, from what is written after it: one space, then text
    that holds a letter or digit and nothing BARRED, as far as a space or the end of the line."""
    return (
        written[:1] == " "
        and written[1:2] != " "
        and "\n" not in written
        and any(character.isalnum() for character in written)
        and not BARRED.search(written)
        and after[:1] in (" ", "\n")
    )


def find(text: str, tokenizer: Tokenizer) -> list[Phrase]:
    """Every phrase of the text with enough text before it to show, in the text's order."""
    offsets = tokenizer.encode(text, add_special_tokens=False).offsets
    # A token starts where the one before it ends, so a space the tokenizer trimmed from it is still its own.
    edges = [0, *accumulate((end for _, end in offsets), max)]
    spans = [Phrase(start, stop) for start, stop in zip(edges, edges[TOKENS:], strict=False)]
    return [
        span
        for span in spans
        if span.start >= PASSAGE
        and whole_words(text[span.start : span.stop], text[span.stop : span.stop + 1])
    ]


def pick(doc_id: str, found: list[Phrase]) -> list[Phrase]:
    """The document's places, in the random order they are taken in: PLACES of the phrases found in it, none
    overlapping another."""
    shuffled = found[:]
    random.Random(f"{doc_id} random").shuffle(shuffled)  # noqa: S311 -- a reproducible shuffle, not a secret
    places: list[Phrase] = []
    for phrase in shuffled:
        if len(places) == PLACES:
            break
        if not any(phrase.overlaps(place) for place in places):
            places.append(phrase)
    return places
