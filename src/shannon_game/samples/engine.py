"""Sampled continuations with vLLM on one GPU: the model is loaded once, and continues each document from each
cut. modal/app.py runs it."""

import functools
from collections.abc import Iterator

from vllm import LLM, SamplingParams
from vllm.inputs import TokensPrompt

from shannon_game import month
from shannon_game.month import OpenModel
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


def sampled_continuations(model: OpenModel, documents: list[Cuts]) -> Iterator[list[list[Sample]]]:
    """What the model writes after the text before each cut, SAMPLES_PER_CUT times over, for each document
    in turn.

    vLLM makes each of a cut's samples a request of its own, seeded one higher than the last, and draws a
    token with noise hashed from its request's seed, its position and the token: what else is in the batch
    doesn't change it. With prefix caching the cut's samples share one reading of the text before it."""
    llm = LLM(
        model=model.hf,
        revision=model.revision,
        dtype="bfloat16",
        max_model_len=4096,  # room for CONTEXT and NEW_TOKENS
        max_num_batched_tokens=2048,
        language_model_only=True,  # text only: no vision or audio encoder, which would need bigger batches
        enable_prefix_caching=True,
        enforce_eager=True,
        skip_tokenizer_init=True,  # Qwen's would run its repo's code, and we send and read tokens
        engram_config={"cpu_offload": False},  # Qwen's n-gram table fits on the GPU with the rest
    )
    tokenizer = month.tokenizer(model.hf, model.revision)
    start = tokenizer.token_to_id(model.start_token)
    # A special token is written out, so that a phrase that holds one, or ends the text, shows it.
    decode = functools.partial(tokenizer.decode, skip_special_tokens=False)
    for text, cuts in documents:
        before = [tokenizer.encode(text[:cut], add_special_tokens=False).ids[-CONTEXT:] for cut in cuts]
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
                detokenize=False,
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
