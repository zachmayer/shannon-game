# Method details

*Written by Claude Fable 5.2.*

Every step is built. Steps 1 and 2 have run on all of November 2026's documents, and steps 3 and 4 on a pilot of 65 (5 per domain, 650 questions). No closed model has been asked yet: [Open](#open) lists what waits on Zach.

## Contents

- [Inputs](#inputs)
- [1. Words](#1-words)
- [2. Hard words](#2-hard-words)
- [3. Guesses](#3-guesses)
- [4. Questions](#4-questions)
- [5. Answers](#5-answers)
- [6. Score](#6-score)
- [Open](#open)

## Inputs

From [Everything is Tokens](https://github.com/zachmayer/everything-is-tokens), the submodule in `everything-is-tokens/`, at the commit pinned here:

- **Documents:** `inputs/documents/`, one month's documents, all first published that month. November 2026 has 616.
- **Open models:** `inputs/models.toml`, 64 models that fit one GPU, and each one's score in `outputs/results/models.csv`.
- **Scores:** `outputs/scores/`, each model's loss on each of its own tokens of each document. Not in git: 11 GB.

From this repo:

- **Closed models:** [`inputs/models.toml`](inputs/models.toml), the general text models the OpenAI, Anthropic and Gemini APIs list as current, each with its release date and list prices.

## 1. Words

Models split text into different tokens, so they are compared on words, which every model shares.

- **A word** is a word by the Unicode standard's rules ([UAX #29](https://unicode.org/reports/tr29/#Word_Boundaries)) that holds a letter or a digit: `don't`, `3.14`, `snake_case` and `example.com` are one word each.
- **The whitespace before a word belongs to it.** Almost every tokenizer does the same (` the` is one token), so a word's edges are token edges.
- **Punctuation and symbols belong to no word.** Models are scored on them, but never asked about them. Words hold 89% of the panel's loss on November 2026's documents.
- **Size:** November 2026's 3.6 million words average 4.8 bytes, and 99% are 13 bytes or shorter.
- **Chinese and Japanese:** each Chinese character or hiragana is a word, and a run of katakana is one word. The standard has no dictionary, so these aren't a reader's words.
- **A model's loss on a word** is the loss of the word's tokens, in nats. A token that straddles two words is split between them by bytes. That is rare: on one document, 98.8% to 99.9% of words had token edges at both ends under four tokenizers, and their loss matched the tokens' sum exactly.
- **The panel** is the 62 open models whose tokenizer is a `tokenizer.json`, which loads without running code from the model's repo. Kimi Linear and Nanbeige ship other formats, so they guess in step 3 but have no say in step 2.

Code: `src/shannon_game/words.py` and `panel.py`. `make words` writes one file per document to `outputs/words/`.

## 2. Hard words

Ten words per document: the ten with the highest median loss across the panel. Nothing else decides it.

The test is meant to be hard: a closed model reads more than an open one and sees the answer among the candidates. On November 2026's documents the ten are names, numbers, identifiers and file names. In the first biomedical paper they are `Hudson` (a cited author), `scissure`, `scalloping`, `Sister`, `ORADS`, `CA125`, `Implants`, `78UI`, `Surgical` (the title's first word) and `woman`.

A document's tenth hardest word is nearly as hard for the open models as its hardest:

| A document's | Median loss, bits | Best open model's loss, bits | Some open model gave it over 50% |
|---|---:|---:|---:|
| hardest word | 31.9 | 21.6 | 1.3% of documents |
| 3rd | 25.4 | 16.8 | 2.1% |
| 10th | 19.9 | 13.6 | 1.6% |
| 100th | 12.0 | 7.4 | 5.7% |

Two things the rule brings with it:

- **Words with little before them.** A model with nothing to go on finds any word hard. Of the 6,160 words, 8% are in a title line, 11% have under 200 bytes of text before them, and in 238 of the 616 documents one is the document's first word.
- **A real word that looks unlike the guesses.** The open models guess ordinary words, and the real word is often a name or a number. A closed model could rank it first for standing out, without reading the text. The words with little before them measure this: with no text to read, anything better than chance is the giveaway.

Code: `src/shannon_game/hard.py`. `make hard` writes [`outputs/results/hard_words.csv`](outputs/results/hard_words.csv).

## 3. Guesses

Each open model says what it would have written in place of each hard word.

- **Prompt:** the text before the word, up to the model's last 4,000 tokens, after its start token. The whitespace before the word is left for the model to write.
- **Continuation:** the model writes 16 tokens, each its most likely next token, on the scoring stack Everything is Tokens ran it on.
- **Guess:** the first word of what it wrote, if it wrote past the word and began as the real word begins: with whitespace or without. A model that wrote punctuation first, or carried on the word before, has no guess.
- **On the pilot:** a model has a guess 87% of the time. Where it has none, it wrote punctuation first in 69% of cases.
- **Check against the scores:** where a model gave the real word more than an even chance when it was scored, its guess should be that word. It was, 19 times of 19.
- **Cost:** a GPU pass over every open model on Modal. The pilot's 65 documents cost $22; the other 551 would cost about $100.
- **Known gaps:**
  - A model that writes the word and then stops has no guess, since nothing shows the word ended.
  - Some tokenizers join a full stop to the line break after it, so a prompt that ends at the full stop ends inside a token. Words there (2% of the pilot's) lose a guess more often: 22% against 14%.

Code: `src/shannon_game/guess/` and `modal/app.py`. `make guesses` writes one file per document and model to `outputs/guesses/`, holding the 16 tokens' text.

## 4. Questions

One question per hard word.

- **Candidates:**
  - the real word
  - the open models' distinct guesses
  - one random word: a word picked at random from the document's words, repeats included, that isn't already a candidate
- **Spelling:** every candidate is normalized, so words that differ only in typography are one candidate, and a model that retypes one still names it:
  - Invisible formatting characters, such as soft hyphens, are dropped.
  - Unicode's compatibility forms are folded (NFKC): a narrow no-break space is a space, a full-width digit a digit, a superscript `¹` a `1`.
  - Typographic apostrophes are straight ones.
  - Whitespace is single spaces, with none at either end.
  - Case is kept: `Ovarian` and `ovarian` are different text. In 33 of the pilot's questions two candidates differ only by case.
- **Order shown:** shuffled once per question, so every closed model sees the same order.
- **On the pilot:** a question has 8 candidates at the median (a quarter have 5 or fewer, a quarter 15 or more, the most is 60), because the open models agree: the most popular guess is half the models'. Some open model guessed the real word in 3% of questions, and 2% of questions have no guess at all. Normalizing changed a candidate in 40 questions and merged 11 of 7,786 candidates.
- **Expected order:**
  1. the real word
  2. the guesses, a better open model's before a worse one's. A guess takes the Everything is Tokens score of the best open model that made it.
  3. the random word

Code: `src/shannon_game/questions.py`. `make questions` writes [`outputs/results/candidates.csv`](outputs/results/candidates.csv): with it and the documents, the closed models' test needs no GPU.

## 5. Answers

A closed model reads the text before the word and ranks the candidates, through its lab's API with [Pydantic AI](https://ai.pydantic.dev/).

Instructions:

```text
You will be given the start of a document, inside <document> tags. It stops just before one word.
Then you will be given candidates for that word, inside <candidates> tags.
Rank every candidate by how likely it is to be the document's next word, most likely first.
Answer with the candidates in that order: each one once, written exactly as given.
```

Message:

```xml
<document>
(all the text before the word)
</document>
<candidates>
<candidate>recruitment</candidate>
<candidate>embolism</candidate>
</candidates>
```

Answer:

```json
{"ranking": ["embolism", "recruitment"]}
```

- **Models:** a closed model takes part if it was released before the documents' month began, as an open model must be. Claude Fable 5.2, Gemini 4 and GPT-6.2 came out in November 2026, so they wait for December's documents.
- **Reasoning:** off, or the least a model allows where it can't be turned off (Pydantic AI's `thinking=False`).
- **Answer:** the candidates themselves in order, as a JSON list of strings, in at most 4,096 tokens. Every lab holds the answer to the same schema (Pydantic AI's `NativeOutput`), so every model answers in one form and none through a tool.
- **Check:** each word of the answer is normalized as the candidates are, and the answer must then be every candidate once. One that drops, repeats or changes a candidate is sent back, naming each, twice at most. What is saved is the candidates in the model's order.
- **Why the schema doesn't list the candidates:** a schema is part of the prompt, ahead of the document, so one that changed with each question would end the prompt cache's reuse. [Anthropic](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) says so outright, and [OpenAI's page](https://developers.openai.com/api/docs/guides/prompt-caching) implies it. [Gemini's](https://ai.google.dev/gemini-api/docs/caching) gives the order only for its newer Interactions API, where the schema also comes before the latest message.
- **No ranking:** a model has no ranking for a question when it still gives none, refuses, runs out of output, can't fit the text, or its lab rejects the request. That is saved with the reason and scores as chance; `make answers ... ARGS=--again` asks those questions again.
- **Other failures** (a key, a spend or rate limit, the lab's servers, the network) save nothing and stop that model's run: the next run asks the rest.
- **Prompt cache:** a document's questions are asked in the text's order, so each prompt extends the one before and reads it from the lab's cache. Anthropic caches only up to the end of a block of text, so for Claude the text is sent in blocks that end where earlier questions stopped. Unverified: that Claude reads those blocks as one unbroken text. Check it with the token counter before the first paid run.
- **Cost:** from the tokens each API reports, at the list prices in `inputs/models.toml`.

Code: `src/shannon_game/answers.py` and `closed.py`. `make answers MODELS='...'` writes one file per document and model to `outputs/answers/`.

## 6. Score

A closed model gives an order, not probabilities, so the score compares two orders. The standard measure is the share of candidate pairs a ranking puts in the expected order. Between two kinds of candidate that is the AUC; over a whole ranking it is Kendall's tau, rescaled. 1 is every pair in order, 0.5 is what a random ranking gets, and 0 is every pair reversed, whatever the number of candidates.

The expected order isn't equally sure everywhere: the real word's place is a fact, and a guess's place is an estimate. Pooling every pair would let the estimate drown the fact, since a question with 30 guesses has 435 pairs of guesses and 31 pairs with the real word. So each question gets three AUCs:

- **Real word:** of the other candidates, the share ranked below the real word.
- **Random word:** of the guesses, the share ranked above the random word.
- **Guess order:** of the pairs of guesses, the share with the better open model's guess ranked higher.

A model's three part scores are the means over its questions, and its **score** is the mean of the three (the way Hand and Till extend the AUC to more than two classes). The report also gives how often the real word is ranked first.

- **Why not reciprocal rank or NDCG:** they weigh the top of the ranking, so they mostly ask whether the real word is first. They also depend on how many candidates a question has.
- **Rank ranges:** a model's rank is the middle 95% of its ranks over 10,000 resamples of the documents, drawn within domains, as in Everything is Tokens.

Code: `src/shannon_game/score.py` and `report.py`. `make report` writes `outputs/results/models.csv`.

## Open

1. **Which documents.** Zach wants no AI-written text in the inputs. A blind read by Claude Opus scored 113 of the 616 documents 50 or more in 100 for prose an LLM wrote or rewrote, 14 of the pilot's 65 among them: two each in biomed, code, multilingual, news, reference and social, one each in math and science. The share follows the site (about half of PLOS, Frontiers and 360info; almost none of the government, court and fiction sites). A trial on one author's posts, whose own prose reads as human in every post, is Everything is Tokens' [PR #4](https://github.com/zachmayer/everything-is-tokens/pull/4). The pilot's answers can be scored with and without the 14.
   - On those 22 posts alone the test is 220 questions: about $220 for the 35 eligible models with caching ($126 of it GPT-5.5 Pro and GPT-5.4 Pro), after about $20 on Modal for the guesses.
2. **The pilot.** The 650 questions on eleven closed models, from Claude Fable 5.1 and GPT-6 Astra down to Haiku 5.5 and GPT-6 Luna: about $85 if the prompt caches work, $170 if not, at 500 output tokens an answer. It answers:
   - whether the hard words are too hard, too easy, or given away by how they look
   - how many tokens the least reasoning takes, which sets the full run's cost
3. **The full run's budget.**
   - Guesses for the other 551 documents: about $100 on Modal.
   - All 6,160 questions on the 35 eligible models: about $5,100 with caching at 500 output tokens an answer. GPT-5.5 Pro and GPT-5.4 Pro are $2,800 of that, as they have no cached price.
4. **Older models.** OpenAI retires GPT-5 and o3 on 2026-12-11, and GPT-4.1 and GPT-4o on 2027-01-14. A curve over model generations needs them asked before then. GPT-5 and o3 are in `inputs/models.toml`, and cost about $10 for the pilot's 650 questions; neither has been asked, and o3 can't answer without reasoning. GPT-4.1 and GPT-4o aren't in the file.
5. **Which parts make the score.** The real word's place is a fact. A guess's place is its open model's standing, not how likely the word is, so the guess order may leave the score: Zach leans toward the real word's and the random word's places alone. Every full ranking is saved, so the pilot's answers can be scored each way, reciprocal rank included, before choosing.
   - A more exact order among guesses: every open model's loss on every candidate, which is a third GPU pass and needs Everything is Tokens' engine to reuse a prompt's computation.
6. **A bridge to cross-entropy.** Open chat models could take the same test, to place closed models on Everything is Tokens' scale.
