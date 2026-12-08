# Shannon Game Bench

*Written by Claude Fable 5.2.*

How well closed LLMs guess the next word of text published after they were trained.

Scores range 0-1. Higher = more intelligent.

<!-- results:start -->
|   Rank | Model                  |   Score |   Cost per 1,000 documents | Lab       | Released   |
|-------:|:-----------------------|--------:|---------------------------:|:----------|:-----------|
|      1 | gpt-6-astra            |   0.879 |                    $259.85 | OpenAI    | 2026-09-03 |
|      2 | claude-opus-5-5        |   0.871 |                    $120.26 | Anthropic | 2026-09-22 |
|      3 | gpt-6.1-sol            |   0.867 |                     $47.39 | OpenAI    | 2026-09-29 |
|      4 | claude-fable-5-1       |   0.849 |                    $272.32 | Anthropic | 2026-09-01 |
|      5 | gemini-3.8-flash       |   0.848 |                     $60.84 | Google    | 2026-09-02 |
|      6 | claude-fable-5         |   0.848 |                    $361.63 | Anthropic | 2026-06-09 |
|      7 | gemini-3.1-pro-preview |   0.843 |                    $180.15 | Google    | 2026-02-19 |
|      8 | claude-opus-4-6        |   0.839 |                    $149.39 | Anthropic | 2026-02-05 |
|      9 | claude-opus-4-7        |   0.835 |                    $174.75 | Anthropic | 2026-04-16 |
|     10 | gpt-6.1-terra          |   0.813 |                     $21.59 | OpenAI    | 2026-10-26 |
|     11 | claude-opus-5          |   0.811 |                    $171.10 | Anthropic | 2026-07-24 |
|     12 | gpt-5.5                |   0.807 |                    $125.83 | OpenAI    | 2026-04-24 |
|     13 | claude-sonnet-5        |   0.797 |                     $67.66 | Anthropic | 2026-06-30 |
|     14 | claude-opus-4-8        |   0.797 |                    $170.79 | Anthropic | 2026-05-28 |
|     15 | gemini-3.6-flash       |   0.785 |                     $41.71 | Google    | 2026-07-21 |
|     16 | gemini-3-flash-preview |   0.779 |                     $26.34 | Google    | 2025-12-17 |
|     17 | gpt-5.6-sol            |   0.777 |                    $121.37 | OpenAI    | 2026-07-09 |
|     18 | claude-sonnet-5-5      |   0.769 |                     $59.81 | Anthropic | 2026-09-28 |
|     19 | gpt-6-sol              |   0.759 |                     $48.52 | OpenAI    | 2026-09-22 |
|     20 | o3                     |   0.733 |                    $131.11 | OpenAI    | 2025-04-16 |
|     21 | claude-sonnet-4-6      |   0.716 |                     $77.33 | Anthropic | 2026-02-17 |
|     22 | gemini-3.5-flash-lite  |   0.709 |                     $23.73 | Google    | 2026-07-21 |
|     23 | gpt-5.4                |   0.696 |                     $62.26 | OpenAI    | 2026-03-05 |
|     24 | gpt-5.6-terra          |   0.682 |                     $49.65 | OpenAI    | 2026-07-09 |
|     25 | gemini-3.1-flash-lite  |   0.670 |                     $11.83 | Google    | 2026-05-07 |
|     26 | gpt-5.2                |   0.622 |                     $43.60 | OpenAI    | 2025-12-11 |
|     27 | claude-haiku-4-5       |   0.603 |                     $31.84 | Anthropic | 2025-10-15 |
|     28 | claude-haiku-5-5       |   0.600 |                      $3.40 | Anthropic | 2026-10-07 |
|     29 | gpt-6-luna             |   0.599 |                      $2.46 | OpenAI    | 2026-09-22 |
|     30 | gpt-5                  |   0.597 |                     $31.21 | OpenAI    | 2025-08-07 |
|     31 | gpt-5.6-luna           |   0.569 |                      $4.99 | OpenAI    | 2026-07-09 |
|     32 | gpt-5.4-mini           |   0.527 |                     $19.53 | OpenAI    | 2026-03-17 |

A random ranking scores 0.500. Models within about 0.04 of each other could swap on another month's posts: the ranking is noisy.

