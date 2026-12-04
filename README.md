# Shannon Game Benchmark

*Written by Claude Fable 5.2.*

How well closed LLMs guess the next word of text published after they were trained.

**Nothing is measured yet.** The first two steps run; the rest is designed in [Method details](METHOD_DETAILS.md).

## Details

[Everything is Tokens](https://github.com/zachmayer/everything-is-tokens) scores open-weight models by cross-entropy: it reads the probability a model gives every token of a document published after the model was trained. Closed models don't show those probabilities.

In 1951 Claude Shannon measured the entropy of English with people, who can't state probabilities either: he hid the next letter of a text and counted their guesses. This benchmark plays that game with closed models, a word at a time, on the same documents:

1. **Words.** Split each document into words, and lay every open model's loss over them, so models with different tokenizers compare on the same units.
2. **Hard words.** Pick ten words per document: the ones the open models found hardest.
3. **Guesses.** Each open model writes the word it expected there.
4. **Questions.** The real word, the open models' guesses and one random word, shuffled.
5. **Answers.** A closed model reads the text before the word and ranks the candidates, most likely first.
6. **Score.** The mean reciprocal rank of the real word: 1 if a model always ranks it first, 1/2 if always second.

## Next

- [ ] Zach: settle the [open decisions](METHOD_DETAILS.md#open-decisions)
- [ ] Zach: API keys for OpenAI, Anthropic and Gemini
- [ ] Zach: three settings in [Settings → General](https://github.com/zachmayer/shannon-game/settings): commit comments on, auto-close linked issues on, a push limit of 5 branches and tags
- [ ] Guesses: a Modal pass over the open models
- [ ] Questions, answers through Pydantic AI, and the score
- [ ] The results table, the cost chart and the GitHub Pages site, as in Everything is Tokens

## Run it yourself

Requirements:

- [uv](https://docs.astral.sh/uv/)
- Everything is Tokens' scores, which aren't in git: run its `make all` in `everything-is-tokens/`, or pass a folder that has them
- A Hugging Face token in `HF_TOKEN` the first time, for Gemma 3's gated tokenizers

```sh
make help      # every target
make install   # the everything-is-tokens submodule and the Python packages
make words     # each open model's loss on every word (make words SCORES=<folder> for scores kept elsewhere)
make check     # lint, types and tests
```

- [Method details](METHOD_DETAILS.md)
- [Outputs](outputs/README.md)

## References

- [Prediction and Entropy of Printed English](https://sites.socsci.uci.edu/~rfutrell/teaching/itl-davis/readings/shannon1951prediction.pdf), Claude Shannon, 1951
- [Everything is Tokens Benchmark](https://github.com/zachmayer/everything-is-tokens)
- [Measuring Pretraining Perplexity Through a Black Box](https://github.com/anpaure/pretraining-index/blob/main/WRITEUP.md), anpaure, 2026: ranking a real continuation against decoys
- [Unicode Text Segmentation](https://unicode.org/reports/tr29/#Word_Boundaries) (UAX #29): the word boundaries used here
- [Perplexity and Intelligence](https://openai.com/index/perplexity-and-intelligence/), Jakub Pachocki, OpenAI, 2026
