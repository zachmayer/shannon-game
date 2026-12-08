# Method details

*Written by Claude Fable 5.2.*

Every step has run on the documents, Zvi Mowshowitz's 22 posts of November 2026: 440 picked words, 429 questions, and 38 closed models' answers to each (2026-12-08). [Results](#results) has what stands behind the README's ranking, and [Open](#open) what comes next.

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

- **Documents:** `inputs/documents/`: the 22 posts Zvi Mowshowitz published on [Don't Worry About the Vase](https://thezvi.substack.com/) in November 2026, as Markdown that keeps their lists, quotes and links: 1.15 MB. Zach, the benchmark's author, chose one writer he is confident doesn't write with AI (2026-12-07).
- **Open models:** `inputs/models.toml`, 64 models that fit one GPU, and each one's score in `outputs/results/models.csv`.
- **Scores:** `outputs/scores/`, each model's loss on each of its own tokens of each document. Not in git: 0.4 GB for the 22 posts.

From this repo:

- **Closed models:** [`inputs/models.toml`](inputs/models.toml), the general text models the OpenAI, Anthropic and Gemini APIs list as current, each with its release date and list prices, and its training cutoff where it needs one: 38 models. Four kinds are left out:
  - Specialised models (cyber, life sciences, law, healthcare), and Claude Mythos, whose access is limited.
  - OpenAI's Pro tier (Zach, 2026-12-07): its two models would cost more than all the others together.
  - Gemini 2.5 Flash-Lite and Gemini 4 Argon: Google's API answers that each is no longer available to new users (2026-12-07 and 2026-12-08).
  - Deprecated models, but for GPT-5 and o3, which Zach wanted asked before OpenAI retires them on 2026-12-11.

## Building a month's questions

November's questions are in git. Another month's need, besides `make install`:

- Everything is Tokens' scores, which aren't in git: run its `make all` in `everything-is-tokens/`, or pass a folder that has them
- A Hugging Face token in `HF_TOKEN` the first time, for Gemma 3's gated tokenizers
- A [Modal](https://modal.com) account for the samples, set up as [Everything is Tokens' Modal page](https://github.com/zachmayer/everything-is-tokens/blob/main/modal/README.md) says

```sh
make words      # each open model's loss on every word (make words SCORES=<folder> for scores kept elsewhere)
make picks      # each document's twenty hardest words
make samples    # the best open model's continuations at every picked word, on Modal, which costs money
make questions  # the candidates for each picked word
```

Steps 1 to 4 say what each one does.

## 1. Words

Models split text into different tokens, so they are compared on words, which every model shares.

- **A word** is a run of letters, digits and underscores that holds a letter or a digit: the words of NLTK's [`WordPunctTokenizer`](https://www.nltk.org/api/nltk.tokenize.regexp.html#nltk.tokenize.regexp.WordPunctTokenizer). Any other punctuation ends a word: `don't` is two words (`don` and `t`), `3.14` is two, and `snake_case` is one. Zach chose the rule for being plain (2026-12-07).
- **The whitespace before a word belongs to it.** Almost every tokenizer does the same (` the` is one token), so most words' edges are token edges.
- **Punctuation and symbols belong to no word.** Models are scored on them, but they are never picked. Words hold 91% of the open models' loss on the 22 posts.
- **Size:** the 22 posts' 190,000 words average 4.7 bytes, and 99% are 14 bytes or shorter.
- **Links:** a post writes a link as `[text](address)`. The words of both parts are words like any others, and models are scored on them, but the game never plays them: 16% of the posts' words, 10% in addresses and 6% in link text. [Picked words](#2-picked-words) says why.
- **Text written without spaces,** such as Chinese, is one word from one punctuation mark to the next: the rule has no dictionary.
- **A model's loss on a word** is the loss of the word's tokens, in nats. A token that straddles a word's edge is split by bytes between the word and what is beside it. For the median model of the panel below, 91% of words have token edges at both ends.
- **The panel** is the 62 open models whose tokenizer is a `tokenizer.json`, which loads without running code from the model's repo. Kimi Linear and Nanbeige ship other formats, so they have no say in step 2.

Code: `src/shannon_game/words.py` and `panel.py`. `make words` writes one file per document to `outputs/words/`.

## 2. Picked words

Twenty words per document: its hardest, the ones the open models lose the most bits on (Zach, 2026-12-08).

- **Hardness:** the panel's median loss on a word: the median over its 62 models, in bits.
- **Left out:** the words in links and handles, as below.
- **Picked:** of the words left, the document's twenty hardest. A tie goes to the earlier word.

What is left out, and why:

- **A link's address.** An address is copied, not written: a tweet's nineteen-digit number is the hardest word of any post that links to one.
- **A link's text** (Zach's rule, 2026-12-07). It is most often the handle of the person a post quotes. A real word that is a link's text goes too: `METR`, `Transluce` and `Megaspeed` are each left out where a post links them.
- **A handle** (Zach's rule, 2026-12-07): the word right after an `@`, as a quoted tweet writes a name. The word after any `@` goes, an email address's too.

On the 22 posts:

- **Few words are this hard.** 159,000 of the 190,000 words can be asked, about 7,200 a post. The panel's median loss on a word has a median of 3.5 bits, and one word in 106 is as hard as the easiest picked, 18.0 bits.
- **The picked words:** the panel's median loss on them has a median of 24.0 bits, one chance in 17 million. It is 35.4 bits for a post's hardest and 21.1 for its twentieth.
- **No open model expects them.** Gemma 4 31B, the best open model, loses a median of 22.7 bits on them. The panel model that does best on each word loses a median of 17.3: one chance in 160,000.
- **They are names, coinages, numbers and plain words in unexpected places.** 243 of the 440 start with a capital letter, 4 are numbers and 193 are lower case, `allocated` and `resting` among them. 48 are words the post has already used.
- **The first post's twenty,** hardest first: `Megaspeed`, `953049583`, `Aperia`, `DARVO`, `chuminess`, `Depue`, `Natsec`, `Colette`, `outperforming`, `untempted`, `directionally`, `Dwarkesh`, `allocated`, `centibillionaire`, `Litong`, `80`, `resting`, `Conflict`, `underindexing` and `freedums`.

Code: `src/shannon_game/picks.py`. `make picks` writes [`outputs/results/picked_words.csv`](outputs/results/picked_words.csv).

## 3. Samples

The month's best open model writes what it expects at each picked word.

- **Model:** the open model with the best Everything is Tokens score on the month's documents: Gemma 4 31B for November 2026, which scores 0.774 there on its scale of 0 to 1. One model writes every post's candidates (Zach's rule, 2026-12-07).
- **Prompt:** the text before the word, up to the model's last 4,000 tokens, after its start token. The text is cut where the whitespace before the word starts, which is left for the model to write.
- **Samples:** 32 continuations at each picked word, of 24 tokens each, on the scoring stack Everything is Tokens ran the model on. Each token is drawn from the model's whole distribution at temperature 1: no top-p or top-k cut.
- **Seed:** a cut's first sample is seeded by a hash of the settings' seed and the text before the cut, and the rest count up from it. A cut's samples are the same whichever other cuts are sampled.
- **On the 440 picked words:** 87% of the 14,080 samples begin a word where the real word begins and write past it. Some sample wrote the real word at 3 of the 440.

Code: `src/shannon_game/samples/` and `modal/app.py`. `make samples` is one model's GPU pass on Modal. It writes one file per document to `outputs/samples/`, and draws only at the picked words a file doesn't hold.

## 4. Questions

One question per picked word: the real word and up to nine others.

- **A candidate is one word as the post writes it:** the text up to the next whitespace, with the punctuation written against it, such as `freedums,`, `Goodhart's` and `diary-style`. Step 1's words decide where to ask. The candidates are what a writer puts there.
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
- **On the 22 posts:** 429 of the 440 picked words have a question. At the other 11, Gemma's samples hold fewer than three other words. 391 questions show ten candidates and 38 show four to nine. A post has 18 to 20 questions. In 110 questions the real word holds punctuation, as `freedums,` and `Goodhart's` do.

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

- **Models:** a closed model takes part if its training data ends before the documents' month began (Zach, 2026-12-08: "let's cut based on the training data cutoff I'd rather test more models"). That is a model released before the month, as an open model must be, or one whose lab states a training cutoff before it.
  - Six of the 38 were released in November 2026 and take part on their cutoffs: GPT-6.2 Astra (May 18, 2026), GPT-6.2 Sol (June 1, 2026), Claude Fable 5.2 (June 2026), and Gemini 4 Carbon, Hydrogen and Neon (March 2026). `inputs/models.toml` has each lab's page.
  - A cutoff is the lab's own claim. [Results](#results) checks it against the posts' dates.
- **Reasoning:** off, or the least a model allows where it can't be turned off (Pydantic AI's `thinking=False`). Zach, 2026-12-08: "It's fine if some models do reason so long as we use the min reasoning possible". What each model is sent:

  | Lab | Setting | Models |
  |---|---|---|
  | OpenAI | `reasoning.effort: none` | GPT-6.1 Terra, GPT-6 Sol and Luna, GPT-5.6 Sol, Terra and Luna, GPT-5.5, 5.4, 5.4 mini and 5.2 |
  | OpenAI | `reasoning.effort: minimal` | GPT-5 |
  | OpenAI | `reasoning.effort: low`, their least | GPT-6.2 Astra and Sol, GPT-6.1 Sol, GPT-6 Astra, o3 |
  | Anthropic | no thinking: `disabled`, or no setting on the 4.x models | Claude Haiku 5.5, Opus 5, Sonnet 5, Opus 4.8, 4.7 and 4.6, Sonnet 4.6, Haiku 4.5 |
  | Anthropic | `thinking: between_tools`: none before an answer | Claude Sonnet 5.5 |
  | Anthropic | `thinking: adaptive` at `effort: low`, their least | Claude Fable 5.2, 5.1 and 5, Opus 5.5 |
  | Google | `thinking_level: MINIMAL` | Gemini 3.6 Flash, 3.5 Flash-Lite, 3.1 Flash-Lite, 3 Flash Preview |
  | Google | `thinking_level: LOW`, their least | Gemini 4 Neon, Hydrogen and Carbon, Gemini 3.8 Flash, Gemini 3.1 Pro |

  Each lab's pages say these 14 models can't reason less, but for o3, whose page doesn't say.
- **Answer:** the candidates themselves in order, as a JSON list of strings, in at most 4,096 tokens. Every lab holds the answer to the same schema (Pydantic AI's `NativeOutput`), so every model answers in one form and none through a tool.
- **Check:** each word of the answer is normalized as the candidates are, and the answer must then be every candidate once. One that drops, repeats or changes a candidate is sent back, naming each, twice at most. What is saved is the candidates in the model's order.
- **Why the schema doesn't list the candidates:** a schema is part of the prompt, ahead of the document, so one that changed with each question would end the prompt cache's reuse. [Anthropic](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) says so outright, and [OpenAI's page](https://developers.openai.com/api/docs/guides/prompt-caching) implies it. [Gemini's](https://ai.google.dev/gemini-api/docs/caching) gives the order only for its newer Interactions API, where the schema also comes before the latest message.
- **No ranking:** a model has no ranking for a question when it still gives none, refuses, runs out of output, can't fit the text, or its lab rejects the request. That is saved with the reason and scores as a random ranking would ([step 6](#6-score)); `make answers ... ARGS=--again` asks those questions again.
- **Other failures** (a key, a spend or rate limit, the lab's servers, the network) save nothing and stop that model's run: the next run asks the rest.
- **Cap:** `make answers` needs `CAP`, in dollars at list prices. Every model asked in the run shares it, and no question is asked once the run has spent it: the next run asks the rest. Questions already sent are answered and paid for, so a run can pass its cap by the few answers on their way.
- **Prompt cache:** a document's questions are asked in the text's order, so each prompt begins with the text of the one before, which a lab's cache can serve at a fraction of the input price. What that takes depends on the lab (shares of input tokens read from the cache are the November run's):
  - **Claude, and GPT from 5.6,** reuse a cached prompt only up to a mark sent with it ([Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-caching), [OpenAI](https://developers.openai.com/api/docs/guides/prompt-caching)). For them the text is sent in blocks that end where earlier questions stopped, with a mark after the last two: where the question before stopped, to read what it wrote, and where this one stops, to write. A question after a post's first then reads the text up to the question before from the cache: 80% to 90% of all input on the thirteen Claude models, 83% to 85% on the ten GPT models. Claude needs only the second mark, since it looks back from a mark for an earlier one. GPT reads only at a mark: with one, it read nothing of the question before. Claude's token counter gives the blocks the same count as the unbroken text, on the twelve models it was tried on.
  - **Earlier GPT** caches the start of a prompt on its own, up to a boundary it sets every 128 to 2,048 tokens, by model: GPT-5, 5.2, 5.4, 5.4 mini and 5.5 read 79% to 88%, and o3 61%. The cache key OpenAI suggests for these models changed nothing at ten questions a post.
  - **Gemini** caches [when it chooses to](https://ai.google.dev/gemini-api/docs/caching), with nothing to send: Gemini 3.1 Flash-Lite read 59%, 3 Flash Preview 49%, 3.6 Flash 37% and Gemini 4 Neon 12%, and Gemini 4 Carbon, 4 Hydrogen, 3.8 Flash, 3.5 Flash-Lite and 3.1 Pro 4% or less. Only Gemini's explicit cache would change that, and it isn't built ([Open](#open)).
  - **Asked again,** a model is sent the first request with its answer and what was wrong with it, so it reads the first request from the cache. That needs Pydantic AI's `framing_announcement` off: otherwise it puts a paragraph of its own ahead of the instructions, for Claude Sonnet 4.6 always and for most of Claude and Gemini once an answer is sent back, and Claude Haiku 5.5 then wrote the whole text to the cache a second time. With it off, every model is told the instructions above and nothing else.
- **Cost:** from the tokens each API reports, at the list prices in `inputs/models.toml`.

### The no-document control

What a model makes of the candidates alone: `make answers ... NO_DOCUMENT=1`.

- **Questions:** every fifth of a document's, in the text's order: each post's first, sixth, eleventh and sixteenth, 88 of the 429.
- **Asked:** the same candidates in the same order, with no `<document>` block, under instructions that say so:

```text
The start of a document stops partway through. The document is not shown.
You will be given candidates for the text that comes next, inside <candidates> tags.
Rank every candidate by how likely it is to be what comes next in the document, most likely first.
Answer with the candidates in that order: each one once, written exactly as given.
```

- **Kept apart:** its answers go in files of their own (`<model>.no-document.json`) and never into a model's score.

Code: `src/shannon_game/answers/` and `closed.py`. `make answers MODELS='...' CAP=...` writes one file per document and model to `outputs/answers/`.

## 6. Score

An answer comes down to one number: the real word's place among the question's n candidates, where 1 is first. Every measure is made from the place and n:

| Measure | An answer's value | A random ranking gets | Over the 429 questions |
|---|---|---|---:|
| `first` | 1 if the real word is first, or else 0 | 1/n | 0.105 |
| `mrr` | 1/place: averaged, the mean reciprocal rank | the mean of 1, 1/2 ... 1/n | 0.302 |
| `pairwise` | (n − place)/(n − 1): the share of the other candidates ranked below the real word | 0.5 | 0.500 |
| `log2_place` | log2 of the place: lower is better | log2(n!)/n | 2.133 |

- **A model's score** on a measure is its mean over the questions.
- **The headline score is `mrr`** (Zach, 2026-12-08): the README's ranking and chart show it. It is one constant, `HEADLINE` in `src/shannon_game/score.py`, and every other measure is in `models.csv`. It runs from 0.105, the real word always last, to 1, always first.
- **No ranking** scores as a random ranking would on that question, and never as first.
- **A random ranking's score is each question's own:** a question shows 4 to 10 candidates, so it is worked out per question, then averaged.
- **Who is reported:** a model that has answered every question, so models are compared on the same ones. Its control answers are reported once it has answered every control question.
- **Cost per 1,000 documents:** what the model's answers cost at list prices, over the documents it was asked about, times 1,000. The control's cost isn't in it.
- **Could swap:** the README says how close two models must be for another month's posts to plausibly swap them: Everything is Tokens' swap gap on the headline score. It is twice the standard error of the gap between neighbours in the ranking, the median over the neighbouring pairs, with documents as the unit.
- **Chart:** the headline score against cost per 1,000 documents, on a log scale, with the Pareto frontier: the models that no other model beats on both. Each lab has its own color and marker. Opened on its own, the chart names the model under the pointer.

What `make report` writes:

- [`outputs/results/ranks.csv`](outputs/results/ranks.csv): a row per model and question, from which any measure can be made again.
  - `model`, `doc_id`, `cut`: whose answer, to which question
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
  - `lab`, `released`, and `cutoff`: the training cutoff `inputs/models.toml` records for it, empty if none
- The README's ranking, between its `results` markers, and `docs/charts/all.svg`. A `*` on a release date marks a model released once the month had begun.

Code: `src/shannon_game/score.py`, `report.py` and `chart.py`.

## Results

November 2026: 38 closed models answered the 429 questions on 2026-12-08. The ranking is in the [README](README.md), and every figure here is made from `outputs/results/ranks.csv` and `models.csv`.

**The run**

- **Answers:** 16,302. Nine have no ranking, and 623 took a second or third request.
  - Claude Fable 5 and Fable 5.1 each refused one question.
  - Gemini 3 Flash Preview (three questions), Gemini 3.1 Flash-Lite (two), GPT-6 Luna and GPT-5.6 Luna (one each) never gave every candidate once.
- **Cost:** $152.45 at list prices, as each lab's pricing page had them on 2026-12-08: Anthropic $59.06, Google $48.66 and OpenAI $44.72. With no prompt cache the same tokens would cost $456.89.
- **Read from the cache:** 88% of Claude's input tokens, 82% of OpenAI's and 19% of Gemini's.
- **The control** cost $7.66 more.
- **Google's API paused the run.** Asked about four documents at once by each of nine Gemini models, it stopped answering after $34 in about seven minutes: "Your project is temporarily rate-limited to prevent exceeding its monthly spending cap". It answered again four minutes later, and the rest ran two documents at a time (`ARGS='--concurrency 2'`).

**Against a random ranking**

A random ranking scores 0.302. With documents as the unit:

- **6 models score above it** by at least twice their standard error: GPT-6 Astra, GPT-6.2 Astra, GPT-6.1 Sol, Gemini 3.8 Flash, Gemini 4 Neon and Gemini 4 Carbon.
- **18 score below it** by as much: GPT-5.5 (0.269) down to GPT-5.4 mini (0.167).
- **14 can't be told from it:** Claude Fable 5.2 (0.344) down to Claude Opus 5.5 (0.270). 25 of the 38 scores are below 0.302.
- **Why below:** every wrong answer is a word Gemma 4 31B wrote there, and the real word is one Gemma gave a median chance of one in 7 million. A model that expects what Gemma expects ranks the real word under them.
- **Ranked first:** a model puts the real word first on 14% of the questions on average, from 3% (GPT-5.4 mini) to 32% (GPT-6 Astra). A random ranking does on 10.5%.
- **A word the post has already used is easier.** 44 questions ask one. The models average 0.436 on them, and 36 of the 38 beat a random ranking. On the other 385 they average 0.264, and 10 do.

**The control: the questions without the text**

- **Without the text** the 38 models score 0.113 to 0.262 on the control's 88 questions, and 0.153 on average: half of a random ranking's 0.302, and not far above the 0.106 that ranking the real word last every time gets on these 88. The real word is the least ordinary candidate, and they rank ordinary words first. Eight models never rank it first.
- **With the text** the same 88 questions average 0.262. 37 of the 38 models score higher than without, by up to 0.263 (GPT-6 Astra). Gemini 3.5 Flash-Lite scores 0.013 lower.
- **A model's score without the text doesn't predict its score with it:** their rank correlation is -0.27. GPT-6 Astra, first in the ranking, is last without the text (0.113).
- **No model plays the giveaway.** A player that never reads the post, and ranks the most unusual-looking candidate first, would score 0.664 on the 429 questions: above every model. Unusual is how rare a candidate's tokens are in Everything is Tokens' baseline, a count of WikiText-103's tokens. One that ranks the longest first would score 0.481.
- **Precision:** a model's score on 88 questions is good to about 0.03 either way.

**November's models and the posts**

Six models were released in November and take part on their labs' training cutoffs. A model whose cutoff was wrong could have read only the posts published before its release, and would score higher on those than on the later ones. The 32 models released before November give the same split with no leak possible.

| Model | Released | Posts before | Score on them | On the later posts | Difference | The 32 earlier models' difference |
|---|---|---:|---:|---:|---:|---:|
| Claude Fable 5.2 | 2026-11-09 | 4 | 0.251 | 0.365 | -0.114 | -0.030 ± 0.028 |
| Gemini 4 Carbon | 2026-11-10 | 5 | 0.323 | 0.384 | -0.061 | -0.033 ± 0.026 |
| Gemini 4 Hydrogen | 2026-11-12 | 7 | 0.278 | 0.303 | -0.024 | +0.012 ± 0.025 |
| GPT-6.2 Astra | 2026-11-17 | 10 | 0.409 | 0.422 | -0.013 | +0.038 ± 0.029 |
| GPT-6.2 Sol | 2026-11-17 | 10 | 0.338 | 0.319 | +0.019 | +0.038 ± 0.029 |
| Gemini 4 Neon | 2026-11-18 | 11 | 0.371 | 0.383 | -0.012 | +0.021 ± 0.029 |

- **None scores higher on the posts it could have read** than the earlier models do: each of the six differences is below the earlier models' mean.
- **Claude Fable 5.2's is the lowest of all 33:** the opposite of a leak, on four posts.
- **What the check can't see:** a leak too small to move a score on 4 to 11 posts.

**Against other measures**

Rank correlations (Spearman) with the score:

| Measure | Models | Correlation |
|---|---:|---:|
| OpenAI's published pretraining loss | 8 | 0.95 |
| Anthropic's published pretraining loss | 8 | 0.36 |
| Anpaure's AUC | 38 | 0.83 |
| The first run's score | 32 | 0.83 |

- **OpenAI's losses** are per token on its own code, from [Perplexity and Intelligence](https://openai.com/index/perplexity-and-intelligence/): GPT-6.2 Astra, GPT-6 Astra, GPT-5.6 Sol, GPT-5.5, 5.4, 5.2, 5 and o3. This ranking swaps two neighbouring pairs: GPT-6 Astra over GPT-6.2 Astra, and o3 over GPT-5. o3's loss is read from the copy of OpenAI's chart in Anthropic's post below, where it shares a point with GPT-4.1.
- **Anthropic's losses** are on its own code, read from the labels of a chart in [Measuring Model Capabilities for Pacing the Frontier](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier): Fable 5.2, Opus 5.5, Fable 5.1, Fable 5, Opus 5, 4.8, 4.7 and 4.6, from 0.237 to 0.264. This ranking agrees on the first, Fable 5.2, and the last, Opus 4.6. The six between sit within two could-swap gaps of each other here (0.266 to 0.321), in another order: Opus 4.7 is second of the eight here and seventh on Anthropic's.
- **Eight models are weak evidence:** by luck alone a correlation reaches 0.36 one time in five, and 0.95 one time in 1,750.
- **Anpaure's index** has the same 38 models rank a real continuation, six words of prose or a line of code, against seven that Mistral Small 24B sampled, at 954 places in other documents of November 2026.
- **Anpaure's AUC against the same losses:** it orders OpenAI's eight models exactly as their losses do (1.00) and Anthropic's eight nearly so (0.90), where this score reaches 0.95 and 0.36. Anthropic published its losses after that index was frozen.
- **The first run** (2026-12-08) asked 32 of these models each post's ten widest-gap words, the ones where the better half of the open models beats the worse half by the most, and scored them pairwise. Every model beat a random ranking. Its answers are in `outputs/widest-gap-answers/` and its ranking at commit `ff8dd3d`. GPT-6 Astra is first in both. Claude Opus 5.5 was second of the 32 there and is fourteenth of them here, and Gemini 3.6 Flash was fifteenth and is fifth.
- **The two designs on the same 32 models,** both scored by MRR: each tells 74% of the 496 pairs of models apart, this one with twice the questions. The first agreed more with Anpaure's AUC (0.94 against 0.78) and with Anthropic's losses (0.68 against 0.04, on seven models), and less with OpenAI's (0.75 against 0.96, on seven).

**Reasoning**

- **Fourteen models can't go below a low reasoning setting:** the three "their least" rows of [step 5](#5-answers)'s table. They average 0.335. The other 24, sent no reasoning or a `minimal` setting, average 0.250. The eight highest scores are all from the fourteen.
- **They are also their labs' newest models,** so the run can't tell reasoning from the model: the score's rank correlation with release date is 0.55.
- **The tokens a model writes follow its score only loosely:** their rank correlation is 0.30. Five of the fourteen write far more than an answer takes: Gemini 4 Neon 770 tokens an answer (5th in the ranking), o3 629 (33rd), Gemini 4 Hydrogen 601 (15th), Gemini 3.1 Pro 334 (16th) and Gemini 3.8 Flash 180 (4th). The other nine write 37 to 110, and the other 24 models 33 to 69.

**Which measure is the score**

Each measure of [step 6](#6-score), on the 38 models and 429 questions, with documents as the unit:

| Measure | Could-swap gap | Best to worst, in gaps | Pairs of models told apart | Half against half | With Anpaure's AUC |
|---|---:|---:|---:|---:|---:|
| `first` | 0.035 | 8.1 | 73% | 0.93 | 0.82 |
| `mrr` | 0.028 | 9.8 | 77% | 0.95 | 0.83 |
| `pairwise` | 0.031 | 10.4 | 79% | 0.95 | 0.78 |
| `log2_place` | 0.104 | 10.1 | 79% | 0.95 | 0.80 |

- **Could-swap gap:** as in step 6, in the measure's own units. **Best to worst** is the distance from the top model to the bottom one, in those gaps. `log2_place` is better when lower, so its correlation with Anpaure's AUC has its sign turned.
- **Pairs told apart:** of the 703 pairs of models, the share whose difference is at least twice its standard error.
- **Half against half:** the posts split in two at random, 2,000 times: the rank correlation between the models' scores on one half and on the other.
- **MRR is the headline** (Zach, 2026-12-08). It agrees best with Anpaure's AUC and repeats nearly as well as pairwise (0.947 against 0.950), which tells a few more pairs apart.
- **The labs' losses barely choose between the measures:** all four give 0.95 on OpenAI's. On Anthropic's, pairwise gives 0.55 and the others 0.36.
- **The measures rank the models nearly alike:** any two of them correlate 0.919 or more.

## Why these choices

<!-- why:start. The evidence for each parameter. The design pilot's table is between the pilot-table
markers: replace it there. -->

Zach chose the words, who writes the candidates, the score and which models take part (2026-12-07 and 2026-12-08). The other parameters are Claude's, from a design pilot (2026-12-07) that asked closed models, through their APIs, questions built on the same 22 posts in each of these ways:

- **Words:** a post's ten with the widest gap between better and worse open models, its ten hardest, or twenty at random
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

The pilot asked the hardest words with one-word candidates of Haiku alone, which scored 0.210 where a random ranking gets 0.5. Hardest words, one-word candidates and MRR together are tested only by this run.

**Which words**

- **Each post's hardest twenty** (Zach, 2026-12-08: "Let's use the hardest 20 words. Models that rank below chance is an interesting feature not a bug").
- **What the pilot said of them:** on a post's hardest words the real word is one no model expects, the best open model included. With the text, Haiku and Sonnet ranked it below most of the candidates (0.383 and 0.410, the third row). The run agrees: 25 of the 38 models score below a random ranking ([Results](#results)).
- **What they cost:** on the 32 models both runs asked, twenty hardest words a post tell as many pairs of models apart as ten widest-gap words did, and agree less with Anpaure's index ([Results](#results)).
- **Twenty a post** (Zach, 2026-12-08). A post's twentieth hardest word is nearly as hard as its tenth: 21.1 bits against 23.7.
- **Links and handles left out** (Zach, 2026-12-07): [step 2](#2-picked-words) says why.

**Which candidates**

- **Written by a model, one model for every post** (Zach, 2026-12-07): the month's best at predicting these documents.
- **One word.** In the pilot, longer candidates told the three models apart less well on widest-gap words (the second row against the first), and the rows on random words are mixed. They took three times the output, and gave more away without the text: Haiku scored 0.611 on six-word candidates it was shown alone, against 0.626 with the text.
- **Temperature 1, no top-p or top-k:** the samples are draws from the model's own distribution, so a word comes up as often as the model expects it.
- **32 samples:** at 391 of the 440 picked words they hold nine or more different other words.
- **24 tokens:** what the pilot's longest candidates took. A first word needs far fewer, but November's samples are drawn and paid for, and the settings are part of their cache key.
- **4,000 tokens of text before the word:** what the open models read when they are sampled, on the scoring stack. The closed models read all of it.
- **Nine others, and at least three:** ten candidates where the samples hold them, and no question where a model could hardly be wrong. 38 of the 429 questions show fewer than ten, so every measure uses each question's own count.

**What the candidates give away without the text**

- **The real word is the odd one out:** a player that ranked the oddest candidate first would beat every model without reading ([Results](#results)).
- **So the control** asks every model a fifth of the questions without the text: a model that scores well there is reading the candidates, not the document. None does.

**How a model is asked**

- **All the text before the word.** No cut-off to choose, and with a prompt cache it is cheap: the run cost $152 where the same tokens uncached would cost $457.
- **The least reasoning a model allows** (Zach, 2026-12-08): the game asks what a model expects next, as a next-token loss does.
- **The wording** is the pilot's, word for word: it calls a candidate "the text that comes next", since a candidate keeps its punctuation.

**The headline score**

- **MRR** (Zach, 2026-12-08: "I think let's use MRR"). [Results](#results) has each measure's repeatability on this run.
- **Every measure can be made again** from `ranks.csv`.

<!-- why:end -->

## Open

1. **More documents.** The 22 posts are all of November's. December's will about double the questions. GPT-5 and o3 can't take them: OpenAI retires both on 2026-12-11.
2. **Does reasoning lift the score?** The eight highest scores are from models that can't go below a low reasoning setting, and those are also their labs' newest ([Results](#results)). A test: ask models that take both settings each way, such as GPT-6.1 Terra at `none` and at `low`.
3. **One candidate family.** Every wrong answer is Gemma 4 31B's, a Google model, so the score could mix prediction with how a model takes Gemma's words. Against Anpaure's index, whose samples are Mistral's, Anthropic's thirteen models sit 0.023 below the line through all 38 (standard error 0.011), Google's nine 0.018 above (0.012) and OpenAI's sixteen 0.009 above (0.009): the labs differ a little (p = 0.03). Candidates from two or three families would test it.
4. **Anthropic's published losses.** This ranking barely agrees with Anthropic's order of its eight models, and the first run's widest-gap words agreed more ([Results](#results)). Six of the eight sit within two could-swap gaps of each other here, so more questions could settle it.
5. **Gemini's explicit cache.** Gemini's nine models read 19% of their input from the cache and cost $48.66 of the run's $152.45. Read at Claude's 88%, at each model's cached price, the same tokens would cost about $17, before what Google charges to store a cache.
6. **More words a post.** Halving each post's questions widens the could-swap gap 1.37 times, so forty a post would narrow it by about a quarter, from 0.028 to about 0.021. Twice the questions cost less than twice as much where the prompt cache works, since a post is written to it once: the first run's 32 models cost 1.6 times as much on this run's 429 questions as on its 205 (Claude's 1.45 times, GPT's 1.73, Gemini's 1.97).
7. **The giveaway.** A model that learned to rank the oddest candidate first would score about 0.66 without reading. The control would show it: that model would score high without the text.
8. **A bridge to cross-entropy.** Open chat models could take the same test, to place closed models on Everything is Tokens' scale.
