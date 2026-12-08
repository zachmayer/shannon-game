# Shannon Game Bench

*Written by Claude Fable 5.2.*

How well closed LLMs pick out the real next word of text published after they were trained, at the words open models least expected, from candidates an open model wrote.

Scores range 0.1-1. Higher = more intelligent. A random ranking scores 0.3, and most models score below it: every wrong candidate is a word a good open model expected there, and the real word is one it didn't.

<!-- results:start -->
|   Rank | Model                  |   Score |   Cost per 1,000 documents | Lab       | Released     |
|-------:|:-----------------------|--------:|---------------------------:|:----------|:-------------|
|      1 | gpt-6-astra            |   0.443 |                    $467.22 | OpenAI    | 2026-09-03   |
|      2 | gpt-6.2-astra          |   0.416 |                    $284.75 | OpenAI    | 2026-11-17\* |
|      3 | gpt-6.1-sol            |   0.395 |                     $85.45 | OpenAI    | 2026-09-29   |
|      4 | gemini-3.8-flash       |   0.383 |                    $121.25 | Google    | 2026-09-02   |
|      5 | gemini-4-neon          |   0.377 |                    $621.37 | Google    | 2026-11-18\* |
|      6 | gemini-4-carbon        |   0.370 |                    $601.58 | Google    | 2026-11-10\* |
|      7 | claude-fable-5-2       |   0.344 |                    $275.71 | Anthropic | 2026-11-09\* |
|      8 | gpt-6.2-sol            |   0.327 |                     $70.33 | OpenAI    | 2026-11-17\* |
|      9 | claude-opus-4-7        |   0.321 |                    $250.95 | Anthropic | 2026-04-16   |
|     10 | gemini-3.6-flash       |   0.319 |                     $80.64 | Google    | 2026-07-21   |
|     11 | gemini-3-flash-preview |   0.318 |                     $46.77 | Google    | 2025-12-17   |
|     12 | claude-sonnet-5        |   0.314 |                     $95.93 | Anthropic | 2026-06-30   |
|     13 | claude-fable-5         |   0.302 |                    $572.50 | Anthropic | 2026-06-09   |
|     14 | gpt-6.1-terra          |   0.297 |                     $35.62 | OpenAI    | 2026-10-26   |
|     15 | gemini-4-hydrogen      |   0.295 |                    $311.08 | Google    | 2026-11-12\* |
|     16 | gemini-3.1-pro-preview |   0.288 |                    $361.36 | Google    | 2026-02-19   |
|     17 | gpt-5.6-sol            |   0.283 |                    $208.36 | OpenAI    | 2026-07-09   |
|     18 | claude-opus-4-8        |   0.279 |                    $248.17 | Anthropic | 2026-05-28   |
|     19 | claude-fable-5-1       |   0.275 |                    $351.39 | Anthropic | 2026-09-01   |
|     20 | claude-opus-5-5        |   0.270 |                    $161.64 | Anthropic | 2026-09-22   |
|     21 | gpt-5.5                |   0.269 |                    $205.34 | OpenAI    | 2026-04-24   |
|     22 | claude-opus-5          |   0.266 |                    $245.08 | Anthropic | 2026-07-24   |
|     23 | gemini-3.5-flash-lite  |   0.258 |                     $48.49 | Google    | 2026-07-21   |
|     24 | gpt-6-sol              |   0.256 |                     $81.96 | OpenAI    | 2026-09-22   |
|     25 | gpt-5.6-terra          |   0.253 |                     $84.27 | OpenAI    | 2026-07-09   |
|     26 | claude-opus-4-6        |   0.249 |                    $241.69 | Anthropic | 2026-02-05   |
|     27 | claude-sonnet-5-5      |   0.247 |                     $77.46 | Anthropic | 2026-09-28   |
|     28 | gpt-5.4                |   0.242 |                    $102.98 | OpenAI    | 2026-03-05   |
|     29 | claude-sonnet-4-6      |   0.234 |                    $109.25 | Anthropic | 2026-02-17   |
|     30 | gpt-6-luna             |   0.223 |                      $4.26 | OpenAI    | 2026-09-22   |
|     31 | gpt-5.2                |   0.222 |                     $72.25 | OpenAI    | 2025-12-11   |
|     32 | gpt-5.6-luna           |   0.219 |                      $8.85 | OpenAI    | 2026-07-09   |
|     33 | o3                     |   0.206 |                    $238.85 | OpenAI    | 2025-04-16   |
|     34 | gemini-3.1-flash-lite  |   0.204 |                     $19.32 | Google    | 2026-05-07   |
|     35 | gpt-5                  |   0.197 |                     $50.83 | OpenAI    | 2025-08-07   |
|     36 | claude-haiku-5-5       |   0.197 |                      $4.80 | Anthropic | 2026-10-07   |
|     37 | claude-haiku-4-5       |   0.174 |                     $50.15 | Anthropic | 2025-10-15   |
|     38 | gpt-5.4-mini           |   0.167 |                     $31.49 | OpenAI    | 2026-03-17   |

Ranking the candidates at random scores 0.302. Models within about 0.03 of each other could swap on another month's posts: the ranking is noisy.

\* Released after the month's first post was published. It takes part because its lab says its training data ends before the month began.

