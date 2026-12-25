# Shannon Game Benchmark

**This branch is an experiment.** Qwen 4 35B A3B writes the 8 sampled completions in place of Gemma 4 31B, at the same places in the same posts, to see how much the choice of open model moves the ranking. It covers 26 models: every one named on [`main`'s chart](https://github.com/zachmayer/shannon-game#readme), every Gemini, and Sonnet 5.5 and GPT-5 nano. The completions come from [PR #1](https://github.com/zachmayer/shannon-game/pull/1), whose code samples them.

## TL;DR

A quick, cheap, simple metric to measure and rank the raw intelligence of a model: have it rank 10 completions of a passage (1 real, 8 sampled, 1 random). Scores range from -1 to 1: 1 is a perfect ranking, 0 is random guessing, and -1 is exactly backwards.

The Pareto frontier (no other model scores higher for less):

<!-- frontier:start -->
| Model                    |   Score |   Cost per 1,000 documents |
|:-------------------------|--------:|---------------------------:|
| claude-fable-5-2         |   0.583 |                    $122.03 |
| gpt-6.2-astra            |   0.583 |                     $75.76 |
| gpt-6.3-astra            |   0.581 |                     $74.87 |
| gemini-4-carbon          |   0.553 |                     $49.46 |
| gemini-4-neon            |   0.541 |                     $39.95 |
| gpt-6.2-sol              |   0.510 |                     $20.35 |
| gpt-6.1-sol              |   0.500 |                     $18.72 |
| gemini-3.8-flash         |   0.462 |                      $8.38 |
| gemini-3-flash-preview   |   0.390 |                      $4.43 |
| deepseek-v4.1-flash-1017 |   0.357 |                      $0.70 |
<!-- frontier:end -->

## Details

I've always wanted a quick, cheap, simple metric to measure and rank the raw intelligence of a model. It would be nice if we could measure it directly, without needing judges and evaluations. OpenAI proposes [perplexity](https://openai.com/index/perplexity-and-intelligence/) (aka cross-entropy, aka log-loss) as such a measure, and I like their approach. Anthropic has some [valid criticism](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier), chiefly that perplexity doesn't measure the effect of post-training (mostly reinforcement learning, aka RL), which is where models learn many of their most valuable capabilities.

Here's one theory: perplexity is a good measure of a model's raw intelligence (aka "big model smell"), and therefore of its ability to learn complex behaviors in RL. GPT-3.5 was smart enough to learn to be a chatbot, Sonnet 3.5 was smart enough to learn to be a coding agent, and so on. Smarter models can learn more in RL, which still makes perplexity a good measure of a model's innate capability. I also like removing thinking from the equation as a free variable, as it makes the test easier and cheaper to run.

Unfortunately, we can't measure the perplexity of closed models ourselves, because no lab exposes the probability of each token in a text. But we can infer something very similar:

1. Take a random passage from a text.
2. Remove the last 6 tokens of that passage.
3. Sample 8 completions from an open LLM (on this branch, [Qwen 4 35B A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) with a temperature of 1).
4. Add a random completion from somewhere else in the text.
5. Ask the model nicely not to think, then have it rank the 10 completions (1 real, 8 sampled, 1 random).

[Measuring Pretraining Perplexity Through a Black Box](https://github.com/anpaure/pretraining-index/blob/main/WRITEUP.md) shows that a similar approach correlates pretty well with the perplexity figures published by OpenAI and Anthropic, and we can run it ourselves.

I used the 22 posts Zvi Mowshowitz published on [Don't Worry About the Vase](https://thezvi.substack.com/) in November 2026 as my texts, with 10 random passages per text. I asked each model from OpenAI, Google and Anthropic, and ten popular models from other labs, to rank the completions, and then computed the rank correlation of the predicted vs. actual rankings (specifically [Spearman's rho](https://en.wikipedia.org/wiki/Spearman%27s_rank_correlation_coefficient), with hyperbolic, or 1/rank, weights). The actual ranking is the real completion, then Qwen's 8 from most to least likely, then the random one.

Claude Shannon had a similar problem [in 1951](https://sites.socsci.uci.edu/~rfutrell/teaching/itl-davis/readings/shannon1951prediction.pdf). He wanted to measure the entropy of English, but people can't tell you their probabilities. So Shannon measured how many guesses it took a person to get the next letter of a text. This benchmark bears a strong similarity to Shannon's game.

You can [work through some examples](https://zachmayer.github.io/shannon-game/) of the approach: it's simpler than it sounds.

<!-- results:start -->
|   Rank | Model                              |   Score |   Thought |   Cost per 1,000 documents | Lab       | Released     |
|-------:|:-----------------------------------|--------:|----------:|---------------------------:|:----------|:-------------|
|      1 | claude-fable-5-2                   |   0.583 |        0% |                    $122.03 | Anthropic | 2026-11-09\* |
|      2 | gpt-6.2-astra                      |   0.583 |        0% |                     $75.76 | OpenAI    | 2026-11-17\* |
|      3 | gpt-6.3-astra                      |   0.581 |        0% |                     $74.87 | OpenAI    | 2026-12-11\* |
|      4 | gemini-4-carbon                    |   0.553 |        0% |                     $49.46 | Google    | 2026-11-10\* |
|      5 | claude-opus-5-6                    |   0.548 |        1% |                     $60.75 | Anthropic | 2026-12-21\* |
|      6 | gemini-4-neon                      |   0.541 |        0% |                     $39.95 | Google    | 2026-11-18\* |
|      7 | gpt-6.2-sol                        |   0.510 |        0% |                     $20.35 | OpenAI    | 2026-11-17\* |
|      8 | gpt-6.1-sol                        |   0.500 |        0% |                     $18.72 | OpenAI    | 2026-09-29   |
|      9 | gemini-3.8-flash                   |   0.462 |        7% |                      $8.38 | Google    | 2026-09-02   |
|     10 | gemini-4-hydrogen                  |   0.449 |        0% |                     $19.94 | Google    | 2026-11-12\* |
|     11 | claude-sonnet-5-5                  |   0.443 |        0% |                     $30.39 | Anthropic | 2026-09-28   |
|     12 | gpt-6.1-terra                      |   0.442 |        0% |                      $9.36 | OpenAI    | 2026-10-26   |
|     13 | gemini-3.1-pro-preview             |   0.433 |       41% |                     $36.95 | Google    | 2026-02-19   |
|     14 | gemini-3.1-pro-preview-customtools |   0.425 |       24% |                     $30.33 | Google    | 2026-02-19   |
|     15 | gemini-3-flash-preview             |   0.390 |        0% |                      $4.43 | Google    | 2025-12-17   |
|     16 | gemini-robotics-er-2-preview       |   0.374 |        0% |                     $10.00 | Google    | 2026-07-30   |
|     17 | deepseek-v4.1-flash-1017           |   0.357 |        0% |                      $0.70 | DeepSeek  | 2026-10-17   |
|     18 | deepseek-v4.1-flash                |   0.353 |        0% |                      $0.98 | DeepSeek  | 2026-09-10   |
|     19 | deepseek-v4-pro-0813               |   0.342 |        0% |                      $7.96 | DeepSeek  | 2026-08-12   |
|     20 | gpt-6-luna                         |   0.339 |        0% |                      $0.94 | OpenAI    | 2026-09-22   |
|     21 | glm-5.3-flash                      |   0.334 |      100% |                      $1.77 | Z.ai      | 2026-08-26   |
|     22 | gemini-3.1-flash-lite              |   0.321 |        0% |                      $2.76 | Google    | 2026-05-07   |
|     23 | claude-haiku-5-5                   |   0.314 |        0% |                      $1.52 | Anthropic | 2026-10-07   |
|     24 | gemini-3.6-flash                   |   0.298 |        0% |                      $7.51 | Google    | 2026-07-21   |
|     25 | gemini-3.5-flash-lite              |   0.241 |        0% |                      $4.11 | Google    | 2026-07-21   |
|     26 | gpt-5-nano                         |   0.118 |        0% |                      $0.88 | OpenAI    | 2025-08-07   |

Some models thought some of the time, despite being asked not to. The ranking is noisy: models within about 0.05 of each other could swap.

Some models (marked with a \*) technically came out after some of these posts, but I included them because their labs say their training data ends before the first one.

[![Score against cost per 1,000 documents, with the Pareto frontier and the labs marked](docs/charts/all.svg)](https://github.com/zachmayer/shannon-game/raw/qwen-decoys/docs/charts/all.svg)

Open the chart and hover over a point to see which model it is.
<!-- results:end -->

## Opus over time

Each Claude Opus's score by its release date, with 80% confidence intervals. If Opus models have stayed about the same size, this shows how much more Anthropic gets out of a model that size. Opus 4.1 is the oldest I could run.

![Claude Opus's score by release date](docs/charts/opus.svg)

## Run it yourself

I run OpenAI's, Google's and Anthropic's models through their own APIs, the rest (and Opus 4.1, which Anthropic has retired) through [OpenRouter](https://openrouter.ai), and Gemma on [Modal](https://modal.com). Cost is what the API charges for 1,000 documents (10 questions each), at list prices. November's questions are already in this repo. To [build another month's](METHOD_DETAILS.md#building-a-months-questions), you need a Modal account.

Install [uv](https://docs.astral.sh/uv/), and get an API key for each lab you want to test:

- **Anthropic:** a [workspace](https://platform.claude.com/settings/workspaces), then a [key](https://platform.claude.com/keys/api-keys) scoped to it.
- **OpenAI:** a [project](https://platform.openai.com/settings/organization/projects), then a [key](https://platform.openai.com/api-keys) in it.
- **Gemini:** an AI Studio [project](https://aistudio.google.com/projects), then a [key](https://aistudio.google.com/api-keys) in it.
- **Every other lab:** an [OpenRouter key](https://openrouter.ai/settings/keys).

Give each project a spend limit, and make its key expire if you can. Then set `ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, `GOOGLE_API_KEY` and `OPENROUTER_API_KEY` in your environment, and run:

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
