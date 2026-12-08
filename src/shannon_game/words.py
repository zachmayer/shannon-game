"""Words: the units every model is compared on, whatever its tokenizer. A document is split into words
once, by the rule of NLTK's WordPunctTokenizer, and each model's loss on its own tokens is then shared out
over the words' bytes."""

from dataclasses import dataclass
from itertools import chain

import numpy as np
import regex

# NLTK's WordPunctTokenizer: a piece is a run of letters, digits and underscores, or a run of other
# characters that aren't whitespace. "don't" is three pieces (don, ', t) and so is "3.14"; "snake_case" is
# one. NLTK runs this pattern on the regex package, as here: Python's re reads "²", emoji joiners and
# combining marks differently.
PIECE = regex.compile(r"\w+|[^\w\s]+")
# A Markdown link, [text](address), or image, ![text](address). The address may hold one pair of parentheses
# of its own. The text may hold one pair of square brackets, and never a blank line. An autolink,
# <address>, is all address.
ADDRESS = r"(?:[^()\s\\]|\\.|\([^()\s]*\))+"
INLINE_ADDRESS = regex.compile(rf"\]\(({ADDRESS})\)")
AUTOLINK_ADDRESS = regex.compile(r"<(https?://[^<>\s]+)>")
LINK_TEXT = regex.compile(rf"\[((?:[^\[\]\\\n]|\n(?!\n)|\\.|\[[^\[\]\n]*\])*)\]\({ADDRESS}\)")


@dataclass(frozen=True)
class Word:
    """One word's place in a text, as UTF-8 byte offsets. The whitespace before a word belongs to it, as it
    does in almost every tokenizer (" the" is one token), so a word's loss is its tokens' loss."""

    start: int  # where the whitespace before the word begins: the word itself, if there is none
    first: int  # the word's first character
    end: int  # just past the word's last character


def split(text: str) -> list[Word]:
    """The text's words, in order: the pieces that hold a letter or digit. Punctuation and symbols
    between words belong to no word: models are scored on them, but never asked about them."""
    byte_at = byte_offsets(text)
    words: list[Word] = []
    before = 0  # where the piece before this one ended: the whitespace since then is this piece's
    for piece in PIECE.finditer(text):
        if any(character.isalnum() for character in piece.group()):
            words.append(Word(int(byte_at[before]), int(byte_at[piece.start()]), int(byte_at[piece.end()])))
        before = piece.end()
    return words


def in_link(text: str, found: list[Word]) -> np.ndarray:
    """Whether each word is inside a Markdown link: in its address, or in the text in its square brackets.
    Models are scored on those words, but the game never plays them.

    - An address is copied, not written, and a tweet's nineteen-digit number would be the hardest word of
      any document that links to one.
    - A link's text is most often the handle of the person a post quotes (Zach's rule, 2026-12-07)."""
    inside = np.zeros(len(text), dtype=bool)
    for match in chain.from_iterable(
        pattern.finditer(text) for pattern in (INLINE_ADDRESS, AUTOLINK_ADDRESS, LINK_TEXT)
    ):
        inside[match.start(1) : match.end(1)] = True
    at_byte = np.repeat(inside, np.diff(byte_offsets(text)))
    return at_byte[np.array([word.first for word in found], dtype=np.intp)]


def left_out(text: str, found: list[Word]) -> np.ndarray:
    """Which words are never asked, nor drawn as a random word: those inside a link, and handles, the
    words right after an @."""
    data = text.encode("utf-8")
    handle = np.array([data[word.first - 1 : word.first] == b"@" for word in found], dtype=bool)
    return in_link(text, found) | handle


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
