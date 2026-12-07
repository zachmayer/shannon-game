# Method details

*Written by Claude Fable 5.2.*

Every step is built. Steps 1 to 4 have run on the documents: Zvi Mowshowitz's 22 posts of November 2026. No closed model has been asked yet: [Open](#open) lists what comes next.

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

- **Documents:** `inputs/documents/`: the 22 posts Zvi Mowshowitz published on [Don't Worry About the Vase](https://thezvi.substack.com/) in November 2026, as Markdown that keeps their lists, quotes and links: 1.15 MB. Zach chose one author he is confident doesn't write with AI (2026-12-07).
- **Open models:** `inputs/models.toml`, 64 models that fit one GPU, and each one's score in `outputs/results/models.csv`.
- **Scores:** `outputs/scores/`, each model's loss on each of its own tokens of each document. Not in git: 0.4 GB for the 22 posts.

From this repo:

- **Closed models:** [`inputs/models.toml`](inputs/models.toml), the general text models the OpenAI, Anthropic and Gemini APIs list as current, each with its release date and list prices. OpenAI's Pro tier is left out: its two models would cost more than all the others together.

## 1. Words

Models split text into different tokens, so they are compared on words, which every model shares.

- **A word** is a run of letters, digits and underscores that holds a letter or a digit: the words of NLTK's [`WordPunctTokenizer`](https://www.nltk.org/api/nltk.tokenize.regexp.html#nltk.tokenize.regexp.WordPunctTokenizer). Any other punctuation ends a word: `don't` is two words (`don` and `t`), `3.14` is two, and `snake_case` is one. Zach chose the rule for being plain (2026-12-07).
- **The whitespace before a word belongs to it.** Almost every tokenizer does the same (` the` is one token), so most words' edges are token edges.
- **Punctuation and symbols belong to no word.** Models are scored on them, but never asked about them. Words hold 91% of the panel's loss on the 22 posts.
- **Size:** the 22 posts' 190,000 words average 4.7 bytes, and 99% are 14 bytes or shorter.
- **Links:** a post writes a link as `[text](address)`. The words of both parts are words like any others, and models are scored on them, but the game never plays them: 16% of the posts' words, 10% in addresses and 6% in link text. [Hard words](#2-hard-words) says why.
- **Text written without spaces,** such as Chinese, is one word from one punctuation mark to the next: the rule has no dictionary.
- **A model's loss on a word** is the loss of the word's tokens, in nats. A token that straddles a word's edge is split by bytes between the word and what is beside it. For the median panel model, 91% of all words and 95% of the hard words have token edges at both ends.
- **The panel** is the 62 open models whose tokenizer is a `tokenizer.json`, which loads without running code from the model's repo. Kimi Linear and Nanbeige ship other formats, so they guess in step 3 but have no say in step 2.

Code: `src/shannon_game/words.py` and `panel.py`. `make words` writes one file per document to `outputs/words/`.

## 2. Hard words

Ten words per document: the ten with the highest median loss across the panel, among the words outside links. Nothing else decides it.

- **A link's address is out.** An address is copied, not written, and a tweet's nineteen-digit number is the hardest word of any post that links to one: with nothing left out, 200 of the 220 hard words would be pieces of addresses.
- **A link's text is out** (Zach's rule, 2026-12-07). It is most often the handle of the person a post quotes: with only addresses left out, 71 of the 220 would be link text.

The test is meant to be hard: a closed model reads more than an open one and sees the answer among the candidates. On the 22 posts the ten are mostly coinages, acronyms, and the names of people, companies and benchmarks. In the first post they are `safetywash`, `Lighthaven`, `SURA`, `FutureSearch`, `carcinization`, `CLTR`, `RLVR`, `Rao`, `Amodei` and `Pacing`.

The words past the tenth are hard too: a document's hundredth hardest still costs the median open model 16 bits.

| A document's | Median loss, bits | Best open model's loss, bits | Some open model gave it over 50% |
|---|---:|---:|---:|
| hardest word | 39.1 | 28.3 | no post |
| 5th | 27.9 | 19.8 | no post |
| 10th | 24.0 | 17.2 | no post |
| 100th | 16.2 | 12.0 | no post |

What the rules bring with them:

- **A handle written outside a link stays.** 20 of the 220 words follow an `@` in a quoted tweet. Zach accepts that.
- **A real word that is a link's text goes.** `METR`, `Transluce` and `Megaspeed` are each left out where a post links them. Leaving out only the text of links to x.com would swap 21 of the 220 words and bring back a handle linked elsewhere (`AdamYedidia`, to LessWrong). Zach weighed that rule and kept the plain one.
- **A real word that looks unlike the guesses.** The open models guess ordinary words, and the real word is often a coinage or a name. A closed model could rank it first for standing out, without reading the text.
- **How much that gives away:** a player that never reads the document, and ranks the candidates by how unusual each looks (its loss under Everything is Tokens' baseline), scores 0.91 on the real-word part of the score and puts the real word first in 70% of the 220 questions. Outside the 20 questions after an `@`, only 3% of the open models' guesses look as unusual as the real word; after an `@`, 39% do. [Open](#open) has two fixes on the table, and a control that measures a closed model's own giveaway.

Code: `src/shannon_game/hard.py`. `make hard` writes [`outputs/results/hard_words.csv`](outputs/results/hard_words.csv).

## 3. Guesses

Each open model says what it would have written in place of each hard word.

- **Prompt:** the text before the word, up to the model's last 4,000 tokens, after its start token. The whitespace before the word is left for the model to write.
- **Continuation:** the model writes 16 tokens, each its most likely next token, on the scoring stack Everything is Tokens ran it on.
- **Guess:** the first word of what it wrote, by step 1's rule, if it wrote past the word and began as the real word begins: with whitespace or without. A model that wrote punctuation first, or carried on the word before, has no guess.
- **On the 22 posts:** a model has a guess 88% of the time. Where it has none, it wrote punctuation first in 87% of cases.
- **Check against the scores:** where a model gave the real word more than an even chance when it was scored, its guess should be that word. No model gave any of the 220 words that much, so these words can't show it: on the 110 words of an earlier rule it held 5 times of 5.
- **Cost:** a GPU pass over every open model on Modal: $20 for 220 words of the 22 posts, and $16 for 82 more, since loading the models is most of it.
- **Known gaps:**
  - A model that writes the word and then stops has no guess, since nothing shows the word ended.
  - Some tokenizers join a full stop to the line break after it, so a prompt that ends at the full stop ends inside a token. Words there (10 of the 220) lose a guess more often: 32% of the time, against 13% for words after a space.

Code: `src/shannon_game/guess/` and `modal/app.py`. `make guesses` writes one file per document and model to `outputs/guesses/`, holding the 16 tokens' text.

## 4. Questions

One question per hard word.

- **Candidates:**
  - the real word
  - the open models' distinct guesses
  - one random word: a word picked at random from the document's words outside links, repeats included, that isn't already a candidate
- **Spelling:** every candidate is normalized, so words that differ only in typography are one candidate, and a model that retypes one still names it:
  - Invisible formatting characters, such as soft hyphens, are dropped.
  - Unicode's compatibility forms are folded (NFKC): a narrow no-break space is a space, a full-width digit a digit, a superscript `¹` a `1`.
  - Typographic apostrophes are straight ones.
  - Whitespace is single spaces, with none at either end.
  - Case is kept: `Ovarian` and `ovarian` are different text. In 26 of the 220 questions two candidates differ only by case.
- **Order shown:** shuffled once per question, so every closed model sees the same order.
- **On the 22 posts:** half of the 220 questions have 8 candidates or fewer (a quarter have 5 or fewer, a quarter 11 or more, the most is 55), because the open models agree: the most popular guess is 55% of the models'. Some open model guessed the real word in 3 questions, and 5 questions have no guess at all: their only candidates are the real word and the random word. Normalizing changes none of the 2,000 real words and guesses: a word by step 1's rule holds no apostrophe or space.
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
- **Rank ranges:** a model's rank is the middle 95% of its ranks over 10,000 resamples of the documents, drawn within domains.

Code: `src/shannon_game/score.py` and `report.py`. `make report` writes `outputs/results/models.csv`.

## Open

1. **GPT-5 and o3 first.** OpenAI retires both on 2026-12-11. Both are in `inputs/models.toml`, and the 220 questions cost about $4 for the two. It needs Zach's OpenAI key. o3 can't answer without reasoning. GPT-4.1 and GPT-4o retire on 2027-01-14 and aren't in the file.
2. **The run.** The 220 questions on the other 31 eligible models: about $89 with caching at 500 output tokens an answer, and $182 without. At 2,000 output tokens an answer it is $244 with caching. The first few models asked will show:
   - whether the hard words are too hard, too easy, or given away by how they look
   - how many tokens the least reasoning takes
3. **More documents.** The 22 posts are all of November's. December's will about double the questions. October's can't be used for six open models, whose weights are newer than its posts.
4. **What standing out gives away.** A control that shows a closed model the candidates without the document would measure it, for a few dollars: any score above chance there is the giveaway. Two fixes, for Zach to choose (asked 2026-12-07):
   - **Decoys:** each question also lists the post's other hard words, a median of 9, and the real word is scored against them. There the player that never reads scores 0.50, and it costs nothing.
   - **Ten guesses from each open model** (Zach's idea), for more varied candidates: a GPU pass, about $20. Unmeasured; the 3% above suggests most of them would still be ordinary words.
5. **Which parts make the score.** The real word's place is a fact. A guess's place is its open model's standing, not how likely the word is, so the guess order may leave the score: Zach leans toward the real word's place alone (2026-12-07). Every full ranking is saved, so answers can be scored each way, reciprocal rank included, before choosing.
   - A more exact order among guesses: every open model's loss on every candidate, which is a third GPU pass and needs Everything is Tokens' engine to reuse a prompt's computation.
6. **A bridge to cross-entropy.** Open chat models could take the same test, to place closed models on Everything is Tokens' scale.
