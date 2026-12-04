"""Guesses: what each open model would have written in place of each hard word. engine.py has a model
continue the text before the word on one GPU, and cache.py keeps what it wrote in outputs/guesses/. This
module holds what decides a guess besides the text and the model. It imports nothing that needs a GPU."""

from collections.abc import Callable, Iterator

from everything_is_tokens.score import MAX_MODEL_LEN, SCORING, ModelSpec

CONTEXT = 4000  # tokens of the text before a word that a model reads, after its start token
NEW_TOKENS = 16  # tokens a model writes: enough to finish, and write past, all but the longest words
GUESSER_VERSION = 1  # bump when a change alters what models write, so every cached guess is redone
# Everything that decides what a model writes besides the text and the model's entry: part of every cache
# key. A guess runs on the scoring stack, so SCORING is part of it.
GUESSING = f"{SCORING}; guesser {GUESSER_VERSION}, {CONTEXT} tokens before, {NEW_TOKENS} new"

if 1 + CONTEXT + NEW_TOKENS > MAX_MODEL_LEN:
    msg = f"A start token, {CONTEXT} tokens and {NEW_TOKENS} new ones don't fit in {MAX_MODEL_LEN}"
    raise ValueError(msg)

# A document's text and the byte offsets to cut it at: a model continues the text before each cut.
Cuts = tuple[str, list[int]]
# Continues each document at each of its cuts, yielding a document's continuations in the documents' order:
# the engine on this machine's GPU, or the same engine on Modal.
Guesser = Callable[[ModelSpec, list[Cuts]], Iterator[list[str]]]
