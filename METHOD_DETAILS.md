# Method details

*Written by Claude Fable 5.2.*

Steps 1 and 2 run. Steps 3 to 6 are the design, not yet built. [Open decisions](#open-decisions) lists what Zach hasn't settled.

## Inputs

Everything comes from [Everything is Tokens](https://github.com/zachmayer/everything-is-tokens), the submodule in `everything-is-tokens/`, at the commit pinned here:

- **Documents:** `inputs/documents/`, one month's documents, all first published that month. November 2026 has 616.
- **Open models:** `inputs/models.toml`, 64 models that fit one GPU.
- **Scores:** `outputs/scores/`, each model's loss on each of its own tokens of each document. Not in git: 11 GB.

## 1. Words

Models split text into different tokens, so they are compared on words, which every model shares.

- **A word** is a word by the Unicode standard's rules ([UAX #29](https://unicode.org/reports/tr29/#Word_Boundaries)) that holds a letter or a digit: `don't`, `3.14`, `snake_case` and `example.com` are one word each.
- **The whitespace before a word belongs to it.** Almost every tokenizer does the same (` the` is one token), so a word's edges are token edges.
- **Punctuation and symbols belong to no word.** Models are scored on them, but never asked about them. Words hold 89% of the panel's loss on November 2026's documents.
- **Size:** November 2026's 3.6 million words average 4.8 bytes, and 99% are 13 bytes or shorter.
- **Chinese and Japanese:** each Chinese character or hiragana is a word, and a run of katakana is one word. The standard has no dictionary, so these aren't a reader's words.
- **A model's loss on a word** is the loss of the word's tokens, in nats. A token that straddles two words is split between them by bytes. That is rare: on one document, 98.8% to 99.9% of words had token edges at both ends under four tokenizers, and their loss matched the tokens' sum exactly.
- **The panel** is the 62 open models whose tokenizer is a `tokenizer.json`, which loads without running code from the model's repo. Kimi Linear and Nanbeige ship other formats and wait for a run on Modal.

Code: `src/shannon_game/words.py` and `panel.py`. `make words` writes one file per document to `outputs/words/`.

## 2. Hard words

Ten words per document: the ones with the highest median loss across the panel. Which words are in the running is [open](#open-decisions).

Code: `src/shannon_game/hard.py`.

## 3. Guesses

Each open model says what it would have written in place of each hard word.

- **Prompt:** the text before the word, up to the model's last 4,000 tokens, after its start token. The whitespace before the word is left for the model to write.
- **Guess:** the model continues greedily, and its guess is the first word it writes. A model that writes punctuation first has no guess.
- **Cost:** a second GPU pass over every open model, on Modal, about the size of a scoring run ($55 for November 2026).

## 4. Questions

One question per hard word.

- **Candidates:** the real word, the open models' distinct guesses and one random word, shuffled once per question, so every closed model sees the same order.
- **Expected order:** the real word first, then the guesses, then the random word.
- **The order among the guesses** is [open](#open-decisions).

## 5. Answers

A closed model reads the text before the word and ranks the candidates, through its API with [Pydantic AI](https://ai.pydantic.dev/).

```xml
<task>
The text in <document> is the start of a document. It stops just before one word.
Rank every candidate in <candidates> by how likely it is to be that word, most likely first.
Answer with the candidates' numbers, in order.
</task>
<document>
...
</document>
<candidates>
<candidate number="1">recruitment</candidate>
<candidate number="2">embolism</candidate>
</candidates>
```

- **Answer:** the candidates' numbers in order, as structured output. An answer that isn't a full ranking is asked for again. A question a model never ranks scores 0.
- **Cache:** one saved answer per question and model, with its tokens and cost.
- **Models:** every text model the OpenAI, Anthropic and Gemini APIs list, if it was released before the documents' month began.

## 6. Score

- **Per model:** the mean reciprocal rank of the real word over all questions. 1 means always first, 1/2 always second.
- **Second measure:** the share of candidate pairs a model puts in the expected order.
- **Rank ranges:** documents resampled within domains, as in Everything is Tokens.
- **Cost:** dollars per 1,000 questions, from each API's reported tokens.

## Open decisions

1. **Which words are in the running.** The request says the ten highest medians, with no filter. The earlier plan kept only words some open model's own guess got right.
   - **No filter** picks words nobody can know: file names, cited names, numbers, a title's first word. The ten average 21 to 32 bits of median loss by domain, no open model gave 98% of them an even chance, and in 238 of the 616 documents one of them is the title's first word.
   - **A word some model bet on** (gave more than an even chance, which the saved scores can tell) picks words a better model would know. In the first biomedical paper: `RP` after `RE+,`, `mutation` after "no constitutional deleterious", `sterile` after "6 g of". 64% of all words have a bettor, and every document has ten. The ten average 7 to 14 bits, and half have one or two bettors of 62.
   - With a bet, the real word is itself an open model's guess, so nothing about it gives it away among the candidates.
   - The bet-on words follow model quality: the open models' loss on them ranks the models as their benchmark score does (Spearman 0.91, though the same models chose the words). The best open models bet on 20% to 28% of them, the weakest on under 1%.
   - Not known: whether the frontier models find them too easy. A third of them repeat a word from earlier in the document. A pilot answers it.
2. **The order among the guesses.** Three ways, the first two free once the guesses exist:
   - by how well the models that made a guess did on the real word, as the earlier plan had it
   - by how many models made it
   - by the panel's median loss on the guess itself, the most exact, which costs a third GPU pass
3. **How much text a closed model reads.** All of it before the word, as asked, or the last 16 KB, which is about what the open models read. For November 2026's 6,160 questions, at 4 bytes per token:
   - all of it: 30 million input tokens per model
   - all of it, with a document's questions asked in order so its text is cached: 5 million tokens at full price and 25 million at the cached price
   - the last 16 KB: 13 million
4. **Reasoning.** The lowest setting each API allows, or each model's default. The newest flagships can't turn reasoning off: `low` is their floor.
5. **Freshness.** A closed model released during the documents' month is left out, as an open model is. Each lab's newest flagship came out in November 2026 (Claude Fable 5.2 on the 9th, Gemini 4 Carbon on the 10th, GPT-6.2 Astra on the 17th), so under that rule they wait for December's documents.
6. **The random word.** From the document's own words, or from an English word list.
7. **A bridge to cross-entropy.** Open chat models could take the same test, apart from the ranking, to place closed models on Everything is Tokens' scale.
