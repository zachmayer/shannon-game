"""Samples: continuations of the text before a word, drawn at random from an open model's own
distribution, several at each cut. engine.py draws them on one GPU, and cache.py keeps them in
outputs/samples/. This module holds what decides a sample besides the text and the model. It imports
nothing that needs a GPU."""

import hashlib
from collections.abc import Callable, Iterator
from dataclasses import dataclass

from everything_is_tokens.score import MAX_MODEL_LEN, SCORING, ModelSpec

CONTEXT = 4000  # tokens of the text before a word that a model reads, after its start token
# A document's text and the byte offsets to cut it at: a model continues the text before each cut.
Cuts = tuple[str, list[int]]

SAMPLER_VERSION = 1  # bump when a change alters what models sample, so every cached sample is redone
TEMPERATURES = (0.01, 2.0)  # vLLM's range for sampling: it raises a lower one to 0.01 and takes none above 2
SEED_BYTES = 7  # of a cut's hash: its samples' seeds, counted up from it, fit the int64 vLLM keeps seeds in


@dataclass(frozen=True)
class Sampling:
    """How a model's continuations are sampled at a cut. Each token is drawn from the model's whole
    distribution at the temperature: no top-p or top-k cut."""

    samples: int  # continuations drawn at each cut
    new_tokens: int  # tokens in each, unless the model ends the text sooner
    temperature: float
    seed: int = 0  # fixes every draw

    def __post_init__(self) -> None:
        room = MAX_MODEL_LEN - 1 - CONTEXT  # what a start token and the text before leave
        coldest, hottest = TEMPERATURES
        if self.samples < 1 or not 1 <= self.new_tokens <= room or not coldest <= self.temperature <= hottest:
            msg = (
                f"Sampling takes 1 or more samples, 1 to {room} new tokens and a temperature of {coldest} "
                f"to {hottest}: {self}"
            )
            raise ValueError(msg)

    @property
    def settings(self) -> str:
        """Everything that decides what a model samples besides the text and the model's entry: part of
        every cache key. Samples are drawn on the scoring stack, so SCORING is part of it."""
        return (
            f"{SCORING}; sampler {SAMPLER_VERSION}, {CONTEXT} tokens before, {self.new_tokens} new, "
            f"{self.samples} samples, temperature {float(self.temperature)}, seed {self.seed}"
        )

    def cut_seed(self, text: str, cut: int) -> int:
        """The seed of the first continuation sampled at a cut of a text; vLLM seeds the nth after it n
        higher. It is a hash of the settings' seed and the text before the cut, so a cut's samples are the
        same whichever other cuts are asked, and two cuts share a seed only if the hash collides."""
        before = text.encode("utf-8")[:cut]
        digest = hashlib.sha256(f"{self.seed}\n".encode() + before).digest()
        return int.from_bytes(digest[:SEED_BYTES], "big")


# The settings the questions' samples are drawn with: `make samples` draws under them unless told
# otherwise, and `make questions` reads no others. They are part of every cache key, so changing one
# draws every sample again, on Modal.
# - 32 samples: enough for nine distinct first words at most picked words.
# - 24 new tokens: a first word needs far fewer. The design pilot drew 24 to try candidates of up to ten
#   words, and November's samples are the pilot's.
# - Temperature 1.0: the model's own distribution, neither sharpened nor flattened.
SAMPLING = Sampling(samples=32, new_tokens=24, temperature=1.0, seed=0)

# Samples each document's continuations at each of its cuts, yielding a document's samples, a list for each
# cut, in the documents' order: the engine on this machine's GPU, or the same engine on Modal.
Sampler = Callable[[ModelSpec, list[Cuts], Sampling], Iterator[list[list[str]]]]
