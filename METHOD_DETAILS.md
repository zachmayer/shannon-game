# Method details

*Written by Claude Fable 5.2.*

Every step has run on the documents, Zvi Mowshowitz's 22 posts of November 2026: 220 picked words, 205 questions, and 32 closed models' answers to each (2026-12-08). [Results](#results) has what stands behind the README's ranking, and [Open](#open) what comes next.

## Contents

- [Inputs](#inputs)
- [Building a month's questions](#building-a-months-questions)
- [1. Words](#1-words)
- [2. Picked words](#2-picked-words)
- [3. Samples](#3-samples)
- [4. Questions](#4-questions)
- [5. Answers](#5-answers)
- [6. Score](#6-score)
- [Results](#results)
- [Why these choices](#why-these-choices)
- [Open](#open)

## Inputs

From [Everything is Tokens](https://github.com/zachmayer/everything-is-tokens), the submodule in `everything-is-tokens/`, at the commit pinned here:

- **Documents:** `inputs/documents/`: the 22 posts Zvi Mowshowitz published on [Don't Worry About the Vase](https://thezvi.substack.com/) in November 2026, as Markdown that keeps their lists, quotes and links: 1.15 MB. Zach chose one author he is confident doesn't write with AI (2026-12-07).
- **Open models:** `inputs/models.toml`, 64 models that fit one GPU, and each one's score in `outputs/results/models.csv`.
- **Scores:** `outputs/scores/`, each model's loss on each of its own tokens of each document. Not in git: 0.4 GB for the 22 posts.

From this repo:

- **Closed models:** [`inputs/models.toml`](inputs/models.toml), the general text models the OpenAI, Anthropic and Gemini APIs list as current, each with its release date and list prices: 38 models, 32 of them released before November 2026. Two kinds are left out:
  - OpenAI's Pro tier: its two models would cost more than all the others together.
  - Gemini 2.5 Flash-Lite: Google's API answers that it is no longer available to new users (2026-12-07).

## Building a month's questions

November's questions are in git. Another month's need, besides `make install`:

- Everything is Tokens' scores, which aren't in git: run its `make all` in `everything-is-tokens/`, or pass a folder that has them
- A Hugging Face token in `HF_TOKEN` the first time, for Gemma 3's gated tokenizers
- A [Modal](https://modal.com) account for the samples, set up as [Everything is Tokens' Modal page](https://github.com/zachmayer/everything-is-tokens/blob/main/modal/README.md) says

```sh
make words      # each open model's loss on every word (make words SCORES=<folder> for scores kept elsewhere)
make picks      # each document's ten words that tell the open models apart
make samples    # the best open model's continuations at every picked word, on Modal, which costs money
make questions  # the candidates for each picked word
```

Steps 1 to 4 say what each one does.

## 1. Words

Models split text into different tokens, so they are compared on words, which every model shares.

- **A word** is a run of letters, digits and underscores that holds a letter or a digit: the words of NLTK's [`WordPunctTokenizer`](https://www.nltk.org/api/nltk.tokenize.regexp.html#nltk.tokenize.regexp.WordPunctTokenizer). Any other punctuation ends a word: `don't` is two words (`don` and `t`), `3.14` is two, and `snake_case` is one. Zach chose the rule for being plain (2026-12-07).
- **The whitespace before a word belongs to it.** Almost every tokenizer does the same (` the` is one token), so most words' edges are token edges.
- **Punctuation and symbols belong to no word.** Models are scored on them, but they are never picked. Words hold 91% of the panel's loss on the 22 posts.
- **Size:** the 22 posts' 190,000 words average 4.7 bytes, and 99% are 14 bytes or shorter.
- **Links:** a post writes a link as `[text](address)`. The words of both parts are words like any others, and models are scored on them, but the game never plays them: 16% of the posts' words, 10% in addresses and 6% in link text. [Picked words](#2-picked-words) says why.
- **Text written without spaces,** such as Chinese, is one word from one punctuation mark to the next: the rule has no dictionary.
- **A model's loss on a word** is the loss of the word's tokens, in nats. A token that straddles a word's edge is split by bytes between the word and what is beside it. For the median panel model, 91% of words have token edges at both ends.
- **The panel** is the 62 open models whose tokenizer is a `tokenizer.json`, which loads without running code from the model's repo. Kimi Linear and Nanbeige ship other formats, so they have no say in step 2.

Code: `src/shannon_game/words.py` and `panel.py`. `make words` writes one file per document to `outputs/words/`.

## 2. Picked words

Ten words per document: the ones that tell a better open model from a worse one.

- **Halves:** the panel's 62 models in the order of their Everything is Tokens score on these documents: the 31 that score better, and the 31 that score worse.
- **Gap:** the worse half's mean loss on a word less the better half's, in bits.
- **Left out:** the words in links and handles, as below.
- **Set aside:** of the words left, the document's ten hardest, by the panel's median loss.
- **Picked:** of the rest, the ten with the widest gap. A tie goes to the earlier word.

What is left out, and why:

- **A link's address.** An address is copied, not written: a tweet's nineteen-digit number is the hardest word of any post that links to one.
- **A link's text** (Zach's rule, 2026-12-07). It is most often the handle of the person a post quotes. A real word that is a link's text goes too: `METR`, `Transluce` and `Megaspeed` are each left out where a post links them.
- **A handle** (Zach's rule, 2026-12-07): the word right after an `@`, as a quoted tweet writes a name. The word after any `@` goes, an email address's too.

On the 22 posts:

- **Few words have a wide gap.** 159,000 of the 190,000 words can be asked, about 7,200 a post. The gap's median is 0.6 bits, and one word in 170 has a gap as wide as the narrowest picked, 5.5 bits.
- **The picked words:** the better half loses a median of 5.9 bits on them and the worse half 14.7. The gap's median is 8.3 bits: 11.4 for a post's widest and 6.9 for its tenth.
- **They can be guessed.** Gemma 4 31B, the best open model, loses a median of 3.8 bits on them: one chance in 14. Half are written all in lowercase, and 70 of the 220 are words the post has already used.
- **The first post's ten,** widest gap first: `druthers`, `BIS`, `Huang`, `Thorbecke`, `Huang`, `Merica`, `freedums`, `centibillionaire`, `underindexing` and `must`.
- **The words set aside** are a post's names and coinages. The panel's median loss on them is 26.8 bits, Gemma's is 25.3, and their gap's median is 1.9 bits: no model expects them, so they tell no two apart.

Code: `src/shannon_game/picks.py`. `make picks` writes [`outputs/results/picked_words.csv`](outputs/results/picked_words.csv).

## 3. Samples

The month's best open model writes what it expects at each picked word.

- **Model:** the open model with the best Everything is Tokens score on the month's documents: Gemma 4 31B for November 2026, at 0.774. One model writes every post's candidates (Zach's rule, 2026-12-07).
- **Prompt:** the text before the word, up to the model's last 4,000 tokens, after its start token. The whitespace before the word is left for the model to write.
- **Samples:** 32 continuations at each picked word, of 24 tokens each, on the scoring stack Everything is Tokens ran the model on. Each token is drawn from the model's whole distribution at temperature 1: no top-p or top-k cut.
- **Seed:** a cut's first sample is seeded by a hash of the settings' seed and the text before the cut, and the rest count up from it. A cut's samples are the same whichever other cuts are sampled.
- **On the 220 picked words:** 91% of the 7,040 samples begin a word where the real word begins and write past it. Some sample wrote the real word at 139 of the 220, and 19% of all samples did.

Code: `src/shannon_game/sample/` and `modal/app.py`. `make samples` is one model's GPU pass on Modal. It writes one file per document to `outputs/samples/`, and draws only at the picked words a file doesn't hold.

## 4. Questions

One question per picked word: the real word and up to nine others.

- **A candidate is one word as the post writes it:** the text up to the next whitespace, with the punctuation written against it, such as `freedums,`, `Huang's` and `must-pass`. Step 1's words decide where to ask. The candidates are what a writer puts there.
- **The real word:** the text from where the picked word starts to the next whitespace.
- **The others:** the first words of the samples, in the order drawn, until there are nine different ones.
  - A sample counts if it begins a word where the real word begins: after whitespace where the real word has whitespace before it, and without where it has none. One that carries on the word before, or writes punctuation first, doesn't count.
  - A sample counts only if it wrote past its first word: nothing else shows that the word ended.
  - A first word that holds link syntax (`[`, `](` or `://`) is passed over.
  - Two words that differ only in case or punctuation are one candidate, in the spelling drawn first. A sample that wrote the real word, case and punctuation aside, adds nothing.
- **Fewest:** a picked word with fewer than three other candidates has no question.
- **Spelling:** every candidate is normalized, so a model that retypes one still names it:
  - Invisible formatting characters, such as soft hyphens, are dropped.
  - Unicode's compatibility forms are folded (NFKC): a narrow no-break space is a space, a full-width digit a digit, a superscript `¹` a `1`.
  - Typographic apostrophes and quotation marks are straight ones. Claude's 4.x models write `”` back as `"`, so a candidate that kept it could never be matched.
  - Whitespace is single spaces, with none at either end.
  - Case is kept.
- **Order shown:** shuffled once per question, so every closed model sees the same order.
- **On the 22 posts:** 205 of the 220 picked words have a question. At the other 15, Gemma's samples hold fewer than three other words. 158 questions show ten candidates and 47 show four to nine. A post has 8 to 10 questions. In 72 questions the real word holds punctuation, as `Huang's` and `druthers.` do.

Code: `src/shannon_game/questions.py`. `make questions` writes [`outputs/results/candidates.csv`](outputs/results/candidates.csv): with it and the documents, the closed models' test needs no GPU.

## 5. Answers

A closed model reads the text before the word and ranks the candidates, through its lab's API with [Pydantic AI](https://ai.pydantic.dev/).

Instructions:

```text
You will be given the start of a document, inside <document> tags. It stops partway through.
Then you will be given candidates for the text that comes next, inside <candidates> tags.
Rank every candidate by how likely it is to be what comes next in the document, most likely first.
Answer with the candidates in that order: each one once, written exactly as given.
```

Message:

```xml
<document>
(all the text before the word)
</document>
<candidates>
<candidate>freedoms.</candidate>
<candidate>freedums,</candidate>
</candidates>
```

Answer:

```json
{"ranking": ["freedums,", "freedoms."]}
```

- **Models:** a closed model takes part if it was released before the documents' month began, as an open model must be. Claude Fable 5.2, Gemini 4 and GPT-6.2 came out in November 2026, so they wait for December's documents.
- **Reasoning:** off, or the least a model allows where it can't be turned off (Pydantic AI's `thinking=False`).
- **Answer:** the candidates themselves in order, as a JSON list of strings, in at most 4,096 tokens. Every lab holds the answer to the same schema (Pydantic AI's `NativeOutput`), so every model answers in one form and none through a tool.
- **Check:** each word of the answer is normalized as the candidates are, and the answer must then be every candidate once. One that drops, repeats or changes a candidate is sent back, naming each, twice at most. What is saved is the candidates in the model's order.
- **Why the schema doesn't list the candidates:** a schema is part of the prompt, ahead of the document, so one that changed with each question would end the prompt cache's reuse. [Anthropic](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) says so outright, and [OpenAI's page](https://developers.openai.com/api/docs/guides/prompt-caching) implies it. [Gemini's](https://ai.google.dev/gemini-api/docs/caching) gives the order only for its newer Interactions API, where the schema also comes before the latest message.
- **No ranking:** a model has no ranking for a question when it still gives none, refuses, runs out of output, can't fit the text, or its lab rejects the request. That is saved with the reason and scores as a random ranking would ([step 6](#6-score)); `make answers ... ARGS=--again` asks those questions again.
- **Other failures** (a key, a spend or rate limit, the lab's servers, the network) save nothing and stop that model's run: the next run asks the rest.
- **Cap:** `make answers` needs `CAP`, in dollars at list prices. Every model asked in the run shares it, and no question is asked once the run has spent it: the next run asks the rest. Questions already sent are answered and paid for, so a run can pass its cap by the few answers on their way.
- **Prompt cache:** a document's questions are asked in the text's order, so each prompt begins with the text of the one before, which a lab's cache can serve at a fraction of the input price. What that takes depends on the lab (shares of input tokens read from the cache are the November run's):
  - **Claude, and GPT from 5.6,** reuse a cached prompt only up to a mark sent with it ([Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-caching), [OpenAI](https://developers.openai.com/api/docs/guides/prompt-caching)). For them the text is sent in blocks that end where earlier questions stopped, with a mark after the last two: where the question before stopped, to read what it wrote, and where this one stops, to write. A question after a post's first then reads the text up to the question before from the cache: 74% to 82% of all input on the twelve Claude models, 78% to 80% on the eight GPT models. Claude needs only the second mark, since it looks back from a mark for an earlier one. GPT reads only at a mark: with one, it read nothing of the question before. Claude's token counter gives the blocks the same count as the unbroken text, on all twelve models.
  - **Earlier GPT** caches the start of a prompt on its own, up to a boundary it sets every 128 to 2,048 tokens, by model: GPT-5, 5.2, 5.4, 5.4 mini and 5.5 read 71% to 81%, and o3 44%. The cache key OpenAI suggests for these models changed nothing at ten questions a post.
  - **Gemini** caches [when it chooses to](https://ai.google.dev/gemini-api/docs/caching), with nothing to send: Gemini 3.1 Flash-Lite read 47%, 3 Flash Preview 41% and 3.6 Flash 32%, and Gemini 3.5 Flash-Lite, 3.8 Flash and 3.1 Pro nothing, or next to it. Only Gemini's explicit cache would change that, and it isn't built: about $4 of a month's $8.
  - **Asked again,** a model is sent the first request with its answer and what was wrong with it, so it reads the first request from the cache. That needs Pydantic AI's `framing_announcement` off: otherwise it puts a paragraph of its own ahead of the instructions, for Claude Sonnet 4.6 always and for most of Claude and Gemini once an answer is sent back, and Claude Haiku 5.5 then wrote the whole text to the cache a second time. With it off, every model is told the instructions above and nothing else.
- **Cost:** from the tokens each API reports, at the list prices in `inputs/models.toml`.

### The no-document control

What a model makes of the candidates alone: `make answers ... NO_DOCUMENT=1`.

- **Questions:** every fifth of a document's, in the text's order: each post's first and sixth, 44 of the 205.
- **Asked:** the same candidates in the same order, with no `<document>` block, under instructions that say so:

```text
The start of a document stops partway through. The document is not shown.
You will be given candidates for the text that comes next, inside <candidates> tags.
Rank every candidate by how likely it is to be what comes next in the document, most likely first.
Answer with the candidates in that order: each one once, written exactly as given.
```

- **Kept apart:** its answers go in files of their own (`<model>.no-document.json`) and never into a model's score.

Code: `src/shannon_game/answers.py` and `closed.py`. `make answers MODELS='...' CAP=...` writes one file per document and model to `outputs/answers/`.

## 6. Score

An answer comes down to one number: the real word's place among the question's n candidates, where 1 is first. Every measure is made from the place and n:

| Measure | An answer's value | A random ranking gets | Over the 205 questions |
|---|---|---|---:|
| `first` | 1 if the real word is first, or else 0 | 1/n | 0.117 |
| `mrr` | 1/place | the mean of 1, 1/2 ... 1/n | 0.320 |
| `pairwise` | (n − place)/(n − 1): the share of the other candidates ranked below the real word | 0.5 | 0.500 |
| `log2_place` | log2 of the place: lower is better | log2(n!)/n | 2.045 |

- **A model's score** on a measure is its mean over the questions.
- **The headline score is `pairwise`:** the README's ranking and chart show it. It is one constant, `HEADLINE` in `src/shannon_game/score.py`, and every other measure is in `models.csv`. [Results](#results) says why.
- **No ranking** scores as a random ranking would on that question, and never as first.
- **Chance is each question's own:** a question shows 4 to 10 candidates, so what a random ranking gets is worked out per question, then averaged.
- **Who is reported:** a model that has answered every question, so models are compared on the same ones. Its control answers are reported once it has answered every control question.
- **Cost per 1,000 documents:** what the model's answers cost at list prices, over the documents it was asked about, times 1,000. The control's cost isn't in it.
- **Could swap:** the README says how close two models must be for another month's posts to plausibly swap them: Everything is Tokens' swap gap on the headline score. It is twice the standard error of the gap between neighbours in the ranking, the median over the neighbouring pairs, with documents as the unit.
- **Chart:** the headline score against cost per 1,000 documents, on a log scale, with the Pareto frontier: the models that no other model beats on both. Each lab has its own color and marker. Opened on its own, the chart names the model under the pointer.

What `make report` writes:

- [`outputs/results/ranks.csv`](outputs/results/ranks.csv): a row per model and question, from which any measure can be made again.
  - `model`, `doc_id`, `start`: whose answer, to which question
  - `document`: `shown`, or `hidden` for a control answer
  - `candidates`: n
  - `place`: the real word's place, empty where the model gave no ranking
  - `requests`: API calls, more than one where the model was asked again
  - `input_tokens`, `cache_read_tokens`, `cache_write_tokens`, `output_tokens`, `usd`: what the answer took
- [`outputs/results/models.csv`](outputs/results/models.csv): a row per model, best headline score first.
  - `questions`, `unranked`: how many it answered, and how many of those with no ranking
  - `first`, `mrr`, `pairwise`, `log2_place`: its score on each measure
  - `no_document`: its headline score on the control's answers, empty if it wasn't asked
  - `usd`, `usd_per_1000`: what its answers cost in all, and per 1,000 documents
  - `lab`, `released`
- The README's ranking, between its `results` markers, and `docs/charts/all.svg`.

Code: `src/shannon_game/score.py`, `report.py` and `chart.py`.

## Results

November 2026: 32 closed models answered the 205 questions on 2026-12-08. The ranking is in the [README](README.md), and every figure here is made from `outputs/results/ranks.csv` and `models.csv`.

**The run**

- **Answers:** 6,560. Four have no ranking, and 277 took a second or third request.
- **Cost:** $65.43 at list prices, as each lab's pricing page had them on 2026-12-08: Anthropic $36.53, OpenAI $21.33 and Google $7.58. With no prompt cache the same tokens would cost $176.65.
- **Read from the cache:** 80% of Claude's input tokens, 74% of OpenAI's and 21% of Gemini's.
- **The control** cost $2.78 more.

**The control: the questions without the text**

- **Without the text** the 32 models score 0.21 to 0.57 on the control's 44 questions, and 0.39 on average: below a random ranking, because the real word is the least ordinary candidate. Four score above 0.5, the highest 0.57 (Gemini 3.5 Flash-Lite): at 44 questions a score is good to about 0.09 either way.
- **With the text** the same 44 questions average 0.77, and every model scores higher than without: by 0.13 (Claude Haiku 4.5) to 0.67 (GPT-6 Astra).
- **A model's score without the text says nothing of its score with it:** their rank correlation is -0.21.

**Against other measures**

Rank correlations (Spearman) with the score:

| Measure | Models | Correlation |
|---|---:|---:|
| OpenAI's published pretraining loss | 7 | 0.75 |
| The same without o3 | 6 | 0.94 |
| Anthropic's published pretraining loss | 7 | 0.68 |
| Anpaure's AUC | 32 | 0.94 |

- **OpenAI's losses** are per token on its own code, from [Perplexity and Intelligence](https://openai.com/index/perplexity-and-intelligence/): GPT-6 Astra, GPT-5.6 Sol, GPT-5.5, 5.4, 5.2, 5 and o3. This ranking swaps one neighbouring pair, GPT-5.5 over GPT-5.6 Sol, and puts o3 fourth of the seven where OpenAI's has it last.
- **o3 reasons the most:** 620 tokens an answer, the least it allows. Its published point is also one it shares with GPT-4.1.
- **Anthropic's losses** are on its own code, read from the labels of a chart in [Measuring Model Capabilities for Pacing the Frontier](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier): Opus 5.5, Fable 5.1, Fable 5, Opus 5, 4.8, 4.7 and 4.6, from 0.243 to 0.264. This ranking has the same top three in the same order. The other four sit within one could-swap gap of each other here (0.797 to 0.839), in another order.
- **Anpaure's index** has the same 32 models rank a real continuation, six words of prose or a line of code, against seven that Mistral Small 24B sampled, at 954 places in other documents of November 2026.
- **Seven models are weak evidence:** by luck alone a correlation reaches 0.75 one time in twenty, and 0.68 one time in eleven. Anpaure's 32 models are the firm check.

**Which measure is the score**

Each measure of [step 6](#6-score), on the 32 models and 205 questions, with documents as the unit:

| Measure | Could-swap gap | Best to worst, in gaps | Pairs of models told apart | Half against half | With Anpaure's AUC |
|---|---:|---:|---:|---:|---:|
| `first` | 0.072 | 6.7 | 71% | 0.90 | 0.94 |
| `mrr` | 0.048 | 7.9 | 74% | 0.93 | 0.94 |
| `pairwise` | 0.042 | 8.4 | 76% | 0.94 | 0.94 |
| `log2_place` | 0.157 | 7.9 | 75% | 0.94 | 0.95 |

- **Could-swap gap:** as in step 6, in the measure's own units. **Best to worst** is the distance from the top model to the bottom one, in those gaps. `log2_place` is better when lower, so its correlation with Anpaure's AUC has its sign turned.
- **Pairs told apart:** of the 496 pairs of models, the share whose difference is at least twice its standard error.
- **Half against half:** the posts split in two at random, 2,000 times: the rank correlation between the models' scores on one half and on the other.
- **Pairwise is the headline.** It spans the most gaps, tells the most pairs apart and repeats best. The outside measures don't choose between them: all four give 0.75 on OpenAI's losses, 0.61 to 0.68 on Anthropic's and 0.94 to 0.95 on Anpaure's.
- **The measures rank the models nearly alike:** any two of them correlate 0.987 or more.
- Anpaure's own traces led to the same choice: the places below first still predict a model's loss once its share ranked first is known.

## Why these choices

<!-- why:start. The design pilot's evidence for each parameter. The pilot's table is between the
pilot-table markers: replace it there. -->

A design pilot (2026-12-07) asked closed models, through their APIs, questions built on the same 22 posts in each of these ways:

- **Words:** a post's ten with the widest gap, its ten hardest, or twenty at random
- **Candidates:** one, three, six or ten words long, all sampled from Gemma 4 31B
- **Text:** all of it before the word, or none

Its scores, on the pairwise measure, where a random ranking gets 0.5. Each model read the whole text. Claude Haiku 5.5 answered every question of a row, and Sonnet 5.5 and Opus 5.5 the same 88. z is the paired difference between two models on those 88, over its spread across resampled posts. The last column is the tokens Haiku wrote for an answer.

<!-- pilot-table:start -->
| Words | Candidates | Haiku 5.5 | Sonnet 5.5 | Opus 5.5 | Sonnet over Haiku, z | Opus over Sonnet, z | Tokens Haiku wrote |
|---|---|---:|---:|---:|---:|---:|---:|
| Widest gap | 1 word | 0.599 | 0.762 | 0.855 | 3.8 | 5.6 | 46 |
| Widest gap | 6 words | 0.626 | 0.724 | 0.777 | 2.7 | 1.9 | 157 |
| Hardest | 6 words | 0.383 | 0.410 | 0.578 | 2.1 | 4.9 | 155 |
| Random | 1 word | 0.623 | 0.709 | 0.764 | 3.1 | 1.6 | 37 |
| Random | 3 words | 0.563 | 0.589 | 0.688 | 2.6 | 4.2 | 78 |
| Random | 6 words | 0.590 | 0.638 | 0.705 | 1.8 | 3.1 | 139 |
| Random | 10 words | 0.616 | 0.658 | 0.754 | 1.6 | 4.3 | 216 |
<!-- pilot-table:end -->

The first row is the design. It tells the three models apart best, and its answers are among the shortest.

**Which words**

- **The widest gap, not the hardest.** On a post's hardest words the real word is a name or a coinage that no model expects, the best open model included: with the text, Haiku and Sonnet rank it below most of the candidates (0.383 and 0.410). On one-word candidates Haiku scores 0.210.
- **The widest gap, not random words.** One word at a random place separates Sonnet from Haiku nearly as well (z of 3.1 against 3.8), but not Opus from Sonnet (1.6 against 5.6). Zach likes deliberately hard words (2026-12-07).
- **Halves of the panel, by score.** The rule uses every panel model, and it holds on models it didn't see: picked with the odd-ranked models alone, the words' gap is 8.7 bits on those models and 7.6 on the even-ranked ones, against 1.0 for all words.
- **Ten set aside.** With none set aside, 14 of the 220 picks would be words the better half itself loses 24.9 bits on: hardest words again.
- **Ten a post** (Zach, 2026-12-07). More are there to pick: a post's 20th widest gap has a median of 6.1 bits and its 50th 4.9, against 6.9 for the tenth.

**Which candidates**

- **Written by a model, one model for every post** (Zach, 2026-12-07): the month's best at predicting these documents.
- **One word.** Longer candidates tell the three models apart less well (the second row), take three times the output, and give more away without the text: Haiku scores 0.611 on six-word candidates it is shown alone, against 0.626 with the text.
- **Temperature 1, no top-p or top-k:** the samples are draws from the model's own distribution, so a word comes up as often as the model expects it.
- **32 samples:** at 158 of the 220 picked words they hold nine or more different other words.
- **24 tokens:** what the pilot's longest candidates took. A first word needs far fewer, but November's samples are drawn and paid for, and the settings are part of their cache key.
- **4,000 tokens of text before the word:** what the open models read when they are sampled, on the scoring stack. The closed models read all of it.
- **Nine others, and at least three:** ten candidates where the samples hold them, and no question where a model could hardly be wrong. 47 of the 205 questions show fewer than ten, so every measure uses each question's own count.

**What the candidates give away without the text**

- **The real word is still the odd one out.** A player that never reads the document, and ranks the most unusual-looking candidate first (by its loss under Everything is Tokens' baseline), would score 0.770. One that ranks the longest first would score 0.614.
- **No model asked played that way.** Shown the candidates alone, seven models all scored below a random ranking: Claude Haiku 5.5 0.448, Opus 5.5 0.413, Gemini 3.1 Pro 0.413, Sonnet 5.5 0.378, o3 0.360, Gemini 3.8 Flash 0.338 and GPT-5 0.329. They rank the ordinary words first.
- **The text is what lifts them:** by 0.15 for Haiku, 0.38 for Sonnet and 0.44 for Opus.
- **So the control** asks every model a fifth of the questions without the text: a model that scores well there is reading the candidates, not the document.

**How a model is asked**

- **All the text before the word.** No cut-off to choose, and with a prompt cache it is cheap: the run cost $65 where the same tokens uncached would cost $177.
- **The least reasoning a model allows:** the game asks what a model expects next, as a next-token loss does. Reasoning is also most of an answer where it can't be turned off: o3 wrote 620 tokens an answer, Gemini 3.1 Pro 357 and Gemini 3.8 Flash 194, against 31 to 91 for the others.
- **The wording** is the pilot's, word for word: it calls a candidate "the text that comes next", since a candidate keeps its punctuation.

**The headline score**

- **Pairwise:** it tells the most pairs of models apart and repeats best ([Results](#results)), and a random ranking gets 0.5 on it however many candidates a question shows.
- **Every measure can be made again** from `ranks.csv`.

<!-- why:end -->

## Open

1. **More documents.** The 22 posts are all of November's. December's will about double the questions, and Claude Fable 5.2, Gemini 4 and GPT-6.2 can take them. GPT-5 and o3 can't: OpenAI retires both on 2026-12-11.
2. **Twenty words a post.** A post's 20th widest gap is nearly as wide as its tenth (6.1 bits against 6.9). Twice the questions would narrow the could-swap gap by about a quarter, from 0.042 to about 0.031: halving each post's questions widens it 1.37 times, where independent questions would give 1.41. A month asked at twenty in one pass costs about half as much again in API fees. Asked afterwards, as November's second ten would be, they cost about what the first ten did. Zach's call.
3. **Reasoning that can't be turned off.** Six models write more than an answer takes, so they reason first: o3 (620 tokens an answer), Gemini 3.1 Pro (357), Gemini 3.8 Flash (194), Claude Fable 5 (91), GPT-6.1 Sol (84) and GPT-6 Astra (78), where the others write 31 to 65. Their scores aren't quite the same test as the others'. Pydantic AI's profiles say eight can't turn reasoning off: five of the six, and GPT-5, Claude Opus 5.5 and Claude Fable 5.1, which write no more than the rest.
4. **One candidate family.** Every wrong answer is Gemma 4 31B's, a Google model, so the score could mix prediction with how a model takes Gemma's words. Against Anpaure's index, whose samples are Mistral's, Google's six models sit 0.024 above the line through all 32 (standard error 0.015), Anthropic's twelve 0.005 above and OpenAI's fourteen 0.014 below: no lab stands apart (p = 0.16). Candidates from two or three families would test it.
5. **A bridge to cross-entropy.** Open chat models could take the same test, to place closed models on Everything is Tokens' scale.
