# Shannon Game Benchmark

## TL;DR

A quick, cheap, simple metric to measure and rank the raw intelligence of a model: have it rank 10 completions of a passage (1 real, 8 sampled, 1 random). Scores range from -1 to 1: 1 is a perfect ranking, 0 is random guessing, and -1 is exactly backwards.

The Pareto frontier (no other model scores higher for less):

<!-- frontier:start -->
| Model                    |   Score |   Cost per 1,000 documents |
|:-------------------------|--------:|---------------------------:|
| claude-opus-5-6          |   0.572 |                     $61.02 |
| gemini-4-carbon          |   0.541 |                     $49.37 |
| gemini-4-neon            |   0.531 |                     $39.86 |
| gpt-6.1-sol              |   0.508 |                     $18.77 |
| gemini-3.8-flash         |   0.467 |                      $8.08 |
| gemini-3-flash-preview   |   0.383 |                      $4.43 |
| deepseek-v4.1-flash-1017 |   0.364 |                      $0.70 |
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

I used the 31 posts Zvi Mowshowitz published on [Don't Worry About the Vase](https://thezvi.substack.com/) in December 2026 as my texts, with 20 random passages per text. I asked each model from OpenAI, Google and Anthropic, and twenty-two popular models from other labs, to rank the completions, and then computed the rank correlation of the predicted vs. actual rankings (specifically [Spearman's rho](https://en.wikipedia.org/wiki/Spearman%27s_rank_correlation_coefficient), with hyperbolic, or 1/rank, weights). The actual ranking is the real completion, then Gemma's 8 from most to least likely, then the random one.

Claude Shannon had a similar problem [in 1951](https://sites.socsci.uci.edu/~rfutrell/teaching/itl-davis/readings/shannon1951prediction.pdf). He wanted to measure the entropy of English, but people can't tell you their probabilities. So Shannon measured how many guesses it took a person to get the next letter of a text. This benchmark bears a strong similarity to Shannon's game.

You can [work through some examples](https://zachmayer.github.io/shannon-game/) of the approach: it's simpler than it sounds.

<!-- results:start -->
|   Rank | Model                              |   Score |   Thought |   Cost per 1,000 documents | Lab         | Released     |
|-------:|:-----------------------------------|--------:|----------:|---------------------------:|:------------|:-------------|
|      1 | claude-opus-5-6                    |   0.572 |        0% |                     $61.02 | Anthropic   | 2026-12-21\* |
|      2 | claude-fable-5-2                   |   0.570 |        0% |                    $122.27 | Anthropic   | 2026-11-09\* |
|      3 | gpt-6.2-astra                      |   0.558 |        0% |                     $75.95 | OpenAI      | 2026-11-17\* |
|      4 | gpt-6.3-astra                      |   0.558 |        0% |                     $75.06 | OpenAI      | 2026-12-11\* |
|      5 | gemini-4-carbon                    |   0.541 |       <1% |                     $49.37 | Google      | 2026-11-10\* |
|      6 | gemini-4-neon                      |   0.531 |        0% |                     $39.86 | Google      | 2026-11-18\* |
|      7 | claude-opus-5-5                    |   0.531 |        0% |                     $61.13 | Anthropic   | 2026-09-22   |
|      8 | claude-fable-5-1                   |   0.526 |        0% |                    $154.24 | Anthropic   | 2026-09-01   |
|      9 | gpt-6-astra                        |   0.510 |        0% |                     $94.83 | OpenAI      | 2026-09-03   |
|     10 | gpt-6.1-sol                        |   0.508 |        0% |                     $18.77 | OpenAI      | 2026-09-29   |
|     11 | claude-fable-5                     |   0.493 |        0% |                    $152.55 | Anthropic   | 2026-06-09   |
|     12 | gpt-6.2-sol                        |   0.488 |        0% |                     $21.05 | OpenAI      | 2026-11-17\* |
|     13 | claude-opus-5                      |   0.487 |        0% |                     $76.22 | Anthropic   | 2026-07-24   |
|     14 | chat-latest                        |   0.487 |        0% |                     $54.32 | OpenAI      | 2026-11-24\* |
|     15 | claude-opus-4-5                    |   0.478 |        0% |                     $55.92 | Anthropic   | 2025-11-24   |
|     16 | claude-sonnet-5-6                  |   0.475 |       26% |                     $32.71 | Anthropic   | 2026-12-21\* |
|     17 | gpt-6-sol                          |   0.473 |        0% |                     $18.77 | OpenAI      | 2026-09-22   |
|     18 | gemini-3.8-flash                   |   0.467 |        7% |                      $8.08 | Google      | 2026-09-02   |
|     19 | gemini-4-hydrogen                  |   0.462 |       <1% |                     $19.98 | Google      | 2026-11-12\* |
|     20 | claude-opus-4-6                    |   0.460 |        0% |                     $56.07 | Anthropic   | 2026-02-05   |
|     21 | gpt-6.1-terra                      |   0.452 |        0% |                      $9.38 | OpenAI      | 2026-10-26   |
|     22 | claude-opus-4-8                    |   0.447 |        0% |                     $75.67 | Anthropic   | 2026-05-28   |
|     23 | claude-opus-4-7                    |   0.444 |        0% |                     $76.81 | Anthropic   | 2026-04-16   |
|     24 | gpt-5.6-sol                        |   0.438 |        0% |                     $51.31 | OpenAI      | 2026-07-09   |
|     25 | claude-sonnet-5-5                  |   0.434 |        0% |                     $30.45 | Anthropic   | 2026-09-28   |
|     26 | gpt-5.5                            |   0.430 |        0% |                     $51.30 | OpenAI      | 2026-04-24   |
|     27 | muse-spark-1.3                     |   0.430 |      100% |                     $20.19 | Meta        | 2026-09-02   |
|     28 | claude-sonnet-4-6                  |   0.425 |        0% |                     $33.54 | Anthropic   | 2026-02-17   |
|     29 | claude-opus-4-1                    |   0.424 |        0% |                    $235.18 | Anthropic   | 2025-08-05   |
|     30 | gemini-3.1-pro-preview-customtools |   0.417 |       26% |                     $31.20 | Google      | 2026-02-19   |
|     31 | gemini-3.1-pro-preview             |   0.416 |       36% |                     $35.44 | Google      | 2026-02-19   |
|     32 | kimi-k3.1-pro                      |   0.412 |        0% |                     $20.30 | Moonshot AI | 2026-10-23   |
|     33 | gpt-5.3-codex                      |   0.402 |        0% |                     $20.73 | OpenAI      | 2026-02-24   |
|     34 | gemini-3-flash-preview             |   0.383 |        0% |                      $4.43 | Google      | 2025-12-17   |
|     35 | claude-sonnet-5                    |   0.378 |        0% |                     $30.49 | Anthropic   | 2026-06-30   |
|     36 | gpt-5.4                            |   0.376 |        0% |                     $25.51 | OpenAI      | 2026-03-05   |
|     37 | gpt-5.6-terra                      |   0.375 |        0% |                     $20.81 | OpenAI      | 2026-07-09   |
|     38 | gemini-robotics-er-2-preview       |   0.371 |        0% |                     $10.01 | Google      | 2026-07-30   |
|     39 | o3                                 |   0.370 |       99% |                     $61.62 | OpenAI      | 2025-04-16   |
|     40 | deepseek-v4-pro-0813               |   0.366 |        0% |                      $8.06 | DeepSeek    | 2026-08-12   |
|     41 | deepseek-v4.1-flash-1017           |   0.364 |        0% |                      $0.70 | DeepSeek    | 2026-10-17   |
|     42 | claude-haiku-5-5                   |   0.358 |        0% |                      $1.52 | Anthropic   | 2026-10-07   |
|     43 | gpt-5                              |   0.351 |        0% |                     $16.29 | OpenAI      | 2025-08-07   |
|     44 | deepseek-v4.1-flash                |   0.345 |        0% |                      $1.02 | DeepSeek    | 2026-09-10   |
|     45 | glm-5.3-flash                      |   0.336 |      100% |                      $1.75 | Z.ai        | 2026-08-26   |
|     46 | gpt-6-luna                         |   0.334 |        0% |                      $0.94 | OpenAI      | 2026-09-22   |
|     47 | gemini-3.6-flash                   |   0.333 |        0% |                      $7.52 | Google      | 2026-07-21   |
|     48 | gemini-3.1-flash-lite              |   0.330 |        0% |                      $2.75 | Google      | 2026-05-07   |
|     49 | gpt-5.4-mini                       |   0.327 |        0% |                      $7.93 | OpenAI      | 2026-03-17   |
|     50 | gpt-5.1                            |   0.324 |        0% |                     $15.40 | OpenAI      | 2025-11-13   |
|     51 | gpt-4.1                            |   0.323 |        0% |                     $16.69 | OpenAI      | 2025-04-14   |
|     52 | claude-haiku-4-5                   |   0.316 |        0% |                     $11.63 | Anthropic   | 2025-10-15   |
|     53 | nemotron-3-ultra                   |   0.314 |        0% |                      $4.81 | NVIDIA      | 2026-06-04   |
|     54 | gpt-5.2                            |   0.313 |        0% |                     $20.84 | OpenAI      | 2025-12-11   |
|     55 | gpt-5.6-luna                       |   0.312 |        0% |                      $2.04 | OpenAI      | 2026-07-09   |
|     56 | mimo-v2.6-pro                      |   0.285 |        0% |                      $4.58 | Xiaomi      | 2026-09-21   |
|     57 | gpt-4.1-mini                       |   0.284 |        0% |                      $3.52 | OpenAI      | 2025-04-14   |
|     58 | gemini-3.5-flash-lite              |   0.280 |        0% |                      $4.14 | Google      | 2026-07-21   |
|     59 | gpt-4o                             |   0.275 |        0% |                     $21.46 | OpenAI      | 2024-08-06   |
|     60 | mimo-v2.6-flash                    |   0.261 |        0% |                      $0.92 | Xiaomi      | 2026-09-21   |
|     61 | gpt-5-mini                         |   0.252 |        0% |                      $3.57 | OpenAI      | 2025-08-07   |
|     62 | gpt-4o-mini                        |   0.252 |        0% |                      $1.32 | OpenAI      | 2024-07-18   |
|     63 | nemotron-3.5-super-vl              |   0.202 |        0% |                      $1.22 | NVIDIA      | 2026-10-15   |
|     64 | gpt-4o-2024-11-20                  |   0.200 |        0% |                     $21.09 | OpenAI      | 2024-11-20   |
|     65 | gpt-5-nano                         |   0.126 |        0% |                      $0.90 | OpenAI      | 2025-08-07   |
|     66 | gpt-5.4-nano                       |   0.114 |        0% |                      $2.57 | OpenAI      | 2026-03-17   |

Some models thought some of the time, despite being asked not to. The ranking is noisy: models within about 0.05 of each other could swap.

Some models (marked with a \*) technically came out after some of these posts, but I included them because their labs say their training data ends before the first one.

[![Score against cost per 1,000 documents, with the Pareto frontier and the labs marked](docs/charts/all.svg)](https://github.com/zachmayer/shannon-game/raw/main/docs/charts/all.svg)

Open the chart and hover over a point to see which model it is.
<!-- results:end -->

## Opus over time

Each Claude Opus's score by its release date, with 80% confidence intervals. If Opus models have stayed about the same size, this shows how much more Anthropic gets out of a model that size. Opus 4.1 is the oldest I could run.

![Claude Opus's score by release date](docs/charts/opus.svg)

## Run it yourself

I run OpenAI's, Google's and Anthropic's models through their own APIs, the rest (and Opus 4.1, which Anthropic has retired) through [OpenRouter](https://openrouter.ai), and Gemma on [Modal](https://modal.com). Cost is what the API charges for 1,000 documents (20 questions each), at list prices. December's questions are already in this repo. To [build another month's](METHOD_DETAILS.md#building-a-months-questions), you need a Modal account.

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
