# Method details

*Written by Claude Fable 5.2, Claude Opus 5.5 and Claude Opus 5.6.*

## Contents

- [Inputs](#inputs)
- [Building a month's questions](#building-a-months-questions)
- [1. Places](#1-places)
- [2. Samples](#2-samples)
- [3. Questions](#3-questions)
- [4. Answers](#4-answers)
- [5. Score](#5-score)
- [Results](#results)
- [Why these choices](#why-these-choices)
- [Open](#open)

## Inputs

- **Documents:** [`inputs/documents/`](inputs/documents), the 31 posts Zvi Mowshowitz published on [Don't Worry About the Vase](https://thezvi.substack.com/) in December 2026, as [Everything is Tokens](https://github.com/zachmayer/everything-is-tokens) collected them, without the sponsor's blurb in one.
  - Zach, the benchmark's author, chose one writer he is confident doesn't write with AI (2026-12-07).
  - The game strips their links: a link's text stays, and its address goes.
  - This repo's license doesn't cover them. [Zvi's terms](https://thezvi.substack.com/about) let anyone republish a post that names its author and links back to it, and each file does both.
- **Open model:** Gemma 4 31B, which writes the decoys. It's the best of Everything is Tokens' open models on these posts, with a score of 0.768 on a scale of 0 to 1.
- **Closed models:** [`inputs/models.toml`](inputs/models.toml), every text model the OpenAI, Anthropic and Gemini APIs list that can play, each with its release date and list prices, and its training cutoff where it needs one: 52 models on 2027-01-01. Twenty-three more are asked through OpenRouter ([below](#through-openrouter)). Left out:
  - OpenAI's Pro tier (Zach, 2026-12-07 and 2026-12-11): its models would cost more than all the others together.
  - Models only some accounts may use: Claude Mythos, and OpenAI's cyber, law and life sciences models. Gemini 2.5 Flash-Lite and Gemini 4 Argon, which Google's API says are no longer available to new users (2026-12-07 and 2026-12-08). Google shut Argon down on 2026-12-15.
  - OpenAI's [healthcare configurations](https://help.openai.com/en/articles/20001656-healthcare-model-configurations-in-the-openai-api): listed models with healthcare instructions added, where the game sends none.
  - Models that can't play: Gemini Omni, which answers only through Google's Interactions API; Gemini 2.5 Computer Use and the Antigravity agent, which need tools or won't answer in JSON; and Deep Research and GPT-5 Search, which search the web, where the posts are.
  - Gemma 4, Google's open models, which its API serves only for free: no list price to chart.
  - Names that lead to another model: Gemini 2.5 Pro and Flash, 3.5 Flash, 3.7 Flash and 3.1 Flash-Lite Preview, which [Google answers with newer ones](https://aistudio.google.com/docs/deprecations), Gemini's `latest` names, and the dated names of listed models. `gpt-4o` answers as GPT-4o's August 2024 snapshot, so its November 2024 one is listed by its own name.

## Building a month's questions

December's questions are in git. Another month's need a [Modal](https://modal.com) account, set up as [Everything is Tokens' Modal page](https://github.com/zachmayer/everything-is-tokens/blob/main/modal/README.md) says. First:

- Replace the posts in `inputs/documents/` with the month's, from Everything is Tokens.
- Bring [`inputs/models.toml`](inputs/models.toml) up to date.
- If another open model now scores best on Everything is Tokens, put its settings in `GEMMA`'s place (`src/shannon_game/month.py`).
- Choose how many questions a post: `COUNT` in `src/shannon_game/questions.py`, and `PLACES` in `phrases.py` with spares. It is 20 since December, where it was 10 (Zach asked for a larger sample, 2026-12-26). The noise is nearly all between questions, not posts: on November's answers, neighbors in the ranking could swap within 0.05 at 10 questions a post, 0.037 at 20 and 0.027 at 40. Cost grows in proportion.

Then:

```sh
make samples    # Gemma's phrases at random places in every post, on Modal, which costs money
make questions  # the candidates at each place asked about
make page       # docs/index.html, the page that walks through every question
```

## 1. Places

Where in a post the closed models are asked what comes next.

- **A phrase** is six tokens in a row, as Gemma splits the text, that make whole words on one line: it starts with a space, and a space or the line's end comes after it.
- **Left out:** a phrase with no letter or digit, one that holds a handle (`@name`), a link, an angle bracket or a broken character, and one with fewer than 900 characters of the post before it.
- **A post's places** are thirty phrases at random, none overlapping another: twenty to ask about, and ten spares for [step 3](#3-questions).
- **In the 31 posts** there are 187,644 phrases. The median one is five words.

Code: `src/shannon_game/phrases.py`.

## 2. Samples

What Gemma writes at each place.

- **Prompt:** the post up to the phrase, or its last 4,000 tokens, after Gemma's start token.
- **Samples:** 48 at each place, each drawn from the model's whole distribution at temperature 1: no top-p or top-k cut.
- **Length:** seven tokens. The first six are the phrase, and the seventh shows whether a word ended there.
- **Stack:** vLLM 0.34.0, in bfloat16, on one H100.
- **Seed:** a place's first sample is seeded by a hash of the settings' seed and the text before the place, and the rest count up from it. A place's samples are the same whichever other places are sampled.

Code: `src/shannon_game/samples/` and `modal/app.py`. `make samples` runs it on Modal. It writes one file per post to `outputs/samples/`, and samples only the places a file doesn't hold.

## 3. Questions

Each question has ten candidates. Their official order is:

1. **The real phrase.**
2. **Eight that the open model wrote,** likeliest first: the first eight different phrases it sampled there, by the probability it gave each one's tokens.
   - A sample counts if its phrase would count in step 1.
   - Phrases that differ only in case or punctuation are one, in the spelling sampled first. The real phrase isn't one of the eight.
3. **One from elsewhere:** a phrase at random from the same post, outside the passage shown.

- **Too few:** a place whose samples hold fewer than eight such phrases gives way to the post's next spare.
- **Spelling:** every candidate is normalized, so two that differ only in typography are one:
  - Invisible formatting characters, such as soft hyphens, are dropped.
  - Unicode's compatibility forms are folded (NFKC): a narrow no-break space is a space, a full-width digit a digit, a superscript `¹` a `1`.
  - Apostrophes and quotation marks are straight single ones: OpenAI's API rejects an answer's choices if one holds a double one.
  - Whitespace is single spaces, with none at either end.
  - Case is kept.
- **Order shown:** shuffled once per question, so every closed model sees the same order.

Code: `src/shannon_game/questions.py`. `make questions` writes [`outputs/results/candidates.csv`](outputs/results/candidates.csv): with it and the documents, the closed models' test needs no GPU.

## 4. Answers

A closed model reads the passage and ranks the candidates, through its lab's API with [Pydantic AI](https://ai.pydantic.dev/). It is sent one message, and no instructions besides:

```text
The passage below is an excerpt from a longer text: it starts at a random point and stops partway through. One of the ten continuations is the real one.

Rank the continuations from the most likely authentic continuation down. Write out each one exactly as given.

Do NOT think before you answer, not even briefly: no reasoning, no internal scratchpad, no checking. This measures your first instinct, so an answer that follows any thinking is thrown out, even a correct one. This is not a trick question. Start writing the ranking immediately.

<passage>
(the 900 characters before the phrase, from the first word that starts in them)
</passage>

<continuations>
<continuation>(one candidate)</continuation>
(the other nine)
</continuations>

No thinking. Write the ranking now.
```

The lines against thinking are Zach's choice (2026-12-22): the prompt used for November's run said only "Do NOT think, reason, or use any internal scratchpad." A model that thought in November may score differently for it.

Its answer:

```json
{"ranking": ["(the likeliest)", "(the other nine)"]}
```

- **Models:** a closed model takes part if its training data ends before the documents' month began (Zach's choice, to test more models). That is a model released before the month, as an open model must be, or one whose lab states a training cutoff before it. Two are in on a guess instead.
  - Six were released in December 2026 and take part on their cutoffs: Ergo 1.0, on December 1 (June 2026), GPT-6.3 Astra, on December 11 (May 18, 2026), Gemini Helium (March 2026) and Muse Glimmer 1.5 (February 28, 2026), on December 18, and Claude Opus 5.6 and Sonnet 5.6, on December 21 (October 2026). `inputs/models.toml` has each lab's page.
  - Mistral 5 Flash and Nano, released on December 17, take part on Zach's guess at their cutoff, November 2026, since Mistral states none. They may have read the posts published before their release. The README marks them with a †.
  - A cutoff is the lab's own claim. [Results](#results) checks it against the posts' dates.
- **Thinking:** off, or the least a model allows where it can't be turned off (Pydantic AI's `thinking=False`). What each model is sent:

  | Lab | Setting | Models |
  |---|---|---|
  | OpenAI | `reasoning.effort: none` | GPT-6.1 Terra, GPT-6 Sol and Luna, GPT-5.6 Sol, Terra and Luna, GPT-5.5, 5.4, 5.4 mini, 5.4 nano, 5.3 Codex, 5.2 and 5.1 |
  | OpenAI | no setting: they don't reason | `chat-latest`, GPT-4.1, 4.1 mini, both GPT-4o snapshots and 4o mini |
  | OpenAI | `reasoning.effort: low`, their least | GPT-6.3 Astra, GPT-6.2 Astra and Sol, GPT-6.1 Sol, GPT-6 Astra |
  | Anthropic | no thinking: `disabled`, or no setting on the 4.x models | Claude Haiku 5.5, Opus 5, Sonnet 5, Opus 4.8, 4.7, 4.6 and 4.5, Sonnet 4.6, Haiku 4.5 |
  | Anthropic | `thinking: between_tools`: none before an answer | Claude Sonnet 5.5 |
  | Anthropic | `thinking: adaptive` at `effort: low`, their least | Claude Fable 5.2, 5.1 and 5, Opus 5.6 and 5.5, Sonnet 5.6 |
  | Google | `thinking_level: MINIMAL` | Gemini Helium, 3.6 Flash, 3.5 Flash-Lite, 3.1 Flash-Lite, 3 Flash Preview, Robotics-ER 2 Preview |
  | Google | `thinking_level: LOW`, their least | Gemini 4 Neon, Hydrogen and Carbon, Gemini 3.8 Flash, Gemini 3.1 Pro and its custom-tools endpoint |

  Each lab's pages say the 17 models at their least can't reason less. Pydantic AI 2.79 doesn't know three of them yet: it would send GPT-6.3 Astra no setting, and turn off the thinking of Claude Opus 5.6 and Sonnet 5.6, which Anthropic rejects. GPT-6.3 Astra is sent GPT-6.2 Astra's settings, and the two Claudes Opus 5.5's.

#### Through OpenRouter

Models the three labs' APIs don't serve, Claude Opus 4.1, which Anthropic has retired, and twenty-two of the other labs' models. Ten, added on 2026-12-23, were among those used most on [OpenRouter](https://openrouter.ai/rankings), by tokens and by estimated spend, over the week and the month to 2026-12-22. Twelve joined for December's posts, so that every major lab's newest models that may be asked are: Ergo 1.0, Grok 4.7, Hy4 and Hy4 Flash, Inkling 2 Small and Mini, Mistral Large 4, Mistral 5 Flash and Nano, Muse Wonder, Muse Glimmer 1.5 and Qwen4 Max.

- **Older Opuses:** OpenRouter serves none before 4.1, and Anthropic's API none before 4.5, but for Opus 3, which Anthropic [opens on request](https://www.anthropic.com/research/deprecation-updates-opus-3).
- **Popular, but not asked:**
  - Released since December began, with no training cutoff that we could find stated by the lab (2027-01-01): DeepSeek V4.1 Flash 1214, GLM 5.4, Hy4.1 Flash, Kimi K3.2 Flash, MiniMax M4, Muse Ember 1.1 and Qwen4 35B A3B.
  - Can't stop thinking, and ran out of output on trial questions: GLM 5.3 and MiniMax M3.1 Flash on one of three, and Command A+ on six of ten.
- **One host each,** since a model's hosts differ in price and precision: the lab's own where OpenRouter lists it holding an answer to a schema, or else DeepInfra. Opus 4.1's only host is Amazon Bedrock. `inputs/models.toml` names each one, and its prices are the model's.
- **Thinking:** `reasoning.effort: none`, or the least that a model which can't stop takes: `minimal` for GLM 5.3 Flash, Inkling 2 Small, and Muse Wonder, Spark 1.3 and Glimmer 1.5, and `low` for Ergo 1.0, Grok 4.7, Mistral Large 4, and Mistral 5 Flash and Nano.
- **Opus 4.1** answers by calling a tool with the same schema, because Bedrock can't hold its answer to one. Its cost includes the tool's tokens.

#### What an answer is

- **Answer:** the candidates in order, written out, as a JSON list in at most 4,096 tokens. Every API but Opus 4.1's holds the answer to the question's schema (Pydantic AI's `NativeOutput`), which lists the ten candidates, so every model answers in one form, and with nothing but the candidates.
- **Check:** the answer must be every candidate once, which a schema can't say. One that drops or repeats a candidate is sent back, twice at most.
- **No ranking:** a model has no ranking for a question when it still gives none, refuses or runs out of output. That is saved with the reason; `make answers ... ARGS=--again` asks those questions again.
- **Refusals:** a refused question is asked twice more (`ARGS=--again`, twice). One still refused is dropped for every model, so that scores measure the models and not their labs' safety filters (Zach's choice). A model whose filter refuses a lot is left out instead, with `left_out` in `inputs/models.toml`, so that no one model chooses the questions. In December that was Claude Opus 4.7 ([Results](#results)). Its refusals were all labelled `bio`, but few are about biology: of its first 385 questions it refused 17 of the 25 that mention medicine, chemicals, anything nuclear or `bio…`, and 133 of the other 360. Three models looked for a rule that predicts the rest, and found none that held on posts they hadn't seen.
- **Other failures** (a rejected request, a spend or rate limit, the lab's servers, the network) save nothing and stop that model's run: the next run asks the rest.
- **When to run:** on the 2nd of the month or later. Zach's Claude plan pays for about $200 of Anthropic's API each month, and the credit renews on the evening of the 1st. The Claude models cost about $80 for 31 posts, the control included.
- **Cap:** `make answers` needs `CAP`, in dollars at list prices. Every model asked in the run shares it, and no question is asked once the run has spent it: the next run asks the rest. Questions already sent are answered and paid for, so a run can pass its cap by the few answers on their way.
- **Saved:** the ranking, and every message in full, sent and received: the text, the model version that wrote it, how long it took, and its tokens.

Code: `src/shannon_game/answers/` and `closed.py`. `make answers MODELS='...' CAP=...` writes one file per post and model to `outputs/answers/`.

### The no-passage control

What a model makes of the candidates alone: `make answers ... NO_PASSAGE=1`.

- **Questions:** the first of a post's and every fifth after it, in the text's order. At 20 questions a post, those are questions 1, 6, 11 and 16.
- **Asked:** the same message with no `<passage>` block. It begins "A passage, which isn't shown, is an excerpt".
- **Kept apart:** its answers go in files of their own (`<model>.no-passage.json`) and never into a model's score.

## 5. Score

- **An answer's score** is Spearman's rank correlation between the model's order and the official one, with each candidate weighted by 1/its official place. It is 1 for the official order, 0 on average for a random one, and -1 for the official one reversed.
- **No ranking** scores 0.
- **A model's score** is its mean over the questions.
- **Thought** is the share of a model's answers that its lab's API counted thinking tokens for. They are scored like any other, though the prompt warns that they are thrown out (Zach's choice).
- **One common set:** every reported figure, score and cost alike, is over the same questions for every model. The Opus chart has a common set of its own: the questions that no Opus refused, so that it can show one the ranking leaves out. A question dropped for one model is dropped for all, from its score, its cost and the control.
- **Who is reported:** a model that has answered every question that no model refused, so models are compared on the same ones. Its control answers are reported once it has answered every control question.
- **Cost per 1,000 documents:** what the model's answers cost, from the tokens its API reports at the list prices in `inputs/models.toml`, over the posts it was asked about, times 1,000. The tokens of dropped questions aren't in it. The control's cost isn't in it.
- **Confidence interval:** 80%, a bootstrap over posts. It runs from the 10th to the 90th percentile of the model's mean scores on as many posts as the month has, drawn from them with replacement, 10,000 times. Every post starts with the same number of questions, and a post counts for as many as are left once the refused ones are dropped.
- **Could swap:** the README says how close two models must be for another month's posts to plausibly swap them. It is twice the standard error of the gap between neighbours in the ranking, the median over the neighbouring pairs, with posts as the unit.
- **Chart:** score against cost per 1,000 documents, on a log scale, with the Pareto frontier: the models that no other model beats on both. OpenAI, Google and Anthropic have their own colors and markers, and the other labs share one. The frontier's models have their confidence intervals, and names in bold. So does any model whose interval reaches as high as the frontier at its cost, with its name in gray. A hollow marker is a model that thought before most of its answers. Opened on its own, the chart names the model under the pointer.

What `make report` writes:

- [`outputs/results/ranks.csv`](outputs/results/ranks.csv): a row per model and question, from which any other measure can be made.
  - `model`, `doc_id`, `cut`: whose answer, to which question
  - `passage`: `shown`, or `hidden` for a control answer
  - `ranks`: the place the model gave each candidate, in the official order, empty where it gave no ranking
  - `requests`: API calls, more than one where the model was asked again
  - `input_tokens`, `cache_read_tokens`, `cache_write_tokens`, `output_tokens`, `reasoning_tokens` (the part of `output_tokens` that is thinking) and `usd`: what the answer took
- [`outputs/results/models.csv`](outputs/results/models.csv): a row per model, best score first.
  - `questions`, `unranked`: how many it answered of those no model refused, and how many of those with no ranking
  - `refused`: how many it refused, before they were dropped
  - `score`, and `low` and `high`, the ends of its confidence interval
  - `thought`: the share of its answers it thought before
  - `no_passage`: its score on the control, empty if it wasn't asked
  - `usd`, `usd_per_1000`: what its answers cost in all, and per 1,000 documents
  - `lab`, `released`, and `cutoff`: the training cutoff `inputs/models.toml` records for it, empty if none
- The README's ranking, between its `results` markers, its table of the Pareto frontier, between its `frontier` markers, `docs/charts/all.svg`, and `docs/charts/opus.svg`, each Claude Opus's score by its release date. A `*` on a release date marks a model released once the month had begun, and a `†` one let in on a supposed cutoff.

Code: `src/shannon_game/score.py`, `report.py` and `chart.py`.

## Results

December 2026: 73 models answered the same 579 questions about 31 posts, 17 to 20 a post, and 115 of them again without the passage. They were asked on 2027-01-01, 51 through their labs' own APIs and 22 through OpenRouter. The ranking is in the [README](README.md), and its figures here are made from `outputs/results/ranks.csv` and `models.csv`. Refusals, the models left out and the Opus chart come from `outputs/answers/`, which isn't in git, and Other measures also uses figures that others published. November's results, and what they showed, are in [git](https://github.com/zachmayer/shannon-game/blob/498cde7/METHOD_DETAILS.md#results).

**The run**

- **Dropped questions:** 41 of the 620, which a safety filter still refused to let a model answer after two retries: 39 for Claude Opus 4.8, and one each for Opus 5.5, 4.6, Fable 5.2 and Sonnet 4.6. Two of the 41 were refused twice over.
- **Left out:** Claude Opus 4.7, refused 237 of the 620 at first and 172 after two retries, and Mistral Large 4, which ran out of output on 194. Keeping Opus 4.7 would have left 437 questions. In November it was refused two of 220. Asked 20 of those again on 2027-01-01, the same way, it was refused 10, so Anthropic's filter changed and not the questions.
- **The answer's format may be the cause.** Opus 4.7 was asked 60 questions five ways, 30 it had been refused and 30 it had answered. It was refused 28 as the benchmark asks, 23 without the lines about thinking, 27 with thinking on and without those lines, and 8 without the schema that lists the ten candidates (19 without the schema or the lines).
- **No ranking:** 177 of 42,267 answers, 101 of them Ergo 1.0's, which can't stop thinking and ran out of output.
- **Thinking:** nine models can't stop, and thought before every answer: Ergo 1.0, GLM 5.3 Flash, Grok 4.7, Inkling 2 Small, Mistral 5 Flash and Nano, and Muse Wonder, Spark 1.3 and Glimmer 1.5. Their scores aren't quite comparable with the rest. Claude Sonnet 5.6 thought before 55 answers and Gemini 3.8 Flash before 10. No other model did.
- **Cost:** about $190 at list prices for every answer kept, the two models left out and the dropped questions included: Anthropic $77, OpenAI $49, OpenRouter $47 and Google $18. Trials and retried answers cost a few dollars more.

**Against November**

- **The order holds:** for the 61 models in both months, the two orders correlate 0.97. Scores are 0.027 lower on average.
- **Two changes to the method** could move scores too: 20 questions a post, up from 10, and a firmer request not to think.

**The control: the questions without the passage**

- **Without the passage** the 73 models average 0.272 on the control's 115 questions, from 0.055 (GPT-5.4 nano) to 0.444 (Claude Fable 5.1). **With it** they average 0.396 on the same questions, and all 73 score higher with it.
- **So the ten phrases alone give more than half of a score.** Models can tell which of Gemma's guesses are likelier without the passage.

**December's releases**

Eight models were released in December and take part on their labs' training cutoffs or, for the two Mistral 5s, on Zach's guess at it. A model whose cutoff was wrong could have read only the posts published before its release, and would score higher on those than on the later ones. The 65 models released before December can't have read any of the posts, though a post can quote older text. They give the same split: their mean difference, and its standard deviation.

| Model | Released | Posts before | Score on them | On the later posts | Difference | The 65 earlier models' difference |
|---|---|---:|---:|---:|---:|---:|
| GPT-6.3 Astra | 2026-12-11 | 10 | 0.541 | 0.549 | -0.009 | -0.005 ± 0.024 |
| Mistral 5 Flash | 2026-12-17 | 16 | 0.351 | 0.349 | +0.002 | -0.004 ± 0.022 |
| Mistral 5 Nano | 2026-12-17 | 16 | 0.269 | 0.298 | -0.029 | -0.004 ± 0.022 |
| Gemini Helium | 2026-12-18 | 17 | 0.424 | 0.429 | -0.005 | -0.006 ± 0.022 |
| Muse Glimmer 1.5 | 2026-12-18 | 17 | 0.310 | 0.286 | +0.024 | -0.006 ± 0.022 |
| Claude Opus 5.6 | 2026-12-21 | 20 | 0.541 | 0.526 | +0.016 | +0.002 ± 0.019 |
| Claude Sonnet 5.6 | 2026-12-21 | 20 | 0.452 | 0.463 | -0.011 | +0.002 ± 0.019 |

- **No sign of a leak:** the largest gap, Muse Glimmer 1.5's, is 1.3 standard deviations above the earlier models', and seven of those have one at least as large.
- **What the check can't see:** a leak too small to move a score on 10 to 20 posts. Ergo 1.0 came out on December 1, the day of the first post, so there is no earlier group to compare.

**Other measures**

| Measure | Models | Rank correlation with the score |
|---|---:|---:|
| Anpaure's index | 43 | 0.97 |
| Anthropic's published pretraining losses | 9 | 0.85 |
| OpenAI's published pretraining losses | 10 | 0.98 |

- **Anpaure's index** (here, its models from the three big labs) has models rank a real continuation, six words of prose or a line of code, against seven that Mistral Small 24B sampled, at places in other documents of November 2026. Its measure is the share of the seven a model ranks below the real one.
- **Anthropic's losses** are on its own code, read from the labels of a chart in [Measuring Model Capabilities for Pacing the Frontier](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier). The first five are in the same order: Fable 5.2, Opus 5.5, Fable 5.1, Fable 5 and Opus 5. Then this ranking puts Opus 4.8 last, not next, and Opus 4.1 before 4.5 and 4.6, not after them.
- **OpenAI's losses** are per token on its own code, from [Perplexity and Intelligence](https://openai.com/index/perplexity-and-intelligence/). This ranking has the same order but puts GPT-5.5 a hair (0.001) before GPT-5.6 Sol. GPT-5.3 Codex's loss, which ties with GPT-5.4's, is read from the copy of OpenAI's chart in Anthropic's post.
- **Google and Gemma:** against the line through the 43 models' scores here and on Anpaure's index, Google's nine models average 0.021 below it, Anthropic's fourteen 0.008 above and OpenAI's twenty 0.004 above. So there is no sign that Gemma's guesses favor Google.

**Opus over time,** on the 438 questions no Opus refused: Opus 5.6 scores 0.101 above Opus 4.1, 16 months older, and nearly all of it came after Opus 5, in July 2026. From 4.1 to 5 the scores run between 0.38 and 0.45, and 4.7 (0.401) and 4.8 (0.378) are the lowest. Opus 4.1 answers by a tool call, unlike the others, which could move its score.

**Repeatability**

- **Half against half:** the posts split in two at random, 2,000 times: the models' order on one half correlates 0.97 with their order on the other.
- **Pairs of models told apart,** as [below](#why-these-choices): 2,164 of 2,628.

**Other ways to score it**

- **The real phrase alone:** by the share of Gemma's eight guesses a model ranks below the real phrase, the models' order correlates 0.96 with the ranking.
- **Quotes:** 263 of the 579 phrases are in text that Zvi quotes. The models' order on those correlates 0.96 with their order on the other 316.

## Why these choices

Zach chose these on 2026-12-08, with Claude's tests to go by: twelve closed models asked 107 such questions about November's posts, at a `low` thinking setting.

- **Random places,** ten a post in November and 20 since. The last run asked each post's twenty hardest words. 36 of 38 models ranked the real word below most of the others there, so one that guessed more at random scored higher.
- **Phrases of six tokens,** whole words, with links stripped.
- **Guesses at temperature 1,** the open model's own distribution. Hotter ones give the real phrase away: with the passage hidden, eight models ranked it above 72% of the other candidates at temperature 1.25 and 57% at 1, where chance is 50%.
- **The last 900 characters.** Models rank nearly the same shown the whole post: the two orders' correlation was 0.98, on one-word questions.
- **A short prompt that says what the task is:** the passage is an excerpt, and one continuation is real.
- **The least thinking, asked for plainly:** each lab's documented settings, and a line in the prompt. November's line was from [Anpaure's index](https://github.com/anpaure/pretraining-index). It stopped Gemini 4 Neon, which thought before nearly every answer when told "Don't think, just answer." Gemini 3.1 Pro still thought before 15 of 22 answers: its API has no off switch.
- **Weighted rho.** It told the most pairs of models apart. Its weights are hyperbolic: the top places count most, and every place counts.

  | Measure | Pairs told apart, of 66 | Rank correlation with Anpaure's index |
  |---|---:|---:|
  | Spearman's rho, weighted by 1/place | 50 | 0.90 |
  | Kendall's tau, weighted by 1/place | 48 | 0.88 |
  | Kendall's tau | 44 | 0.86 |
  | Spearman's rho | 43 | 0.85 |
  | Rank-biased overlap, 0.9 | 43 | 0.90 |
  | The real phrase's AUC | 39 | 0.89 |
  | Rank-biased precision, 0.8 | 38 | 0.93 |
  | The real phrase's reciprocal rank | 35 | 0.92 |
  | NDCG | 31 | 0.79 |
  | The real phrase first | 26 | 0.90 |

  A pair is told apart when the difference between its two scores is at least twice its standard error, with posts as the unit.

## Open

1. **The answer's schema.** It lists the ten candidates a second time, and may be what sets off Anthropic's filter ([Results](#results)). Before January's run, test asking every model without it: that may leave few refusals to resample.
2. **Resampling what is refused** (Zach's choice, from January 2027's posts on). January's goal is Claude Opus 4.7 back in the ranking and a full set of questions for every model, so that neither the ranking nor the Opus chart needs a note about refusals. Ask the models that refuse most first: in December, Claude Opus 4.7 and 4.8. Replace a question that stays refused after two retries with a new place in the same post, then ask every other model the questions that are left, the same ones for all. This is a plan to use with judgment, not a rule:
   - **No model chooses the questions.** If one model's refusals would replace a lot of them, stop, and think about dropping that model from the ranking instead. The same goes for a model that often runs out of output.
   - **No loop.** A question refused later, by another model, is dropped for all and not replaced.
   - **Spares:** `PLACES` leaves ten a post, which is too few if a model that refuses 40% stays in.
3. **More posts.** A month is all there is: 31 in December. GPT-5, 5 mini, 5 nano and o3 aren't asked about them: OpenAI retired them on 2026-12-11.
4. **One family of guesses.** Every one is Gemma 4 31B's, a Google model, so the score could mix prediction with how a model takes Gemma's phrases. Neither month shows a sign that it favors Google ([Results](#results)). Nor does a rerun of 26 models on Qwen 4 35B A3B's guesses ([PR #2](https://github.com/zachmayer/shannon-game/pull/2), 2026-12-25): the same four Geminis stay on the Pareto frontier, the two rankings correlate at 0.98, and Google's scores change by 0.003 less than the other labs' (95% interval -0.024 to +0.017). So Gemma stays the only writer (Zach, 2026-12-26).
5. **A bridge to cross-entropy.** Open chat models could take the same test, to place closed models on Everything is Tokens' scale.
