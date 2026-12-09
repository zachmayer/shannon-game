"""Samples: what an open model writes after the text before a cut, drawn at random from its own distribution,
many times at each cut. engine.py draws them on one GPU, and cache.py keeps them in outputs/samples/. This
module holds what decides a sample besides the text and the model. It imports nothing that needs a GPU."""

import hashlib
from collections.abc import Callable, Iterator
from dataclasses import dataclass

from shannon_game.month import OpenModel
from shannon_game.phrases import TOKENS

# the versions modal/app.py installs
VLLM, TRANSFORMERS = "0.35.0rc1.dev588+g5c0925c5b", "5.26.0"
SAMPLER_VERSION = 2  # bump when a change alters what models sample, so every cached sample is redone
CONTEXT = 4000  # tokens of the text before a cut that a model reads
NEW_TOKENS = TOKENS + 1  # in a sample: a phrase, and the token after it
SAMPLES_PER_CUT = 48
TEMPERATURE = 1.0  # the model's own distribution
SEED = 0
# Part of every sample's cache key, so a change to it draws every sample again, on Modal.
SAMPLING = (
    f"vllm {VLLM}, transformers {TRANSFORMERS}, bfloat16, sampler {SAMPLER_VERSION}, "
    f"{CONTEXT} tokens before, {NEW_TOKENS} new, {SAMPLES_PER_CUT} samples, temperature {TEMPERATURE}, "
    f"seed {SEED}"
)
SEED_BYTES = 7  # of a cut's hash: its samples' seeds, counted up from it, fit the int64 vLLM keeps seeds in


@dataclass(frozen=True)
class Sample:
    phrase: str  # the text of the first TOKENS tokens written
    after: str  # the text of the token after them, which shows whether a word ended there
    logprob: float  # ln p(the phrase's tokens | the text before)


# A document's text and the character offsets to cut it at: a model continues the text before each cut.
Cuts = tuple[str, list[int]]
# The engine, on this machine's GPU or on Modal: for each document in turn, the samples at each of its cuts.
Sampler = Callable[[OpenModel, list[Cuts]], Iterator[list[list[Sample]]]]


def cut_seed(text: str, cut: int) -> int:
    """The seed of the first sample drawn at a cut of a text; vLLM seeds the nth after it n higher. It is a
    hash of SEED and the text before the cut, so a cut's samples are the same whichever other cuts are asked,
    and two cuts share a seed only if the hash collides."""
    digest = hashlib.sha256(f"{SEED}\n{text[:cut]}".encode()).digest()
    return int.from_bytes(digest[:SEED_BYTES], "big")


def sample(
    decode: Callable[[list[int]], str], before: list[int], new: list[int], logprobs: list[float]
) -> Sample:
    """The sample a model wrote, from its tokens and the log-probability of each, after the tokens before."""
    phrase = continuation(decode, before, new[:TOKENS])
    after = continuation(decode, before, new)[len(phrase) :]
    return Sample(phrase, after, sum(logprobs[:TOKENS]))


def continuation(decode: Callable[[list[int]], str], before: list[int], new: list[int]) -> str:
    """The new tokens' text, exactly as it continues the text of the tokens before. They are decoded
    together, since a token's text can depend on the tokens before it: a first token loses its space in
    some tokenizers."""
    old, both = decode(before), decode([*before, *new])
    if not both.startswith(old):
        msg = f"The text before decodes differently once it's continued: {old[-60:]!r}"
        raise ValueError(msg)
    return both[len(old) :]
