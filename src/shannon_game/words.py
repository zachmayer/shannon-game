"""Words: the units every open model is compared on, whatever its tokenizer. A document is split into words
once, by the rule of NLTK's WordPunctTokenizer, and each panel model's loss on its own tokens, which
everything-is-tokens saved, is shared out over the words' bytes. outputs/words/ keeps one file per
document, until the document, the models or the scoring change."""

import hashlib
import json
from dataclasses import dataclass
from itertools import chain
from pathlib import Path

import numpy as np
import regex
from everything_is_tokens.inputs import Document, Model
from everything_is_tokens.score import SCORING

from shannon_game import panel

WORDS = Path("outputs/words")
WORDS_VERSION = 2  # bump when a change here or in panel.py alters a word's loss, so every file is redone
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

    cut: int  # where the whitespace before the word begins: the word itself, if there is none
    first: int  # the word's first character
    end: int  # just past the word's last character


@dataclass(frozen=True)
class WordLosses:
    """A document's words and each panel model's loss on each, in nats."""

    words: list[Word]
    loss: np.ndarray  # [model, word]: -ln p(the whitespace before the word, then the word | the text before)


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


def token_losses(scores: Path, document: Document, model: Model) -> np.ndarray:
    """The model's loss on each of its tokens of the document, in nats, from everything-is-tokens' cache.
    The score must be of this exact text, by this exact model, under the submodule's scoring."""
    file = scores / document.doc_id / f"{model.name}.json"
    if not file.exists():
        msg = f"No score at {file}. Score the pair in everything-is-tokens, or pass the folder that has it."
        raise FileNotFoundError(msg)
    record = json.loads(file.read_text())
    current = (document.sha256, model.spec, SCORING)
    if (record["text_sha256"], record["model_config"], record["scoring"]) != current:
        msg = f"{file} scores another text, model revision or scorer than the submodule's: rescore it there"
        raise ValueError(msg)
    return -np.array(record["logprob"], dtype=np.float64)


def word_losses(scores: Path, document: Document, models: list[Model]) -> WordLosses:
    """Each model's loss on each of the document's words."""
    words = split(document.text)
    starts = np.array([word.cut for word in words])
    stops = np.array([word.end for word in words])
    loss = np.empty((len(models), len(words)), dtype=np.float32)
    for row, model in enumerate(models):
        losses = token_losses(scores, document, model)
        encoding = panel.tokenizer(model.hf, model.revision).encode(document.text, add_special_tokens=False)
        if len(encoding.ids) != len(losses):
            msg = (
                f"{model.name} splits {document.doc_id} into {len(encoding.ids)} tokens here, but was scored "
                f"on {len(losses)}: its tokenizer.json isn't the tokenizer it was scored with"
            )
            raise ValueError(msg)
        ends = token_ends(encoding.offsets, document.text)
        loss[row] = loss_between(ends, losses, starts, stops)
    return WordLosses(words, loss)


def path(doc_id: str) -> Path:
    return WORDS / f"{doc_id}.npz"


def key(document: Document, models: list[Model]) -> str:
    """Everything that decides a document's file in outputs/words/, hashed."""
    parts = [WORDS_VERSION, SCORING, document.sha256, [[model.name, model.spec] for model in models]]
    return hashlib.sha256(json.dumps(parts).encode()).hexdigest()


def cached(document: Document, models: list[Model]) -> WordLosses | None:
    """The document's saved word losses, or None if there are none for this text and these models."""
    file = path(document.doc_id)
    if not file.exists():
        return None
    with np.load(file) as saved:
        if str(saved["key"]) != key(document, models):
            return None
        spans = zip(saved["start"].tolist(), saved["first"].tolist(), saved["end"].tolist(), strict=True)
        return WordLosses([Word(*span) for span in spans], saved["loss"])


def save(document: Document, models: list[Model], losses: WordLosses) -> None:
    """One document's file, written whole or not at all."""
    WORDS.mkdir(parents=True, exist_ok=True)
    partial = WORDS / f"{document.doc_id}.partial.npz"
    np.savez_compressed(
        partial,
        key=key(document, models),
        start=np.array([word.cut for word in losses.words]),  # the files' name for a cut
        first=np.array([word.first for word in losses.words]),
        end=np.array([word.end for word in losses.words]),
        loss=losses.loss,
    )
    partial.replace(path(document.doc_id))
