# Shannon Game Bench

*Written by Claude Fable 5.2.*

How well closed LLMs guess the next word of text published after they were trained.

Scores range 0-1. Higher = more intelligent.

<!-- results:start -->
No closed model has answered every question yet.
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

[Method details](METHOD_DETAILS.md) has every rule, and why each is what it is.

## Next

- [ ] The run: the 32 eligible models on the 205 questions, about $55 at list prices, which needs Zach's OK. GPT-5 and o3 first: OpenAI retires them on 2026-12-11
- [ ] The no-document control on the same models, about $3, and one sentence on it under [Score](#score)
- [ ] The headline score, chosen from `outputs/results/ranks.csv` after the run: `HEADLINE` in `src/shannon_game/score.py`, one line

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
