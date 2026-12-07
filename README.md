# Shannon Game Benchmark

*Written by Claude Fable 5.2.*

How well closed LLMs guess the next word of text published after they were trained.

**No closed model is measured yet.** Every step is built, and a pilot of 650 questions on 65 documents is ready to ask. [Method details](METHOD_DETAILS.md) has the design and what is still open.

## Details

[Everything is Tokens](https://github.com/zachmayer/everything-is-tokens) scores open-weight models by cross-entropy: it reads the probability a model gives every token of a document published after the model was trained. Closed models don't show those probabilities.

In 1951 Claude Shannon measured the entropy of English with people, who can't state probabilities either: he hid the next letter of a text and counted their guesses. This benchmark plays that game with closed models, a word at a time, on the same documents:

1. **Words.** Split each document into words, and lay every open model's loss over them, so models with different tokenizers compare on the same units.
2. **Hard words.** Pick ten words per document: the ten with the highest median loss across the open models.
3. **Guesses.** Each open model writes the word it expected there.
4. **Questions.** The real word, the open models' distinct guesses and one random word from the document, shuffled.
5. **Answers.** A closed model reads all the text before the word and ranks the candidates, most likely first, with as little reasoning as it allows.
6. **Score.** How often the model puts two candidates in the expected order: the real word first, then a better open model's guess before a worse one's, then the random word. 1 is always, 0.5 is chance.

## Next

- [ ] Zach: which documents, as 14 of the pilot's 65 read as partly LLM-written ([open](METHOD_DETAILS.md#open))
- [ ] Zach: API keys for Anthropic, OpenAI and Gemini ([below](#api-keys))
- [ ] The pilot: its 650 questions on eleven closed models, about $85 to $170
- [ ] Zach: the full run's budget and the older models ([open](METHOD_DETAILS.md#open))
- [ ] Zach: three settings in [Settings → General](https://github.com/zachmayer/shannon-game/settings): commit comments on, auto-close linked issues on, a push limit of 5 branches and tags
- [ ] Guesses for the other 551 documents: a Modal pass, about $100
- [ ] The results table in this README, the cost chart and the GitHub Pages site, as in Everything is Tokens

## Run it yourself

Requirements:

- [uv](https://docs.astral.sh/uv/)
- Everything is Tokens' scores, which aren't in git: run its `make all` in `everything-is-tokens/`, or pass a folder that has them
- A Hugging Face token in `HF_TOKEN` the first time, for Gemma 3's gated tokenizers
- A [Modal](https://modal.com) account for the guesses, set up as [Everything is Tokens' Modal page](https://github.com/zachmayer/everything-is-tokens/blob/main/modal/README.md) says
- API keys for the closed models

```sh
make help       # every target
make install    # the everything-is-tokens submodule and the Python packages
make words      # each open model's loss on every word (make words SCORES=<folder> for scores kept elsewhere)
make hard       # each document's ten hardest words
make guesses    # the open models' guesses, on Modal (ARGS='--per-domain 5' for a pilot)
make questions  # the candidates for each hard word
make answers MODELS='gpt-6-luna claude-haiku-5-5'   # ask closed models, which costs money
make report     # each closed model's score
make check      # lint, types and tests
```

Steps 4 to 6 need only this repo: [`outputs/results/candidates.csv`](outputs/results/candidates.csv) holds the questions.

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
- [Measuring Pretraining Perplexity Through a Black Box](https://github.com/anpaure/pretraining-index/blob/main/WRITEUP.md), anpaure, 2026: ranking a real continuation against decoys
- [Unicode Text Segmentation](https://unicode.org/reports/tr29/#Word_Boundaries) (UAX #29): the word boundaries used here
- [Perplexity and Intelligence](https://openai.com/index/perplexity-and-intelligence/), Jakub Pachocki, OpenAI, 2026
