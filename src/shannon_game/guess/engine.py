"""Continuations with vLLM on one GPU, greedy or sampled: the model is loaded once, as
everything-is-tokens' scoring engine loads it, and continues each document from each cut. The same code
runs on Modal (modal/app.py)."""

import gc
from collections.abc import Iterator

from everything_is_tokens.score import ModelSpec
from everything_is_tokens.score import engine as scoring
from transformers import PreTrainedTokenizerBase
from vllm import SamplingParams
from vllm.inputs import TokensPrompt

from shannon_game.guess import CONTEXT, NEW_TOKENS, Cuts, Sampling


def continuations(spec: ModelSpec, documents: list[Cuts]) -> Iterator[list[str]]:
    """What the model writes after the text before each cut, for each document in turn: its most likely
    next token, NEW_TOKENS times over. The weights must already be downloaded."""
    if spec["start_token"] is None:
        msg = f"{spec['hf']} has no start_token; calibrate it in everything-is-tokens first"
        raise ValueError(msg)
    tokenizer, llm = scoring.load(spec)
    start = scoring.token_id(tokenizer, spec["start_token"])
    greedy = SamplingParams(temperature=0.0, max_tokens=NEW_TOKENS)
    try:
        for text, cuts in documents:
            data = text.encode("utf-8")
            before = [scoring.encode(tokenizer, data[:cut].decode("utf-8"))[-CONTEXT:] for cut in cuts]
            prompts = [TokensPrompt(prompt_token_ids=[start, *ids]) for ids in before]
            outputs = llm.generate(prompts, greedy, use_tqdm=False)
            yield [
                written(tokenizer, ids, list(output.outputs[0].token_ids))
                for ids, output in zip(before, outputs, strict=True)
            ]
    finally:  # let the next model on this GPU have its memory
        del llm
        gc.collect()


def sampled_continuations(
    spec: ModelSpec, documents: list[Cuts], sampling: Sampling
) -> Iterator[list[list[str]]]:
    """What the model writes after the text before each cut, sampling.samples times over, for each
    document in turn: every token drawn from its whole distribution at sampling.temperature. A cut's
    samples are one request, seeded with sampling.cut_seed. vLLM seeds the nth of them n higher and draws
    a token with noise hashed from its request's seed, its position and the token: a draw's noise is the
    same whatever else is in the batch. The model is loaded with prefix caching, so a cut's samples
    share one reading of the text before it: vLLM makes each sample a request of its own, and without
    the cache each would read all of that text again. The weights must already be downloaded."""
    if spec["start_token"] is None:
        msg = f"{spec['hf']} has no start_token; calibrate it in everything-is-tokens first"
        raise ValueError(msg)
    tokenizer, llm = scoring.load(spec, prefix_caching=True)
    start = scoring.token_id(tokenizer, spec["start_token"])
    try:
        for text, cuts in documents:
            data = text.encode("utf-8")
            before = [scoring.encode(tokenizer, data[:cut].decode("utf-8"))[-CONTEXT:] for cut in cuts]
            prompts = [TokensPrompt(prompt_token_ids=[start, *ids]) for ids in before]
            draws = [
                SamplingParams(
                    n=sampling.samples,
                    temperature=sampling.temperature,
                    top_p=1.0,
                    top_k=0,  # vLLM's "no cut"
                    seed=sampling.cut_seed(text, cut),
                    max_tokens=sampling.new_tokens,
                )
                for cut in cuts
            ]
            outputs = llm.generate(prompts, draws, use_tqdm=False)
            yield [
                [written(tokenizer, ids, list(sample.token_ids)) for sample in output.outputs]
                for ids, output in zip(before, outputs, strict=True)
            ]
    finally:  # let the next model on this GPU have its memory
        del llm
        gc.collect()


def written(tokenizer: PreTrainedTokenizerBase, before: list[int], new: list[int]) -> str:
    """The new tokens' text, exactly as it continues the text before it. They are decoded together, since
    a token's text can depend on the tokens before it: a first token loses its space in some tokenizers."""
    old = tokenizer.decode(before, skip_special_tokens=True, clean_up_tokenization_spaces=False)
    both = tokenizer.decode([*before, *new], skip_special_tokens=True, clean_up_tokenization_spaces=False)
    if not both.startswith(old):
        msg = (
            f"{tokenizer.name_or_path} decodes the text before differently once it's continued: {old[-60:]!r}"
        )
        raise ValueError(msg)
    return both[len(old) :]
