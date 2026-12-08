# Shannon Game Bench

Simple, effective benchmark for closed LLMs: GPT, Claude and Gemini.

I show a model part of a blog post published after it was trained, and have it rank 10 phrases that might come next. The score is the weighted rank correlation between its ranking and the right ranking (I use Spearman's rho, and weight by 1/rank).

Scores range from -1 to 1, and random guessing scores 0. Higher = more intelligent.

*Drafted by Claude, reviewed by me.*

<!-- results:start -->
|   Rank | Model                  |   Score |   Thought |   Cost per 1,000 documents | Lab       | Released     |
|-------:|:-----------------------|--------:|----------:|---------------------------:|:----------|:-------------|
|      1 | claude-fable-5-2       |   0.570 |        0% |                    $122.27 | Anthropic | 2026-11-09\* |
|      2 | gpt-6.2-astra          |   0.558 |        0% |                     $75.95 | OpenAI    | 2026-11-17\* |
|      3 | gemini-4-carbon        |   0.541 |        0% |                     $49.37 | Google    | 2026-11-10\* |
|      4 | gemini-4-neon          |   0.531 |        0% |                     $39.86 | Google    | 2026-11-18\* |
|      5 | claude-opus-5-5        |   0.531 |        0% |                     $61.13 | Anthropic | 2026-09-22   |
|      6 | claude-fable-5-1       |   0.526 |        0% |                    $154.24 | Anthropic | 2026-09-01   |
|      7 | gpt-6-astra            |   0.510 |        0% |                     $94.83 | OpenAI    | 2026-09-03   |
|      8 | gpt-6.1-sol            |   0.508 |        0% |                     $18.77 | OpenAI    | 2026-09-29   |
|      9 | claude-fable-5         |   0.493 |        0% |                    $152.55 | Anthropic | 2026-06-09   |
|     10 | gpt-6.2-sol            |   0.488 |        0% |                     $21.05 | OpenAI    | 2026-11-17\* |
|     11 | claude-opus-5          |   0.487 |        0% |                     $76.22 | Anthropic | 2026-07-24   |
|     12 | gpt-6-sol              |   0.473 |        0% |                     $18.77 | OpenAI    | 2026-09-22   |
|     13 | gemini-3.8-flash       |   0.467 |        7% |                      $8.08 | Google    | 2026-09-02   |
|     14 | gemini-4-hydrogen      |   0.462 |        0% |                     $19.98 | Google    | 2026-11-12\* |
|     15 | claude-opus-4-6        |   0.460 |        0% |                     $56.07 | Anthropic | 2026-02-05   |
|     16 | gpt-6.1-terra          |   0.452 |        0% |                      $9.38 | OpenAI    | 2026-10-26   |
|     17 | claude-opus-4-8        |   0.447 |        0% |                     $75.67 | Anthropic | 2026-05-28   |
|     18 | claude-opus-4-7        |   0.444 |        0% |                     $76.81 | Anthropic | 2026-04-16   |
|     19 | gpt-5.6-sol            |   0.438 |        0% |                     $51.31 | OpenAI    | 2026-07-09   |
|     20 | claude-sonnet-5-5      |   0.434 |        0% |                     $30.45 | Anthropic | 2026-09-28   |
|     21 | gpt-5.5                |   0.430 |        0% |                     $51.30 | OpenAI    | 2026-04-24   |
|     22 | claude-sonnet-4-6      |   0.425 |        0% |                     $33.54 | Anthropic | 2026-02-17   |
|     23 | gemini-3.1-pro-preview |   0.416 |       36% |                     $35.44 | Google    | 2026-02-19   |
|     24 | gemini-3-flash-preview |   0.383 |        0% |                      $4.43 | Google    | 2025-12-17   |
|     25 | claude-sonnet-5        |   0.378 |        0% |                     $30.49 | Anthropic | 2026-06-30   |
|     26 | gpt-5.4                |   0.376 |        0% |                     $25.51 | OpenAI    | 2026-03-05   |
|     27 | gpt-5.6-terra          |   0.375 |        0% |                     $20.81 | OpenAI    | 2026-07-09   |
|     28 | o3                     |   0.370 |       99% |                     $61.62 | OpenAI    | 2025-04-16   |
|     29 | claude-haiku-5-5       |   0.358 |        0% |                      $1.52 | Anthropic | 2026-10-07   |
|     30 | gpt-5                  |   0.351 |        0% |                     $16.29 | OpenAI    | 2025-08-07   |
|     31 | gpt-6-luna             |   0.334 |        0% |                      $0.94 | OpenAI    | 2026-09-22   |
|     32 | gemini-3.6-flash       |   0.333 |        0% |                      $7.52 | Google    | 2026-07-21   |
|     33 | gemini-3.1-flash-lite  |   0.330 |        0% |                      $2.75 | Google    | 2026-05-07   |
|     34 | gpt-5.4-mini           |   0.327 |        0% |                      $7.93 | OpenAI    | 2026-03-17   |
|     35 | claude-haiku-4-5       |   0.316 |        0% |                     $11.63 | Anthropic | 2025-10-15   |
|     36 | gpt-5.2                |   0.313 |        0% |                     $20.84 | OpenAI    | 2025-12-11   |
|     37 | gpt-5.6-luna           |   0.312 |        0% |                      $2.04 | OpenAI    | 2026-07-09   |
|     38 | gemini-3.5-flash-lite  |   0.280 |        0% |                      $4.14 | Google    | 2026-07-21   |

Thought is how often the model thought before answering, even though I told it not to.

Models within about 0.04 of each other could swap on another month's posts: the ranking is noisy.

\* Came out after some of these posts, but its lab says its training data ends before any of them.

[![Score against cost per 1,000 documents, with the Pareto frontier and the three labs marked](docs/charts/all.svg)](https://github.com/zachmayer/shannon-game/raw/main/docs/charts/all.svg)

Open the chart and hover over a point to see which model it is.
<!-- results:end -->

## Details

My [Everything is Tokens Benchmark](https://github.com/zachmayer/everything-is-tokens) measures how well open-weight LLMs predict the next token, which is an LLM's core skill. To do that, I need the probabilities the model gives to each token, but closed LLMs don't let you see those.

Claude Shannon had the same problem in 1951. He wanted to measure the entropy of English, but people can't tell you their probabilities either. So he made it a game: hide the next letter of a text, and count how many guesses it takes a person to get it.

That suggests a simple, effective benchmark for closed LLMs: play Shannon's game, but make it multiple choice. The model ranks 10 phrases that might come next.

I use the same texts as Everything is Tokens: the 22 posts Zvi Mowshowitz published on [Don't Worry About the Vase](https://thezvi.substack.com/) in November 2026, after these models were trained. Zvi quotes a lot of people, which adds an interesting bit of difficulty: sometimes the model has to continue Zvi, and sometimes it has to continue the quote.

## Game

I pick 10 random places in each post. At each place, the model reads the last 900 characters, and then ranks 10 phrases of about 5 words each. The right ranking is:
- **1st:** the real phrase.
- **2nd to 9th:** 8 decoys from Gemma 4 31B, sorted by how likely Gemma thinks they are. Gemma's the best open model on Everything is Tokens, and it isn't one of the models I'm testing.
- **10th:** a random phrase from somewhere else in the post.

## Score

The score is Spearman's rho, which is the correlation between the model's ranks and the right ranks. I used it all the time in undergraduate ecology, and it's always made more sense to me than Kendall's tau.

Getting the first phrase right matters the most, so I use hyperbolic weights, which is a fancy way of saying 1/rank: the real phrase gets a weight of 1, the top decoy gets a weight of 1/2, and so on, down to 1/10 for the random phrase. I still like ranking the full list, because it gives partial credit. For example, a model that puts the real phrase 2nd does a lot better than a model that puts it last:

| Model's ranking | Score |
|:---|---:|
| Right order | 1 |
| Real phrase 2nd, the rest in order | 0.97 |
| Real phrase 5th, the rest in order | 0.61 |
| Real phrase last, the rest in order | -0.12 |
| Random (on average) | 0 |
| Backwards | -1 |

A model's score is its average over all 220 questions (22 posts x 10 places).

## Thinking

Some models don't let you turn thinking off, and I don't want a model to look better just because it got to think. So I set each model to the least thinking it allows, and tell it not to think. A few think anyway (o3 almost always does), so the table shows how often. I'm suspicious of any model that thinks a lot.

## Compute

I run the closed models through their labs' APIs, and Gemma on [Modal](https://modal.com). Cost is what the lab charges for 1,000 documents (10 questions each), at list prices.

## Run it yourself

Requirements:

- [uv](https://docs.astral.sh/uv/)
- [API keys](#api-keys) for the models you want to test

```sh
make help       # every target
make install    # the everything-is-tokens submodule and the Python packages
make answers MODELS='gpt-6-luna claude-haiku-5-5' CAP=5   # test 2 models, and stop after spending $5
make report     # the table and chart, for the models you tested
make check      # lint, types and tests
```

November's questions are already in this repo. To [build another month's](METHOD_DETAILS.md#building-a-months-questions), you need a Modal account.

- [Method details](METHOD_DETAILS.md)
- [Outputs](outputs/README.md)

### API keys

Set `ANTHROPIC_API_KEY`, `OPENAI_API_KEY` and `GOOGLE_API_KEY` in your environment (you only need keys for the labs you want to test). Give each key its own project with a spend limit, and make it expire if you can:

- **Anthropic:** a [workspace](https://platform.claude.com/settings/workspaces) with a monthly [spend limit](https://platform.claude.com/spending/spend-limits), then a [key](https://platform.claude.com/keys/api-keys) scoped to it, with an expiry.
- **OpenAI:** a project with a monthly spend limit and "Enforce a hard limit" on, then a [key](https://platform.openai.com/api-keys) in it, with an expiration.
- **Gemini:** an AI Studio project with a monthly [spend cap](https://aistudio.google.com/spend), then a [key](https://aistudio.google.com/api-keys) in it. Gemini keys don't expire: delete it after the run.

## References

- [Prediction and Entropy of Printed English](https://sites.socsci.uci.edu/~rfutrell/teaching/itl-davis/readings/shannon1951prediction.pdf), Claude Shannon, 1951
- [Everything is Tokens Benchmark](https://github.com/zachmayer/everything-is-tokens)
- [Measuring Pretraining Perplexity Through a Black Box](https://github.com/anpaure/pretraining-index/blob/main/WRITEUP.md), anpaure, 2026: ranking a real continuation against a model's samples
- [Perplexity and Intelligence](https://openai.com/index/perplexity-and-intelligence/), Jakub Pachocki, OpenAI, 2026
- [Measuring Model Capabilities for Pacing the Frontier](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier), Jared Kaplan, Anthropic, 2026