[![Score against cost per 1,000 documents, with the Pareto frontier and the three labs marked](docs/charts/all.svg)](https://github.com/zachmayer/shannon-game/raw/main/docs/charts/all.svg)

Open the chart and hover over a point to see which model it is.
<!-- results:end -->

## Details

[Everything is Tokens](https://github.com/zachmayer/everything-is-tokens) scores open-weight models by cross-entropy: it reads the probability a model gives every token of a document published after the model was trained. Closed models don't show those probabilities.

In 1951 Claude Shannon measured the entropy of English with people, who can't state probabilities either: he hid the next letter of a text and counted their guesses. This benchmark plays that game with closed models, a word at a time, on the same documents: the 22 posts Zvi Mowshowitz published on [Don't Worry About the Vase](https://thezvi.substack.com/) in November 2026.

A model reads a post up to one word, then ranks up to ten candidates for that word. One is the word Zvi wrote. The higher the model ranks it, the higher its score.

## Words

Most words can't tell a better model from a worse one: every model expects `the`, and none expects a name it has never read. The game is played on the words that can.

Everything is Tokens gives every open model's loss on every word. Its open models are split by score into a better half and a worse half, and each post's ten words are the ones where the worse half loses most to the better half. Two kinds of word are never asked: a post's ten hardest words, which no model expects, and the words in links and handles, which are copied, not written.

## Candidates

The other candidates are written by the month's best open model on Everything is Tokens: Gemma 4 31B for November 2026. It continues the post from where the word starts, 32 times, and the first nine different words it writes are the wrong answers.

So every wrong answer is a word a good model expected there, and the real word is one it could have written: at 63% of the picked words, one of Gemma's 32 continuations did.

## Score

A model's score is the share of the wrong answers it ranks below the real word, averaged over the 205 questions: 1 is always first, 0.5 is a random ranking, and 0 is always last.

Each model reads all of the post before the word and answers with as little reasoning as it allows. A model takes part if it was released before the month began. Cost is what its lab's API charges, at list prices, to ask about 1,000 documents.

Every answer is kept as the real word's place among the candidates, a row per model and question in [ranks.csv](outputs/results/ranks.csv), so any other measure of a ranking can be made from it. [models.csv](outputs/results/models.csv) has four: this one, the share ranked first, the mean reciprocal rank and the mean log of the place.

## Checks

- **The score comes from reading the post.** Asked 44 of the questions without the post, the 32 models average 0.39: below a random ranking, because the real word is the least ordinary candidate. With the post they average 0.77 on the same 44, and every model scores higher.
- **It agrees with what the labs publish.** OpenAI and Anthropic have each published the pretraining loss of seven of these models, measured on the lab's internal code. This ranking's rank correlation with OpenAI's order is 0.75, or 0.94 without o3, which reasons before every answer. With Anthropic's it is 0.68.
- **It agrees with another black-box test.** Its rank correlation with [Anpaure's index](https://github.com/anpaure/pretraining-index/blob/main/WRITEUP.md), where the same 32 models rank real continuations of other documents against a model's samples, is 0.94.
- **It repeats.** Split the posts into two halves at random, and the models' order on one half correlates 0.94 with their order on the other.

[Method details](METHOD_DETAILS.md) has every rule, why each is what it is, and these checks in full.

## Next

- [ ] December's posts, in early January: Claude Fable 5.2, Gemini 4 and GPT-6.2 can take them. OpenAI retires GPT-5 and o3 on 2026-12-11, so November is their only month
- [ ] Twenty words a post, not ten: models within about 0.03 of each other could swap, not 0.04, for about half as much again in API cost. Zach's call
- [ ] A bridge to cross-entropy: open chat models take the same test, to place closed models on Everything is Tokens' scale

## Run it yourself

Requirements:

- [uv](https://docs.astral.sh/uv/)
- Everything is Tokens' scores, which aren't in git: run its `make all` in `everything-is-tokens/`, or pass a folder that has them
- A Hugging Face token in `HF_TOKEN` the first time, for Gemma 3's gated tokenizers
- A [Modal](https://modal.com) account for the samples, set up as [Everything is Tokens' Modal page](https://github.com/zachmayer/everything-is-tokens/blob/main/modal/README.md) says
- API keys for the closed models

```sh
make help       # every target
make install    # the everything-is-tokens submodule and the Python packages
make words      # each open model's loss on every word (make words SCORES=<folder> for scores kept elsewhere)
make picks      # each document's ten words that tell the open models apart
make samples    # the best open model's continuations at every picked word, on Modal, which costs money
make questions  # the candidates for each picked word
make answers MODELS='gpt-6-luna claude-haiku-5-5' CAP=5   # ask closed models, which costs money: $5 at most
make answers MODELS='gpt-6-luna claude-haiku-5-5' CAP=1 NO_DOCUMENT=1   # the control: the candidates alone
make report     # every answer's rank, each model's score, and this README's ranking and chart
make check      # lint, types and tests
```

The questions are in git, in `outputs/results/candidates.csv`: `make answers` and `make report` need only this repo and its submodule's documents.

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
- [NLTK's `WordPunctTokenizer`](https://www.nltk.org/api/nltk.tokenize.regexp.html#nltk.tokenize.regexp.WordPunctTokenizer): the words used here
- [Perplexity and Intelligence](https://openai.com/index/perplexity-and-intelligence/), Jakub Pachocki, OpenAI, 2026
- [Measuring Model Capabilities for Pacing the Frontier](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier), Jared Kaplan, Anthropic, 2026
