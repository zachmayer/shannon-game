"""Words: the units every model is compared on, whatever its tokenizer. A document is split into words
once, by the Unicode standard's rules, and each model's loss on its own tokens is then shared out over
the words' bytes."""

from dataclasses import dataclass
from itertools import chain, pairwise

import numpy as np
import regex

# Unicode's default word boundaries (UAX #29): "don't", "3.14", "snake_case" and "example.com" are each one
# word; a Chinese character or Japanese hiragana is a word of its own, and a katakana run is one word.
BOUNDARY = regex.compile(r"\b", regex.WORD)
# A Markdown link's address: the part in parentheses of [text](address), which may hold one pair of
# parentheses of its own, and the whole of an autolink, <address>.
INLINE_ADDRESS = regex.compile(r"\]\(((?:[^()\s\\]|\\.|\([^()\s]*\))+)\)")
AUTOLINK_ADDRESS = regex.compile(r"<(https?://[^<>\s]+)>")


@dataclass(frozen=True)
class Word:
    """One word's place in a text, as UTF-8 byte offsets. The whitespace before a word belongs to it, as it
    does in almost every tokenizer (" the" is one token), so a word's loss is its tokens' loss."""

    start: int  # where the whitespace before the word begins: the word itself, if there is none
    first: int  # the word's first character
    end: int  # just past the word's last character


def split(text: str) -> list[Word]:
    """The text's words, in order. A word holds at least one letter or digit. Punctuation and symbols
    between words belong to no word: models are scored on them, but never asked about them."""
    cuts = sorted({0, len(text), *(match.start() for match in BOUNDARY.finditer(text))})
    byte_at = byte_offsets(text)
    words: list[Word] = []
    space: int | None = None  # where the run of whitespace just before this piece began, if there is one
    for start, end in pairwise(cuts):
        piece = text[start:end]
        if piece.isspace():
            space = start if space is None else space
            continue
        if any(character.isalnum() for character in piece):
            begin = start if space is None else space
            words.append(Word(int(byte_at[begin]), int(byte_at[start]), int(byte_at[end])))
        space = None
    return words


def in_address(text: str, found: list[Word]) -> np.ndarray:
    """Whether each word is inside a Markdown link's address. Models are scored on those words, but
    the game never plays them: an address is copied, not written, and a tweet's nineteen-digit number
    would be the hardest word of any document that links to one."""
    inside = np.zeros(len(text), dtype=bool)
    for match in chain(INLINE_ADDRESS.finditer(text), AUTOLINK_ADDRESS.finditer(text)):
        inside[match.start(1) : match.end(1)] = True
    at_byte = np.repeat(inside, np.diff(byte_offsets(text)))
    return at_byte[np.array([word.first for word in found], dtype=np.intp)]


def byte_offsets(text: str) -> np.ndarray:
    """The UTF-8 byte offset of each character of the text, then of its end: one more entry than the text
    has characters."""
    points = np.frombuffer(text.encode("utf-32-le"), dtype="<u4")
    widths = 1 + (points >= 0x80) + (points >= 0x800) + (points >= 0x10000)  # noqa: PLR2004 -- UTF-8's steps
    return np.concatenate(([0], np.cumsum(widths)))


def token_ends(offsets: list[tuple[int, int]], text: str) -> np.ndarray:
    """The byte offset where each token ends, from a tokenizer's (start, end) character offsets. A token
    covers the text from the end of the token before it, so a space the tokenizer trimmed from the offsets
    of " the" is still that token's. Pieces of one character end where the character does."""
    ends = np.maximum.accumulate(np.array([end for _, end in offsets], dtype=np.int64))
    if len(ends) == 0 or ends[-1] != len(text):
        msg = f"The tokens end at character {ends[-1] if len(ends) else 0} of {len(text)}: {text[:60]!r}"
        raise ValueError(msg)
    return byte_offsets(text)[ends]


def loss_between(ends: np.ndarray, losses: np.ndarray, starts: np.ndarray, stops: np.ndarray) -> np.ndarray:
    """The loss on each span of bytes [start, stop), from each token's end and loss. A token's loss is
    spread evenly over its bytes: a token inside one span counts whole, and one that straddles two is
    split between them by bytes. Spans that tile the text sum to the text's whole loss."""
    if len(ends) != len(losses) or np.any(np.diff(ends) < 0):
        msg = f"{len(ends)} token ends, in order, should match {len(losses)} losses"
        raise ValueError(msg)
    total = np.cumsum(losses, dtype=np.float64)
    # Tokens ending at the same byte (pieces of one character) count as one token: keep the last of each.
    last = np.append(ends[1:] != ends[:-1], True) & (ends > 0)
    byte, loss_to = np.concatenate(([0], ends[last])), np.concatenate(([0.0], total[last]))
    return np.interp(stops, byte, loss_to) - np.interp(starts, byte, loss_to)
