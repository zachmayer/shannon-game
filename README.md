# Shannon Game Benchmark

*This branch is an experiment: Qwen 4 35B A3B wrote the 8 sampled completions, in place of Gemma 4 31B.*

## TL;DR

A quick, cheap, simple metric to measure and rank the raw intelligence of a model: have it rank 10 completions of a passage (1 real, 8 sampled, 1 random). Scores range from -1 to 1: 1 is a perfect ranking, 0 is random guessing, and -1 is exactly backwards.

The Pareto frontier (no other model scores higher for less):

<!-- frontier:start -->
| Model                  |   Score |   Cost per 1,000 documents |
|:-----------------------|--------:|---------------------------:|
| claude-fable-5-2       |   0.583 |                    $122.03 |
| gpt-6.2-astra          |   0.583 |                     $75.76 |
| gemini-4-carbon        |   0.553 |                     $49.46 |
| gemini-4-neon          |   0.541 |                     $39.95 |
| gpt-6.1-sol            |   0.500 |                     $18.72 |
| gemini-3.8-flash       |   0.462 |                      $8.38 |
| gemini-3-flash-preview |   0.390 |                      $4.43 |
| gpt-6-luna             |   0.339 |                      $0.94 |
| gpt-5-nano             |   0.118 |                      $0.88 |
<!-- frontier:end -->

## Details

I've always wanted a quick, cheap, simple metric to measure and rank the raw intelligence of a model. It would be nice if we could measure it directly, without needing judges and evaluations. OpenAI proposes [perplexity](https://openai.com/index/perplexity-and-intelligence/) (aka cross-entropy, aka log-loss) as such a measure, and I like their approach. Anthropic has some [valid criticism](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier), chiefly that perplexity doesn't measure the effect of post-training (mostly reinforcement learning, aka RL), which is where models learn many of their most valuable capabilities.

Here's one theory: perplexity is a good measure of a model's raw intelligence (aka "big model smell"), and therefore of its ability to learn complex behaviors in RL. GPT-3.5 was smart enough to learn to be a chatbot, Sonnet 3.5 was smart enough to learn to be a coding agent, and so on. Smarter models can learn more in RL, which still makes perplexity a good measure of a model's innate capability. I also like removing thinking from the equation as a free variable, as it makes the test easier and cheaper to run.

Unfortunately, we can't measure the perplexity of closed models ourselves, because no lab exposes the probability of each token in a text. But we can infer something very similar:

