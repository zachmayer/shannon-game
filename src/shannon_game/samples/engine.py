"""Sampled continuations with vLLM on one GPU: the model is loaded once, and continues each document from each
cut. modal/app.py runs it for the month's documents, and modal/paid.py for a customer's."""

import functools
from collections.abc import Callable, Iterator
from itertools import accumulate

from vllm import LLM, SamplingParams
from vllm.inputs import TokensPrompt
from vllm.outputs import RequestOutput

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


def load(model: OpenModel) -> LLM:
    """The model on this machine's GPU, ready to sample."""
    return LLM(
        model=model.hf,
        revision=model.revision,
        dtype="bfloat16",
        max_model_len=4096,  # room for CONTEXT and NEW_TOKENS
        max_num_batched_tokens=2048,
        language_model_only=True,  # text only: no vision or audio encoder, which would need bigger batches
        enable_prefix_caching=True,
        enforce_eager=True,
    )


def sampled_continuations(model: OpenModel, documents: list[Cuts]) -> Iterator[list[list[Sample]]]:
    """What the model writes after the text before each cut, SAMPLES_PER_CUT times over, for each document
    in turn: the model is loaded, then continues a document at a time."""
    llm = load(model)
    for document in documents:
        (samples,) = continuations(llm, model, [document])
        yield samples


def continuations(llm: LLM, model: OpenModel, documents: list[Cuts]) -> list[list[list[Sample]]]:
    """What the loaded model writes after the text before each cut of each document, SAMPLES_PER_CUT times
    over: every cut of every document in one batch.

    vLLM makes each of a cut's samples a request of its own, seeded one higher than the last, and draws a
    token with noise hashed from its request's seed, its position and the token: what else is in the batch
    doesn't change it. With prefix caching the cut's samples share one reading of the text before it."""
    tokenizer = month.tokenizer(model.hf, model.revision)
    start = tokenizer.token_to_id(model.start_token)
    # A special token is written out, so that a phrase that holds one, or ends the text, shows it.
    decode = functools.partial(tokenizer.decode, skip_special_tokens=False)
    before = [
        tokenizer.encode(text[:cut], add_special_tokens=False).ids[-CONTEXT:]
        for text, cuts in documents
        for cut in cuts
    ]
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
        for text, cuts in documents
        for cut in cuts
    ]
    prompts = [TokensPrompt(prompt_token_ids=[start, *ids]) for ids in before]
    outputs = llm.generate(prompts, draws, use_tqdm=False)
    samples = [cut_samples(decode, ids, output) for ids, output in zip(before, outputs, strict=True)]
    ends = list(accumulate(len(cuts) for _, cuts in documents))
    return [samples[end - len(cuts) : end] for (_, cuts), end in zip(documents, ends, strict=True)]


def cut_samples(decode: Callable[[list[int]], str], before: list[int], output: RequestOutput) -> list[Sample]:
    """The samples of one cut, from vLLM's output for it and the tokens before it."""
    samples = []
    for drawn in output.outputs:
        new = list(drawn.token_ids)
        logprobs = [step[token].logprob for token, step in zip(new, drawn.logprobs, strict=True)]
        samples.append(sample(decode, before[-DECODED:], new, logprobs))
    return samples
