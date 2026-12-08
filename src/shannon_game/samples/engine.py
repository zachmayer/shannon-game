"""Sampled continuations with vLLM on one GPU: a model is loaded once, the way everything-is-tokens'
scoring engine loads it, and continues each document from each cut. The same code runs on Modal
(modal/app.py)."""

import functools
import gc
from collections.abc import Iterator

from everything_is_tokens.score import ModelSpec
from everything_is_tokens.score import engine as scoring
from vllm import SamplingParams
from vllm.inputs import TokensPrompt

from shannon_game.samples import (
    CONTEXT,
    NEW_TOKENS,
    SAMPLES_PER_CUT,
    TEMPERATURE,
    Cuts,
    Sample,
    cut_seed,
    sample,
)

DECODED = 16  # tokens before a cut that a sample is decoded with


def sampled_continuations(spec: ModelSpec, documents: list[Cuts]) -> Iterator[list[list[Sample]]]:
    """What the model writes after the text before each cut, SAMPLES_PER_CUT times over, for each document
    in turn. The weights must already be downloaded.

    vLLM makes each of a cut's samples a request of its own, seeded one higher than the last, and draws a
    token with noise hashed from its request's seed, its position and the token: what else is in the batch
    doesn't change it. With prefix caching the cut's samples share one reading of the text before it."""
    if spec["start_token"] is None:
        msg = f"{spec['hf']} has no start_token; calibrate it in everything-is-tokens first"
        raise ValueError(msg)
    tokenizer, llm = scoring.load(spec, prefix_caching=True)
    start = scoring.token_id(tokenizer, spec["start_token"])
    # A special token is written out, so that a phrase that holds one, or ends the text, shows it.
    decode = functools.partial(
        tokenizer.decode, skip_special_tokens=False, clean_up_tokenization_spaces=False
    )
    try:
        for text, cuts in documents:
            before = [scoring.encode(tokenizer, text[:cut])[-CONTEXT:] for cut in cuts]
            prompts = [TokensPrompt(prompt_token_ids=[start, *ids]) for ids in before]
            draws = [
                SamplingParams(
                    n=SAMPLES_PER_CUT,
                    temperature=TEMPERATURE,
                    top_p=1.0,
                    top_k=0,  # vLLM's "no cut"
                    seed=cut_seed(text, cut),
                    max_tokens=NEW_TOKENS,
                    logprobs=1,
                )
                for cut in cuts
            ]
            outputs = llm.generate(prompts, draws, use_tqdm=False)
            samples = []
            for ids, output in zip(before, outputs, strict=True):
                written = []
                for drawn in output.outputs:
                    new = list(drawn.token_ids)
                    logprobs = [step[token].logprob for token, step in zip(new, drawn.logprobs, strict=True)]
                    written.append(sample(decode, ids[-DECODED:], new, logprobs))
                samples.append(written)
            yield samples
    finally:  # let the next model on this GPU have its memory
        del llm
        gc.collect()
