# Shannon Game Benchmark

## TL;DR

A quick, cheap, simple metric to measure and rank the raw intelligence of a model: have it rank 10 completions of a passage (1 real, 8 sampled, 1 random). Scores range from -1 to 1: 1 is a perfect ranking, 0 is random guessing, and -1 is exactly backwards.

The Pareto frontier (no other model scores higher for less):

<!-- frontier:start -->
| Model                    |   Score |   Cost per 1,000 documents |
|:-------------------------|--------:|---------------------------:|
| gpt-6.2-astra            |   0.547 |                    $148.67 |
| gpt-6.3-astra            |   0.547 |                    $147.19 |
| claude-opus-5-6          |   0.536 |                    $118.87 |
| gemini-4-carbon          |   0.513 |                     $92.56 |
| gemini-4-neon            |   0.511 |                     $76.76 |
| gpt-6.1-sol              |   0.464 |                     $36.79 |
| gpt-6.1-terra            |   0.443 |                     $18.44 |
| hy4                      |   0.397 |                      $5.48 |
| deepseek-v4.1-flash-1017 |   0.349 |                      $1.40 |
| hy4-flash                |   0.314 |                      $1.13 |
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
|   Rank | Model                              |   Score |   No answer |   Thought |   Cost per 1,000 documents | Lab               | Released     |
|-------:|:-----------------------------------|--------:|------------:|----------:|---------------------------:|:------------------|:-------------|
|      1 | gpt-6.2-astra                      |   0.547 |          0% |        0% |                    $148.67 | OpenAI            | 2026-11-17   |
|      2 | gpt-6.3-astra                      |   0.547 |          0% |        0% |                    $147.19 | OpenAI            | 2026-12-11\* |
|      3 | claude-fable-5-2                   |   0.545 |          0% |        0% |                    $237.58 | Anthropic         | 2026-11-09   |
|      4 | claude-opus-5-6                    |   0.536 |          0% |        0% |                    $118.87 | Anthropic         | 2026-12-21\* |
|      5 | gemini-4-carbon                    |   0.513 |          0% |        0% |                     $92.56 | Google            | 2026-11-10   |
|      6 | gemini-4-neon                      |   0.511 |          0% |        0% |                     $76.76 | Google            | 2026-11-18   |
|      7 | claude-opus-5-5                    |   0.499 |          0% |        0% |                    $118.79 | Anthropic         | 2026-09-22   |
|      8 | claude-fable-5-1                   |   0.489 |          0% |        0% |                    $297.94 | Anthropic         | 2026-09-01   |
|      9 | gpt-6-astra                        |   0.481 |          0% |        0% |                    $185.84 | OpenAI            | 2026-09-03   |
|     10 | gpt-6.1-sol                        |   0.464 |          0% |        0% |                     $36.79 | OpenAI            | 2026-09-29   |
|     11 | gpt-6.2-sol                        |   0.459 |          0% |        0% |                     $39.37 | OpenAI            | 2026-11-17   |
|     12 | claude-fable-5                     |   0.458 |          0% |        0% |                    $296.71 | Anthropic         | 2026-06-09   |
|     13 | claude-sonnet-5-6                  |   0.456 |          0% |        9% |                     $60.00 | Anthropic         | 2026-12-21\* |
|     14 | gemini-4-hydrogen                  |   0.446 |          0% |        0% |                     $38.45 | Google            | 2026-11-12   |
|     15 | chat-latest                        |   0.446 |          0% |        0% |                    $105.78 | OpenAI            | 2026-11-24   |
|     16 | gpt-6.1-terra                      |   0.443 |          0% |        0% |                     $18.44 | OpenAI            | 2026-10-26   |
|     17 | claude-opus-5                      |   0.440 |          0% |        0% |                    $147.85 | Anthropic         | 2026-07-24   |
|     18 | gemini-3.8-flash                   |   0.438 |          0% |        2% |                     $29.44 | Google            | 2026-09-02   |
|     19 | claude-opus-4-1                    |   0.436 |          0% |        0% |                    $441.58 | Anthropic         | 2025-08-05   |
|     20 | claude-opus-4-6                    |   0.432 |          0% |        0% |                    $109.25 | Anthropic         | 2026-02-05   |
|     21 | gpt-6-sol                          |   0.429 |          0% |        0% |                     $37.03 | OpenAI            | 2026-09-22   |
|     22 | gemini-helium                      |   0.427 |          0% |        0% |                     $39.21 | Google            | 2026-12-18\* |
|     23 | claude-opus-4-5                    |   0.421 |          0% |        0% |                    $109.17 | Anthropic         | 2025-11-24   |
|     24 | kimi-k3.1-pro                      |   0.417 |         <1% |        0% |                     $41.40 | Moonshot AI       | 2026-10-23   |
|     25 | claude-sonnet-5-5                  |   0.405 |          0% |        0% |                     $59.30 | Anthropic         | 2026-09-28   |
|     26 | hy4                                |   0.397 |         <1% |        0% |                      $5.48 | Tencent           | 2026-11-04   |
|     27 | gpt-5.5                            |   0.396 |          0% |        0% |                     $99.62 | OpenAI            | 2026-04-24   |
|     28 | gpt-5.6-sol                        |   0.395 |          0% |        0% |                     $99.83 | OpenAI            | 2026-07-09   |
|     29 | claude-sonnet-4-6                  |   0.390 |          0% |        0% |                     $65.56 | Anthropic         | 2026-02-17   |
|     30 | claude-opus-4-8                    |   0.383 |          0% |        0% |                    $148.43 | Anthropic         | 2026-05-28   |
|     31 | muse-spark-1.3                     |   0.383 |          0% |      100% |                     $32.75 | Meta              | 2026-09-02   |
|     32 | muse-wonder                        |   0.378 |          0% |      100% |                     $93.27 | Meta              | 2026-10-12   |
|     33 | grok-4.7                           |   0.376 |          0% |      100% |                    $251.92 | xAI               | 2026-09-21   |
|     34 | gemini-3.1-pro-preview             |   0.373 |          0% |        0% |                     $43.62 | Google            | 2026-02-19   |
|     35 | gemini-3.1-pro-preview-customtools |   0.366 |          0% |        0% |                     $43.60 | Google            | 2026-02-19   |
|     36 | gemini-3-flash-preview             |   0.360 |          0% |        0% |                      $8.77 | Google            | 2025-12-17   |
|     37 | inkling-2-small                    |   0.358 |         <1% |      100% |                     $16.32 | Thinking Machines | 2026-11-09   |
|     38 | gemini-3.6-flash                   |   0.355 |          0% |        0% |                     $29.48 | Google            | 2026-07-21   |
|     39 | mistral-5-flash                    |   0.350 |         <1% |      100% |                     $10.00 | Mistral           | 2026-12-17†  |
|     40 | deepseek-v4.1-flash-1017           |   0.349 |         <1% |        0% |                      $1.40 | DeepSeek          | 2026-10-17   |
|     41 | claude-sonnet-5                    |   0.348 |          0% |        0% |                     $59.28 | Anthropic         | 2026-06-30   |
|     42 | gemini-robotics-er-2-preview       |   0.346 |          0% |        0% |                     $39.31 | Google            | 2026-07-30   |
|     43 | gpt-5.3-codex                      |   0.345 |          0% |        0% |                     $40.21 | OpenAI            | 2026-02-24   |
|     44 | qwen4-max                          |   0.344 |          0% |        0% |                     $24.93 | Alibaba           | 2026-11-16   |
|     45 | gpt-5.4                            |   0.339 |          0% |        0% |                     $49.81 | OpenAI            | 2026-03-05   |
|     46 | glm-5.3-flash                      |   0.334 |          2% |      100% |                      $3.27 | Z.ai              | 2026-08-26   |
|     47 | deepseek-v4-pro-0813               |   0.326 |         <1% |        0% |                     $16.26 | DeepSeek          | 2026-08-12   |
|     48 | ergo-1.0                           |   0.325 |         17% |      100% |                    $129.98 | Amazon            | 2026-12-01\* |
|     49 | gpt-5.2                            |   0.320 |          0% |        0% |                     $40.63 | OpenAI            | 2025-12-11   |
|     50 | gpt-5.1                            |   0.317 |          0% |        0% |                     $29.86 | OpenAI            | 2025-11-13   |
|     51 | hy4-flash                          |   0.314 |          0% |        0% |                      $1.13 | Tencent           | 2026-11-16   |
|     52 | gpt-5.6-terra                      |   0.312 |          0% |        0% |                     $39.85 | OpenAI            | 2026-07-09   |
|     53 | nemotron-3-ultra                   |   0.304 |          2% |        0% |                      $9.24 | NVIDIA            | 2026-06-04   |
|     54 | deepseek-v4.1-flash                |   0.300 |         <1% |        0% |                      $2.03 | DeepSeek          | 2026-09-10   |
|     55 | muse-glimmer-1.5                   |   0.299 |          0% |      100% |                      $8.84 | Meta              | 2026-12-18\* |
|     56 | claude-haiku-4-5                   |   0.296 |          0% |        0% |                     $22.62 | Anthropic         | 2025-10-15   |
|     57 | gpt-6-luna                         |   0.295 |          0% |        0% |                      $1.84 | OpenAI            | 2026-09-22   |
|     58 | gemini-3.1-flash-lite              |   0.293 |          0% |        0% |                      $5.36 | Google            | 2026-05-07   |
|     59 | gpt-4.1                            |   0.292 |          0% |        0% |                     $32.92 | OpenAI            | 2025-04-14   |
|     60 | gpt-5.4-mini                       |   0.288 |         <1% |        0% |                     $15.23 | OpenAI            | 2026-03-17   |
|     61 | claude-haiku-5-5                   |   0.286 |          0% |        0% |                      $2.97 | Anthropic         | 2026-10-07   |
|     62 | mimo-v2.6-pro                      |   0.285 |         <1% |        0% |                      $5.45 | Xiaomi            | 2026-09-21   |
|     63 | mistral-5-nano                     |   0.283 |         <1% |      100% |                      $6.33 | Mistral           | 2026-12-17†  |
|     64 | gpt-5.6-luna                       |   0.281 |         <1% |        0% |                      $4.06 | OpenAI            | 2026-07-09   |
|     65 | mimo-v2.6-flash                    |   0.277 |         <1% |        0% |                      $1.64 | Xiaomi            | 2026-09-21   |
|     66 | inkling-2-mini                     |   0.267 |         <1% |        0% |                      $1.41 | Thinking Machines | 2026-11-21   |
|     67 | gemini-3.5-flash-lite              |   0.251 |          0% |        0% |                      $7.95 | Google            | 2026-07-21   |
|     68 | gpt-4o                             |   0.239 |          0% |        0% |                     $41.43 | OpenAI            | 2024-08-06   |
|     69 | gpt-4.1-mini                       |   0.233 |         <1% |        0% |                      $6.79 | OpenAI            | 2025-04-14   |
|     70 | gpt-4o-mini                        |   0.222 |         <1% |        0% |                      $2.55 | OpenAI            | 2024-07-18   |
|     71 | gpt-4o-2024-11-20                  |   0.211 |          0% |        0% |                     $41.60 | OpenAI            | 2024-11-20   |
|     72 | nemotron-3.5-super-vl              |   0.196 |         <1% |        0% |                      $2.35 | NVIDIA            | 2026-10-15   |
|     73 | gpt-5.4-nano                       |   0.139 |          2% |        0% |                      $4.59 | OpenAI            | 2026-03-17   |

