# Shannon Game Benchmark

I've always wanted a quick, cheap, simple metric to measure and rank the raw intelligence of a model. It would be nice if we could measure such a metric directly, without needing judges and evaluations. OpenAI proposes [Perplexity](https://openai.com/index/perplexity-and-intelligence/) (aka cross-entropy, aka log-loss) as such a measure, and I like their approach. Anthropic has some [valid criticism](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier), chiefly that perplexity does not measure the effect of post training (aka reinforcement learning), which is where models' learn their most valuable capabilities.

Here is one theory: perplexity is a good measure of a model's raw intelligence (aka "big model smell"), which also measure its ability to learn complex behaivors in RL. GPT 3.5 was smart enough to learn to be a chatbot. Sonnet 3.5 was smart enough to learn to be a coding agent, and so on. Smarter models have more that they can learn in RL, which still makes perplexity a good measure of a models' innate capability. I also like removing thinking from the equation as a free variable, as it makes test easier and cheaper to run.

Unfortunately, we can't measure perplexity ourselves with the closed models, because no labs expose token-by-token probabilities. But we can infer something very similar to perplexity by:

1. Taking a random passage from a text
2. Removing the last 6 tokens of that passage
3. Sample ~8 completions from a local LLM (in this case Gemma 4 with a temperature of 1)
4. Add a random completetion
5. Ask the model nicely not to think, then have it rank the 10 completions (1 real, 1 fake, 8 samples)

[Measuring Pretraining Perplexity Through a Black Box](https://github.com/anpaure/pretraining-index/blob/main/WRITEUP.md) shows that this approach correlates pretty well with the perplexity figures published by OpenAI and Anthropic, and we can run it ourselves.

I used Zvi's posts from November 2026 in [Don't Worry About the Vase](https://thezvi.substack.com/) as my texts. I chose 5 random passages per text. For each model from OpenAI/Gemini/Anthripic, I asked it to rank the real passage, sampled passages, and random passages, and then computed rank correllation (specifically Spearman's rho, with parabolic or 1/place weights) of the predicted vs actual rankings.

Claude Shannon had a similar problem in 1951. He wanted to measure the entropy of English, but people don't predict word probabilities. So Shannon measured how many guesses it took a person to guess the next hidden letter of a text— this benchmark bears a strong similarity to Shannon's game.

You can work through some examples of the approach [here](LINK TO HOTED HTML PAGE ON GITHUB PAGES]. It's simpler than it sounds. Scores range from -1 to 1. 0 is random guessing 1 is perfectly ranked, and -1 is the inverse of perfect ranks.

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

Some models thought some percent of the time, despite being asked not too. The ranking is noisy: models within about 0.04 of each other could swap.

Additionally, some models technically came out in December, but I included if their labs say their training cutoff ends prior to November 2026. I marked those models with a  \*.

[![Score against cost per 1,000 documents, with the Pareto frontier and the three labs marked](docs/charts/all.svg)](https://github.com/zachmayer/shannon-game/raw/main/docs/charts/all.svg)

Open the chart and hover over a point to see which model it is.
<!-- results:end -->

## Run it yourself

I run the closed models through their labs' APIs, and Gemma on [Modal](https://modal.com). Cost is what the lab charges for 1,000 documents (10 questions each), at list prices. November's questions are already in this repo. To [build another month's](METHOD_DETAILS.md#building-a-months-questions), you need a Modal account.

Set `ANTHROPIC_API_KEY`, `OPENAI_API_KEY` and `GOOGLE_API_KEY` in your environment (you only need keys for the labs you want to test). Give each key its own project with a spend limit, and make it expire if you can:

```sh
make help       # every target
make install    # the everything-is-tokens submodule and the Python packages
make answers MODELS='gpt-6-luna claude-haiku-5-5' CAP=5   # test 2 models, and stop after spending $5
make report     # the table and chart, for the models you tested
make check      # lint, types and tests
```

- [Method details](METHOD_DETAILS.md)
- [Outputs](outputs/README.md)
- [uv](https://docs.astral.sh/uv/)
- [API keys](#api-keys) for the models you want to test

- **Anthropic:** a [workspace](https://platform.claude.com/settings/workspaces) then a [key](https://platform.claude.com/keys/api-keys) scoped to it.
- **OpenAI:** a [project](LINK NEEDED) then a [key](https://platform.openai.com/api-keys) in it.
- **Gemini:** an AI Studio [project](LINK NEEDED) then a [key](https://aistudio.google.com/api-keys) in it/

## References

- [Prediction and Entropy of Printed English](https://sites.socsci.uci.edu/~rfutrell/teaching/itl-davis/readings/shannon1951prediction.pdf), Claude Shannon, 1951
- [Everything is Tokens Benchmark](https://github.com/zachmayer/everything-is-tokens)
- [Measuring Pretraining Perplexity Through a Black Box](https://github.com/anpaure/pretraining-index/blob/main/WRITEUP.md), anpaure, 2026: ranking a real continuation against a model's samples
- [Perplexity and Intelligence](https://openai.com/index/perplexity-and-intelligence/), Jakub Pachocki, OpenAI, 2026
- [Measuring Model Capabilities for Pacing the Frontier](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier), Jared Kaplan, Anthropic, 2026
