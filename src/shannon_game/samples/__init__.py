"""Samples: continuations of the text before a cut, drawn at random from an open model's own distribution,
several at each cut. engine.py draws them on one GPU, and cache.py keeps them in outputs/samples/. This
module holds what decides a sample besides the text and the model. It imports nothing that needs a GPU."""

import hashlib
from collections.abc import Callable, Iterator

from everything_is_tokens.score import SCORING, ModelSpec

SAMPLER_VERSION = 1  # bump when a change alters what models sample, so every cached sample is redone
CONTEXT = 4000  # tokens of the text before a cut that a model reads, after its start token
# Tokens in a sample, unless the model ends the text sooner. A first word needs far fewer: the design pilot
# drew 24 to try candidates of up to ten words, and November's samples are the pilot's.
NEW_TOKENS = 24
SAMPLES_PER_CUT = 32  # enough for nine distinct first words at most picked words
TEMPERATURE = 1.0  # the model's own distribution, neither sharpened nor flattened
SEED = 0
# Everything that decides a sample besides the text and the model's entry, on the stack that made the scores:
# part of every cache key, so a change to any of it draws every sample again, on Modal.
SAMPLING = (
    f"{SCORING}; sampler {SAMPLER_VERSION}, {CONTEXT} tokens before, {NEW_TOKENS} new, "
    f"{SAMPLES_PER_CUT} samples, temperature {TEMPERATURE}, seed {SEED}"
)
SEED_BYTES = 7  # of a cut's hash: its samples' seeds, counted up from it, fit the int64 vLLM keeps seeds in

# A document's text and the byte offsets to cut it at: a model continues the text before each cut.
Cuts = tuple[str, list[int]]
# Samples each document's continuations at each of its cuts, yielding a document's samples, a list for each
# cut, in the documents' order: the engine on this machine's GPU, or the same engine on Modal.
Sampler = Callable[[ModelSpec, list[Cuts]], Iterator[list[list[str]]]]


def cut_seed(text: str, cut: int) -> int:
    """The seed of the first continuation sampled at a cut of a text; vLLM seeds the nth after it n higher.
    It is a hash of SEED and the text before the cut, so a cut's samples are the same whichever other cuts
    are asked, and two cuts share a seed only if the hash collides."""
    before = text.encode("utf-8")[:cut]
    digest = hashlib.sha256(f"{SEED}\n".encode() + before).digest()
    return int.from_bytes(digest[:SEED_BYTES], "big")


def continuation(decode: Callable[[list[int]], str], before: list[int], new: list[int]) -> str:
    """The new tokens' text, exactly as it continues the text of the tokens before. They are decoded
    together, since a token's text can depend on the tokens before it: a first token loses its space in
    some tokenizers."""
    old, both = decode(before), decode([*before, *new])
    if not both.startswith(old):
        msg = f"The text before decodes differently once it's continued: {old[-60:]!r}"
        raise ValueError(msg)
    return both[len(old) :]