Some models thought some of the time, despite being asked not to. I scored those answers like the rest. The ranking is noisy: models within about 0.03 of each other could swap.

No answer is how often a model ran out of output or never gave a full ranking. Each of those scores 0, so a high share pulls its score down.

I dropped 41 questions for every model, because a safety filter refused to let at least one model answer them.

I left out claude-opus-4-7: a safety filter refused 28% of its questions, even after two retries.

I left out mistral-large-4: it can't stop thinking, and ran out of output on 31% of its questions.

Some models (marked with a \*) technically came out after some of these posts, but I included them because their labs say their training data ends before the first one.

The labs of the models marked with a † don't say when their training data ends. I included them because I think it ends before the first post, but they may have read some of the posts.

[![Score against cost per 1,000 documents, with the Pareto frontier and the labs marked](docs/charts/all.svg)](https://github.com/zachmayer/shannon-game/raw/main/docs/charts/all.svg)

Open the chart and hover over a point to see which model it is.
<!-- results:end -->

## Opus over time

Each Claude Opus's score by its release date, with 80% confidence intervals. If Opus models have stayed about the same size, this shows how much more Anthropic gets out of a model that size. Opus 4.1 is the oldest I could run.

The ranking leaves out Opus 4.7, because a safety filter refused so many of its questions. Here it's back: every Opus is scored on the 438 questions that none of them refused, so the scores differ a little from the ranking's.

![Claude Opus's score by release date](docs/charts/opus.svg)

## Run it yourself

I run OpenAI's, Google's and Anthropic's models through their own APIs, the rest (and Opus 4.1, which Anthropic has retired) through [OpenRouter](https://openrouter.ai), and Gemma on [Modal](https://modal.com). Cost is what the API charges for 1,000 documents (about 19 questions each), at list prices. December's questions are already in this repo. To [build another month's](METHOD_DETAILS.md#building-a-months-questions), you need a Modal account.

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
