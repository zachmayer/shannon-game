# Shannon Game Bench

*Written by Claude Fable 5.2 and Claude Opus 5.5.*

How well closed LLMs rank what comes next in text published after they were trained.

Scores range -1 to 1. Higher = more intelligent. A random ranking scores 0.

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

Thought: the share of a model's answers that it thought before. Each is asked not to, and set to the least thinking its lab allows. The chart's hollow points are models that thought before most of theirs.

Models within about 0.04 of each other could swap on another month's posts: the ranking is noisy.

\* Released after the month's first post was published. It takes part because its lab says its training data ends before the month began.

[![Score against cost per 1,000 documents, with the Pareto frontier and the three labs marked](docs/charts/all.svg)](https://github.com/zachmayer/shannon-game/raw/main/docs/charts/all.svg)

Open the chart and hover over a point to see which model it is.
<!-- results:end -->

## Details

[Everything is Tokens](https://github.com/zachmayer/everything-is-tokens) scores open-weight models by cross-entropy, the loss that labs minimize in pretraining: it reads the probability a model gives every token of a document published after the model was trained. Closed models don't show those probabilities.

In 1951 Claude Shannon measured the entropy of English with people, who can't state probabilities either: he hid the next letter of a text and counted their guesses. This benchmark plays that game with closed models, a phrase at a time, on the same documents: the 22 posts Zvi Mowshowitz published on [Don't Worry About the Vase](https://thezvi.substack.com/) in November 2026.

A model reads a passage from a post, then ranks ten continuations of it. One is what Zvi wrote, eight are a good open model's guesses, and one is from elsewhere in the post. The closer the model's ranking is to that order, the higher its score.

## Questions

Each post is asked about at ten random places. At each, a model reads the 900 characters before it and ranks ten phrases of about five words. The official order is:

1. **The real phrase:** what Zvi wrote.
2. **Eight guesses,** likeliest first, by the month's best open model on Everything is Tokens: Google's Gemma 4 31B for November 2026.
3. **A random phrase** from elsewhere in the post.

## Score

A model's score on a question is the rank correlation between its ranking and the official order, weighted so that the top counts most: a phrase's weight is 1 over its official place. Its score is the average over the questions.

| Ranking | Score |
|:---|---:|
| The official order | 1 |
| The real phrase second, the rest in order | 0.97 |
| The real phrase last, the rest in order | -0.12 |
| Random, on average | 0 |
| The official order reversed | -1 |

- **Thinking:** each model thinks as little as its lab allows, and is asked not to think at all. Some think anyway, and the ranking shows how often: a model shouldn't win because its lab won't let thinking be turned off.
- **Models:** one takes part if its training data ends before the month began. It was released before November, or its lab states an earlier training cutoff, as for the six marked `*`.
- **Cost:** what a model's lab charges, at list prices, for the questions on 1,000 posts.

Every answer's full ranking and thinking tokens are in [ranks.csv](outputs/results/ranks.csv), and each model's results in [models.csv](outputs/results/models.csv).

## Checks

- **Reading the passage raises the score.** On a fifth of the questions, the 38 models average 0.41 with the passage and 0.24 without it. All but one score higher with it. The 0.24 is what the ten phrases give away by themselves.
- **November's releases show no sign of having read the posts.** Six models were released during November. Each does a little better on the posts published before its release than on the later ones, but so do the 32 older models, by about as much.
- **It agrees with other measures.** Its rank correlation is 0.93 with [Anpaure's index](https://github.com/anpaure/pretraining-index/blob/main/WRITEUP.md), where the same 38 models rank real continuations of other documents against a model's samples. With the pretraining losses Anthropic and OpenAI have each published for eight of the models, it is 0.93 and 0.90.
- **Gemma's guesses don't seem to favor Google.** Anpaure's index uses samples from Mistral instead, and Google's models score a little lower here than it predicts.
- **It repeats.** Split the posts into two halves at random, and the models' order on one half correlates 0.92 with their order on the other.

[Method details](METHOD_DETAILS.md#results) has these checks in full.

## Next

- [ ] December's posts, in early January. OpenAI retires GPT-5 and o3 on 2026-12-11, so November is their only month
- [ ] Guesses from more than one model family: every one here is Gemma's, a Google model
- [ ] A bridge to cross-entropy: open chat models take the same test, to place closed models on Everything is Tokens' scale

## Run it yourself

Requirements:

- [uv](https://docs.astral.sh/uv/)
- [API keys](#api-keys) for the closed models

```sh
make help       # every target
make install    # the everything-is-tokens submodule and the Python packages
make answers MODELS='gpt-6-luna claude-haiku-5-5' CAP=5   # ask closed models, which costs money: it stops asking at $5
make answers MODELS='gpt-6-luna claude-haiku-5-5' CAP=1 NO_PASSAGE=1   # the control: the phrases alone
make report     # every answer, each model's score, and this README's ranking and chart
make check      # lint, types and tests
```

November's questions are in git, in `outputs/results/candidates.csv`. [Building another month's](METHOD_DETAILS.md#building-a-months-questions) takes a GPU pass on Modal.

- [Method details](METHOD_DETAILS.md)
- [Outputs](outputs/README.md)

### API keys

`make answers` reads `ANTHROPIC_API_KEY`, `OPENAI_API_KEY` and `GOOGLE_API_KEY` from the environment, and needs only the key of each lab whose models it is asked for. Give each key its own project with a spend limit, and an expiry where the lab offers one:

- **Anthropic:** a [workspace](https://platform.claude.com/settings/workspaces) with a monthly [spend limit](https://platform.claude.com/spending/spend-limits), then a [key](https://platform.claude.com/keys/api-keys) scoped to it, with an expiry.
- **OpenAI:** a project with a monthly spend limit and "Enforce a hard limit" on, then a [key](https://platform.openai.com/api-keys) in it, with an expiration.
- **Gemini:** an AI Studio project with a monthly [spend cap](https://aistudio.google.com/spend), then a [key](https://aistudio.google.com/api-keys) in it. Gemini keys don't expire: delete it after the run.

## References

- [Prediction and Entropy of Printed English](https://sites.socsci.uci.edu/~rfutrell/teaching/itl-davis/readings/shannon1951prediction.pdf), Claude Shannon, 1951
- [Everything is Tokens Benchmark](https://github.com/zachmayer/everything-is-tokens)
- [Measuring Pretraining Perplexity Through a Black Box](https://github.com/anpaure/pretraining-index/blob/main/WRITEUP.md), anpaure, 2026: ranking a real continuation against a model's samples
- [Perplexity and Intelligence](https://openai.com/index/perplexity-and-intelligence/), Jakub Pachocki, OpenAI, 2026
- [Measuring Model Capabilities for Pacing the Frontier](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier), Jared Kaplan, Anthropic, 2026
