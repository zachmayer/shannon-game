# Method details

*Written by Claude Fable 5.2.*

Every step is built. Steps 1 and 2 have run on the documents: Zvi Mowshowitz's 22 posts of November 2026. Steps 3 and 4 have run only on a pilot of 65 other documents (650 questions), so their figures below are the pilot's. No closed model has been asked yet: [Open](#open) lists what comes next.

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

- **Documents:** `inputs/documents/`: the 22 posts Zvi Mowshowitz published on [Don't Worry About the Vase](https://thezvi.substack.com/) in November 2026, as Markdown that keeps their lists, quotes and links: 1.15 MB. Zach chose one author whose own prose no AI writes (2026-12-07). The pin is the head of Everything is Tokens' [PR #4](https://github.com/zachmayer/everything-is-tokens/pull/4) until that lands.
- **Open models:** `inputs/models.toml`, 64 models that fit one GPU, and each one's score in `outputs/results/models.csv`.
- **Scores:** `outputs/scores/`, each model's loss on each of its own tokens of each document. Not in git: 0.4 GB for the 22 posts.

From this repo:

- **Closed models:** [`inputs/models.toml`](inputs/models.toml), the general text models the OpenAI, Anthropic and Gemini APIs list as current, each with its release date and list prices.

## 1. Words

Models split text into different tokens, so they are compared on words, which every model shares.

- **A word** is a word by the Unicode standard's rules ([UAX #29](https://unicode.org/reports/tr29/#Word_Boundaries)) that holds a letter or a digit: `don't`, `3.14`, `snake_case` and `example.com` are one word each.
- **The whitespace before a word belongs to it.** Almost every tokenizer does the same (` the` is one token), so a word's edges are token edges.
- **Punctuation and symbols belong to no word.** Models are scored on them, but never asked about them. Words hold 92% of the panel's loss on the 22 posts.
- **Size:** the 22 posts' 184,000 words average 5.0 bytes, and 99% are 19 bytes or shorter.
- **Link addresses:** a post writes a link as `[text](address)`. The pieces of an address are words like any others (`x.com`, a tweet's number), and models are scored on them, but the game never plays them: 9% of the posts' words.
- **Chinese and Japanese:** each Chinese character or hiragana is a word, and a run of katakana is one word. The standard has no dictionary, so these aren't a reader's words.
- **A model's loss on a word** is the loss of the word's tokens, in nats. A token that straddles two words is split between them by bytes. That is rare: on one document, 98.8% to 99.9% of words had token edges at both ends under four tokenizers, and their loss matched the tokens' sum exactly.
- **The panel** is the 62 open models whose tokenizer is a `tokenizer.json`, which loads without running code from the model's repo. Kimi Linear and Nanbeige ship other formats, so they guess in step 3 but have no say in step 2.

Code: `src/shannon_game/words.py` and `panel.py`. `make words` writes one file per document to `outputs/words/`.

## 2. Hard words

Ten words per document: the ten with the highest median loss across the panel, among the words outside link addresses. Nothing else decides it.

An address is copied, not written, and a tweet's nineteen-digit number is the hardest word of any post that links to one: with addresses in, 201 of the 220 hard words would be pieces of them.

The test is meant to be hard: a closed model reads more than an open one and sees the answer among the candidates. On the 22 posts the ten are mostly the handles and names of the people a post quotes, then its coinages and acronyms. In the first post they are `safetywash`, `Lighthaven`, `AdamYedidia` and `Aprii` (two handles), `SURA`, `FutureSearch`, `carcinization`, `CLTR`, `RLVR` and `Rao`.

A document's tenth hardest word is nearly as hard for the open models as its hardest:

| A document's | Median loss, bits | Best open model's loss, bits | Some open model gave it over 50% |
|---|---:|---:|---:|
| hardest word | 45.4 | 28.4 | no post |
| 3rd | 35.2 | 25.3 | no post |
| 10th | 25.7 | 17.1 | no post |
| 100th | 17.1 | 13.0 | no post |

What the rule brings with it:

- **A real word that looks unlike the guesses.** The open models guess ordinary words, and the real word is often a handle or a name. A closed model could rank it first for standing out, without reading the text.
- **No measure yet of how much that gives away.** Words with little text before them would show it: with nothing to read, anything better than chance is the giveaway. The posts are long, and only 4 of the 220 words are in a title line. [Open](#open) has another way to measure it.

Code: `src/shannon_game/hard.py`. `make hard` writes [`outputs/results/hard_words.csv`](outputs/results/hard_words.csv).

## 3. Guesses

Each open model says what it would have written in place of each hard word.

- **Prompt:** the text before the word, up to the model's last 4,000 tokens, after its start token. The whitespace before the word is left for the model to write.
- **Continuation:** the model writes 16 tokens, each its most likely next token, on the scoring stack Everything is Tokens ran it on.
- **Guess:** the first word of what it wrote, if it wrote past the word and began as the real word begins: with whitespace or without. A model that wrote punctuation first, or carried on the word before, has no guess.
- **On the pilot:** a model has a guess 87% of the time. Where it has none, it wrote punctuation first in 69% of cases.
- **Check against the scores:** where a model gave the real word more than an even chance when it was scored, its guess should be that word. It was, 19 times of 19.
- **Cost:** a GPU pass over every open model on Modal. The pilot's 65 documents cost $22; the 22 posts should cost about $18.
- **Known gaps:**
  - A model that writes the word and then stops has no guess, since nothing shows the word ended.
  - Some tokenizers join a full stop to the line break after it, so a prompt that ends at the full stop ends inside a token. Words there (2% of the pilot's) lose a guess more often: 22% against 14%.

Code: `src/shannon_game/guess/` and `modal/app.py`. `make guesses` writes one file per document and model to `outputs/guesses/`, holding the 16 tokens' text.

## 4. Questions

One question per hard word.

- **Candidates:**
  - the real word
  - the open models' distinct guesses
  - one random word: a word picked at random from the document's words outside link addresses, repeats included, that isn't already a candidate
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

1. **The guesses and the questions.** A Modal pass for the 220 hard words, about $18, which Zach has OK'd. Then `make questions`.
2. **GPT-5 and o3 first.** OpenAI retires both on 2026-12-11. Both are in `inputs/models.toml`, and the 220 questions cost about $5 for the two. It needs Zach's OpenAI key. o3 can't answer without reasoning. GPT-4.1 and GPT-4o retire on 2027-01-14 and aren't in the file.
3. **The run.** The 220 questions on the other 33 eligible models: about $220 with caching at 500 output tokens an answer, and $310 without. GPT-5.5 Pro and GPT-5.4 Pro are $129 of that, as they have no cached price. The first few models asked will show:
   - whether the hard words are too hard, too easy, or given away by how they look
   - how many tokens the least reasoning takes
4. **More documents.** The 22 posts are all of November's. December's will about double the questions. October's can't be used for six open models, whose weights are newer than its posts.
5. **What standing out gives away.** A control that shows a closed model the candidates without the document would measure it, for a few dollars: any score above chance there is the giveaway.
6. **Which parts make the score.** The real word's place is a fact. A guess's place is its open model's standing, not how likely the word is, so the guess order may leave the score: Zach leans toward the real word's and the random word's places alone. Every full ranking is saved, so answers can be scored each way, reciprocal rank included, before choosing.
   - A more exact order among guesses: every open model's loss on every candidate, which is a third GPU pass and needs Everything is Tokens' engine to reuse a prompt's computation.
7. **A bridge to cross-entropy.** Open chat models could take the same test, to place closed models on Everything is Tokens' scale.