1. Take a random passage from a text.
2. Remove the last 6 tokens of that passage.
3. Sample 8 completions from an open LLM (in this case, [Gemma 4 31B](https://huggingface.co/google/gemma-4-31B) with a temperature of 1).
4. Add a random completion from somewhere else in the text.
5. Ask the model nicely not to think, then have it rank the 10 completions (1 real, 8 sampled, 1 random).

[Measuring Pretraining Perplexity Through a Black Box](https://github.com/anpaure/pretraining-index/blob/main/WRITEUP.md) shows that a similar approach correlates pretty well with the perplexity figures published by OpenAI and Anthropic, and we can run it ourselves.

I used the 22 posts Zvi Mowshowitz published on [Don't Worry About the Vase](https://thezvi.substack.com/) in November 2026 as my texts, with 10 random passages per text. I asked each model from OpenAI, Google and Anthropic to rank the completions, and then computed the rank correlation of the predicted vs. actual rankings (specifically [Spearman's rho](https://en.wikipedia.org/wiki/Spearman%27s_rank_correlation_coefficient), with hyperbolic, or 1/rank, weights). The actual ranking is the real completion, then Gemma's 8 from most to least likely, then the random one.

Claude Shannon had a similar problem [in 1951](https://sites.socsci.uci.edu/~rfutrell/teaching/itl-davis/readings/shannon1951prediction.pdf). He wanted to measure the entropy of English, but people can't tell you their probabilities. So Shannon measured how many guesses it took a person to get the next letter of a text. This benchmark bears a strong similarity to Shannon's game.

You can [work through some examples](https://zachmayer.github.io/shannon-game/) of the approach: it's simpler than it sounds.

<!-- results:start -->
|   Rank | Model                  |   Score |   Thought |   Cost per 1,000 documents | Lab       | Released     |
|-------:|:-----------------------|--------:|----------:|---------------------------:|:----------|:-------------|
|      1 | claude-fable-5-2       |   0.583 |        0% |                    $122.03 | Anthropic | 2026-11-09\* |
|      2 | gpt-6.2-astra          |   0.583 |        0% |                     $75.76 | OpenAI    | 2026-11-17\* |
|      3 | gemini-4-carbon        |   0.553 |        0% |                     $49.46 | Google    | 2026-11-10\* |
|      4 | gemini-4-neon          |   0.541 |        0% |                     $39.95 | Google    | 2026-11-18\* |
|      5 | gpt-6.1-sol            |   0.500 |        0% |                     $18.72 | OpenAI    | 2026-09-29   |
|      6 | gemini-3.8-flash       |   0.462 |        7% |                      $8.38 | Google    | 2026-09-02   |
|      7 | claude-sonnet-5-5      |   0.443 |        0% |                     $30.39 | Anthropic | 2026-09-28   |
|      8 | gemini-3-flash-preview |   0.390 |        0% |                      $4.43 | Google    | 2025-12-17   |
|      9 | gpt-6-luna             |   0.339 |        0% |                      $0.94 | OpenAI    | 2026-09-22   |
|     10 | claude-haiku-5-5       |   0.314 |        0% |                      $1.52 | Anthropic | 2026-10-07   |
|     11 | gpt-5-nano             |   0.118 |        0% |                      $0.88 | OpenAI    | 2025-08-07   |

Some models thought some of the time, despite being asked not to. The ranking is noisy: models within about 0.04 of each other could swap.

Some models (marked with a \*) technically came out after some of these posts, but I included them because their labs say their training data ends before the first one.

[![Score against cost per 1,000 documents, with the Pareto frontier and the three labs marked](docs/charts/all.svg)](https://github.com/zachmayer/shannon-game/raw/qwen/docs/charts/all.svg)

Open the chart and hover over a point to see which model it is.
<!-- results:end -->

## Run it yourself

I run the closed models through their labs' APIs, and Gemma on [Modal](https://modal.com). Cost is what the lab charges for 1,000 documents (10 questions each), at list prices. November's questions are already in this repo. To [build another month's](METHOD_DETAILS.md#building-a-months-questions), you need a Modal account.

Install [uv](https://docs.astral.sh/uv/), and get an API key for each lab you want to test:

- **Anthropic:** a [workspace](https://platform.claude.com/settings/workspaces), then a [key](https://platform.claude.com/keys/api-keys) scoped to it.
- **OpenAI:** a [project](https://platform.openai.com/settings/organization/projects), then a [key](https://platform.openai.com/api-keys) in it.
- **Gemini:** an AI Studio [project](https://aistudio.google.com/projects), then a [key](https://aistudio.google.com/api-keys) in it.

Give each project a spend limit, and make its key expire if you can. Then set `ANTHROPIC_API_KEY`, `OPENAI_API_KEY` and `GOOGLE_API_KEY` in your environment, and run:

```sh
make help       # every target
make install    # the Python packages
make answers MODELS='gpt-6-luna claude-haiku-5-5' CAP=5   # test 2 models, and stop after spending $5
make report     # the table and chart, for the models you tested
make check      # lint, types and tests
```

There's more in the [method details](METHOD_DETAILS.md) and the [outputs](outputs/README.md).

## References

- [Prediction and Entropy of Printed English](https://sites.socsci.uci.edu/~rfutrell/teaching/itl-davis/readings/shannon1951prediction.pdf), Claude Shannon, 1951
- [Everything is Tokens Benchmark](https://github.com/zachmayer/everything-is-tokens)
- [Measuring Pretraining Perplexity Through a Black Box](https://github.com/anpaure/pretraining-index/blob/main/WRITEUP.md), anpaure, 2026: ranking a real continuation against a model's samples
- [Perplexity and Intelligence](https://openai.com/index/perplexity-and-intelligence/), Jakub Pachocki, OpenAI, 2026
- [Measuring Model Capabilities for Pacing the Frontier](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier), Jared Kaplan, Anthropic, 2026

## License

The code is [MIT](LICENSE). The [posts](inputs/documents) are by Zvi Mowshowitz, from [Don't Worry About the Vase](https://thezvi.substack.com/), and aren't covered by it. Each one links to the original.