[![Score against cost per 1,000 documents, with the Pareto frontier and the three labs marked](docs/charts/all.svg)](https://github.com/zachmayer/shannon-game/raw/main/docs/charts/all.svg)

Open the chart and hover over a point to see which model it is.
<!-- results:end -->

## Details

[Everything is Tokens](https://github.com/zachmayer/everything-is-tokens) scores open-weight models by cross-entropy, the loss that labs minimize in pretraining: it reads the probability a model gives every token of a document published after the model was trained. Closed models don't show those probabilities.

In 1951 Claude Shannon measured the entropy of English with people, who can't state probabilities either: he hid the next letter of a text and counted their guesses. This benchmark plays that game with closed models, a word at a time, on the same documents: the 22 posts Zvi Mowshowitz published on [Don't Worry About the Vase](https://thezvi.substack.com/) in November 2026.

A model reads a post up to one word, then ranks up to ten candidates for that word. One is the word Zvi wrote. The higher the model ranks it, the higher its score.

## Words

The game is played on each post's twenty hardest words: the ones Everything is Tokens' open models lose the most bits on. They are names, coinages, numbers and plain words in unexpected places, such as `Megaspeed`, `chuminess`, `953049583` and `allocated`. The median open model gives the median one a chance in 17 million.

Two kinds of word are left out: the words in links and in handles, which are copied, not written.

## Candidates

The other candidates are written by the month's best open model on Everything is Tokens: Google's Gemma 4 31B for November 2026. It continues the post from where the word starts, 32 times, and the first nine different words it writes, other than Zvi's, are the wrong answers. A word where it writes fewer than three wrong answers isn't asked, which leaves 429 of the 440 words (22 posts × 20) as questions.

So every wrong answer is a word a good model expected there, and the right answer is one it didn't: Gemma wrote Zvi's word at 3 of the 440.

## Score

A model's score is its mean reciprocal rank: 1 for a question where it ranks the real word first, 1/2 for second, 1/3 for third, averaged over the 429 questions.

Ranking at random scores 0.302. Six models score above that by more than noise (twice the standard error), eighteen score below it by as much, and the other fourteen can't be told from it. A model that expects the words Gemma expected ranks the real word under them. On the 44 questions whose word the post had already used, 36 of the 38 models beat a random ranking. On the other 385, 10 do.

Each model reads all of the post before the word and answers with as little reasoning as it allows. Fourteen can't go below a low reasoning setting. The eight highest scores are all theirs, but they are also their labs' newest models, so this run can't tell reasoning from the model. How much a model writes before it answers follows its score only loosely: o3 writes the second most, 629 tokens an answer, and ranks 33rd.

A model takes part if its training data ends before the month began: it was released before November, or its lab states an earlier training cutoff, as for the six marked `*`. Cost is what its lab's API charges, at list prices, for the questions on 1,000 documents: about twenty a document.

Other measures of the same answers are in [models.csv](outputs/results/models.csv), and every answer's rank is in [ranks.csv](outputs/results/ranks.csv).

## Checks

- **Reading the post raises the score.** Asked 88 of the questions without the post, the 38 models average 0.153: half of what a random ranking scores, because the real word is the least ordinary candidate and they rank ordinary words first. With the post they average 0.262 on the same 88, and 37 of the 38 score higher.
- **The real word is the odd one out, and no model plays on it.** A player that never reads the post, and ranks the most unusual-looking candidate first, would score 0.664: above every model. Shown the candidates alone, the models do the opposite.
- **November's releases show no sign of having read the posts.** Six models were released during November. None does better on the posts published before its release, against the later ones, than the 32 earlier models do on the same split. A small leak could hide: the earlier side has 4 to 11 posts.
- **It agrees with another black-box test.** Its rank correlation with [Anpaure's index](https://github.com/anpaure/pretraining-index/blob/main/WRITEUP.md), where the same 38 models rank real continuations of other documents against a model's samples, is 0.83.
- **It agrees with OpenAI's published losses, and less with Anthropic's.** Each lab has published the pretraining loss of eight of these models, on its own private code. This ranking's rank correlation with OpenAI's order is 0.95. With Anthropic's it is 0.36, which luck alone reaches one time in five at eight models: the two agree on the best and the worst of the eight, and not on the six between.
- **It repeats.** Split the posts into two halves at random, and the models' order on one half correlates 0.95 with their order on the other.

[Method details](METHOD_DETAILS.md#results) has these checks in full.

## Next

- [ ] December's posts, in early January. OpenAI retires GPT-5 and o3 on 2026-12-11, so November is their only month
- [ ] Reasoning: the eight highest scores are from models that can't turn it off. Ask models that can, both ways
- [ ] Candidates from more than one model family: every wrong answer here is Gemma's, a Google model. Against Anpaure's index, Gemini models score a little higher here and Claude models a little lower
- [ ] A bridge to cross-entropy: open chat models take the same test, to place closed models on Everything is Tokens' scale

## Run it yourself

Requirements:

- [uv](https://docs.astral.sh/uv/)
- [API keys](#api-keys) for the closed models

```sh
make help       # every target
make install    # the everything-is-tokens submodule and the Python packages
make answers MODELS='gpt-6-luna claude-haiku-5-5' CAP=5   # ask closed models, which costs money: it stops asking at $5
make answers MODELS='gpt-6-luna claude-haiku-5-5' CAP=1 NO_DOCUMENT=1   # the control: the candidates alone
make report     # every answer's rank, each model's score, and this README's ranking and chart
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
- [NLTK's `WordPunctTokenizer`](https://www.nltk.org/api/nltk.tokenize.regexp.html#nltk.tokenize.regexp.WordPunctTokenizer): the words used here
- [Perplexity and Intelligence](https://openai.com/index/perplexity-and-intelligence/), Jakub Pachocki, OpenAI, 2026
- [Measuring Model Capabilities for Pacing the Frontier](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier), Jared Kaplan, Anthropic, 2026
