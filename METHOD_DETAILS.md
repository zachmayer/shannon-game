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
- **Open model:** Gemma 4 31B, which writes the decoys. It's the best of Everything is Tokens' 64 open models on these posts, with a score of 0.774 on a scale of 0 to 1.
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
- **Refusals:** a refused question is asked twice more (`ARGS=--again`, twice). One still refused is dropped for every model, so that scores measure the models and not their labs' safety filters (Zach's choice). On 2027-01-01 Claude Opus 4.7 refused the most by far, then 4.8, always as `bio`. Opus 4.7 refused 17 of the 25 questions that mention medicine, chemicals, anything nuclear or `bio…`, and 133 of the other 360. Three models looked for a rule that predicts the rest, and found none that held on posts they hadn't seen.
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
- **Thought** is the share of a model's answers that its lab's API counted thinking tokens for.
- **One common set:** every reported figure, score and cost alike, is over the same questions for every model. A question dropped for one model is dropped for all, from its score, its cost and the control.
- **Who is reported:** a model that has answered every question that no model refused, so models are compared on the same ones. Its control answers are reported once it has answered every control question.
- **Cost per 1,000 documents:** what the model's answers cost, from the tokens its API reports at the list prices in `inputs/models.toml`, over the posts it was asked about, times 1,000. The tokens of dropped questions aren't in it. The control's cost isn't in it.
- **Confidence interval:** 80%, a bootstrap over posts. It runs from the 10th to the 90th percentile of the model's mean scores on as many posts as the month has, drawn from them with replacement, 10,000 times.
- **Could swap:** the README says how close two models must be for another month's posts to plausibly swap them. It is twice the standard error of the gap between neighbours in the ranking, the median over the neighbouring pairs, with posts as the unit.
- **Chart:** score against cost per 1,000 documents, on a log scale, with the Pareto frontier: the models that no other model beats on both. OpenAI, Google and Anthropic have their own colors and markers, and the other labs share one. The frontier's models have their confidence intervals, and names in bold. So does any model whose interval reaches as high as the frontier at its cost, with its name in gray. Opened on its own, the chart names the model under the pointer.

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
- The README's ranking, between its `results` markers, its table of the Pareto frontier, between its `frontier` markers, `docs/charts/all.svg`, and `docs/charts/opus.svg`, each Claude Opus's score by its release date. A `*` on a release date marks a model released once the month had begun.

Code: `src/shannon_game/score.py`, `report.py` and `chart.py`.

## Results

These figures are for the 55 models asked through their labs' own APIs; the eleven asked through OpenRouter are [at the end](#the-openrouter-models). November 2026: 55 closed models answered the 220 questions, and the control's 44: 48 on 2026-12-08, five on 2026-12-11, and Claude Opus 5.6 and Sonnet 5.6 on 2026-12-22. The ranking is in the [README](README.md), and every figure here is made from `outputs/results/ranks.csv` and `models.csv`.

**The run**

- **Answers:** 12,100. 60 have no ranking:
  - On 45, the model gave no full ranking in three tries: GPT-5 nano on 24, GPT-5.4 nano on 10, GPT-5 mini on six, GPT-4.1 mini and 4o mini on two each, and GPT-5.6 Terra on one.
  - Fifteen are refusals: three by Claude Opus 4.8, two each by Fable 5, Opus 4.7, Sonnet 5.6, Sonnet 5 and Sonnet 4.6, and one each by Opus 5.6 and 4.5.
- **Cost:** $50 at list prices, $6.71 of it the control: Anthropic $26.28, OpenAI $18.61 and Google $5.36. Gemma's guesses cost $0.85 on Modal.
- **Thinking:** o3 thought before 218 of its 220 answers, Gemini 3.1 Pro before 80 and its custom-tools endpoint before 58, Claude Sonnet 5.6 before 57, Gemini 3.8 Flash before 15, and Gemini 4 Carbon and Hydrogen before one each. No other model did.
  - Thinking may have helped Sonnet 5.6: it scores 0.095 above Sonnet 5.5 on the 57 questions it thought before, and 0.023 above it on the other 163.

**The control: the questions without the passage**

- **Without the passage** the 55 models average 0.219 on the control's 44 questions, from -0.029 (Gemini 4 Carbon) to 0.405 (Claude Opus 5.6). **With it** they average 0.378 on the same questions. 52 of the 55 score higher with it: GPT-5 nano scores 0.056 lower, Claude Sonnet 5.5 0.029 lower and GPT-5.4 nano 0.025 lower.
- **So the ten phrases alone give more than half of a score.** Models can tell which of Gemma's guesses are likelier without the passage: they rank the likeliest 4.3 on average, the eighth 6.4, the random phrase 7.3 and the real one 4.9. With it, those are 3.5, 6.5, 9.3 and 4.3.
- **Playing the odd one out loses,** since that is the random phrase. Without the passage, Gemini 4 Carbon ranks it first on 18 of the 44.
- **Precision:** a model's score on 44 questions has a standard error of about 0.06.
- **Length is a hint that models don't take.** Ranking the shortest phrase first, without reading anything, scores about 0.17. But across all 66 models the orders lean neither way (-0.005, where 1 is shortest first), and the models score higher on the 110 questions where length misleads (0.41) than on the 110 where it helps (0.38). With length's share taken out of every order, the first ten models keep their places.

**November's releases**

Seven models were released in November and take part on their labs' training cutoffs. A model whose cutoff was wrong could have read only the posts published before its release, and would score higher on those than on the later ones. The 45 models released before November can't have read any of the posts, though a post can quote older text. They give the same split: their mean difference, and its standard deviation.

| Model | Released | Posts before | Score on them | On the later posts | Difference | The 45 earlier models' difference |
|---|---|---:|---:|---:|---:|---:|
| Claude Fable 5.2 | 2026-11-09 | 4 | 0.631 | 0.556 | +0.075 | +0.051 ± 0.041 |
| Gemini 4 Carbon | 2026-11-10 | 5 | 0.575 | 0.531 | +0.044 | +0.037 ± 0.046 |
| Gemini 4 Hydrogen | 2026-11-12 | 7 | 0.481 | 0.453 | +0.028 | +0.035 ± 0.045 |
| GPT-6.2 Astra | 2026-11-17 | 10 | 0.598 | 0.525 | +0.073 | +0.053 ± 0.038 |
| GPT-6.2 Sol | 2026-11-17 | 10 | 0.509 | 0.470 | +0.038 | +0.053 ± 0.038 |
| Gemini 4 Neon | 2026-11-18 | 11 | 0.571 | 0.491 | +0.080 | +0.050 ± 0.039 |
| `chat-latest` | 2026-11-24 | 15 | 0.497 | 0.465 | +0.033 | +0.008 ± 0.051 |

- **Each of the seven differences is within one standard deviation** of the earlier models'.
- **What the check can't see:** a leak too small to move a score on 4 to 15 posts.
- **GPT-6.3 Astra,** released on December 11, came out after every post, so this check can't test it. It has GPT-6.2 Astra's cutoff and prices, and scores the same, 0.558.
- **Claude Opus 5.6 and Sonnet 5.6,** released on December 21, came out after every post too, and their cutoff, October 2026, is the latest and the nearest to them. If their training ran past that into November, they would do better on the month's early posts than other models do. Neither shows a clear sign of that. On the first seven posts against the rest, Opus 5.6 scores 0.044 higher and Sonnet 5.6 0.098, where the 45 earlier models score 0.035 ± 0.045 higher; four of the 45 have as big a gap as Sonnet 5.6. This can't rule out training on the whole month.

**Other measures**

| Measure | Models | Rank correlation with the score |
|---|---:|---:|
| Anpaure's index | 45 | 0.94 |
| Anthropic's published pretraining losses | 9 | 0.86 |
| OpenAI's published pretraining losses | 12 | 0.90 |

- **Anpaure's index** has 45 of the 55 models rank a real continuation, six words of prose or a line of code, against seven that Mistral Small 24B sampled, at 954 places in other documents of November 2026. Its measure is the share of the seven a model ranks below the real one.
- **Anthropic's losses** are on its own code, read from the labels of a chart in [Measuring Model Capabilities for Pacing the Frontier](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier): Fable 5.2, Opus 5.5, Fable 5.1, Fable 5, Opus 5, 4.8 and 4.7, and then 4.6 and 4.5, which share a point, best first. This ranking has the same order, but puts Opus 4.5 sixth and 4.6 seventh.
- **OpenAI's losses** are per token on its own code, from [Perplexity and Intelligence](https://openai.com/index/perplexity-and-intelligence/): GPT-6.2 Astra, GPT-6 Astra, GPT-5.6 Sol, GPT-5.5, 5.4 and 5.3 Codex (a tie), 5.2, GPT-5 and 5.1 (a tie), o3 and GPT-4.1 (a tie), and GPT-4o, best first. This ranking has the same order but for two: it puts o3 before GPT-5, and GPT-5.2 after GPT-4.1. The losses of o3 and GPT-5.3 Codex are read from the copy of OpenAI's chart in Anthropic's post, where they share points with GPT-4.1 and GPT-5.4.
- **Google and Gemma:** against the line through the 45 models' scores here and on Anpaure's index, Google's nine models average 0.030 below it, Anthropic's fourteen 0.014 above and OpenAI's twenty-two 0.003 above. Gemini 4 Neon and Carbon are within 0.02 of it.

**Repeatability**

- **Half against half:** the posts split in two at random, 2,000 times: the models' order on one half correlates 0.95 with their order on the other.
- **Pairs of models told apart,** as [below](#why-these-choices): 1,121 of 1,485.

**Other ways to score it**

- **The real phrase alone:** by the share of Gemma's eight guesses a model ranks below the real phrase, the models' order correlates 0.97 with the ranking. It agrees about as well with the other measures: 0.93 with Anpaure's index, 1.00 with Anthropic's losses and 0.82 with OpenAI's. A model ranks the real phrase first on 21% of the questions on average, from 10% (GPT-5.2) to 39% (Claude Fable 5.2).
- **Quotes:** 120 of the 220 phrases are in text that Zvi quotes. The models' order on those correlates 0.97 with their order on the other 100.

### The OpenRouter models

Eleven, asked on 2026-12-23, answered the same 220 questions and the control's 44. OpenRouter charged $7.66, the trials included; Opus 4.1 was $5.17 of it, before its control.

- **No ranking:** 34 of their 2,420 answers. Xiaomi's MiMo V2.6 Pro left the most, eight.
- **Thinking:** GLM 5.3 Flash and Muse Spark 1.3 thought before every answer, since they can't stop, so their scores aren't quite comparable with the rest. The other nine never did.
- **The frontier:** DeepSeek V4.1 Flash 1017 joins it, at $0.70 per 1,000 documents, and three models leave: Claude Haiku 5.5, GPT-6 Luna and GPT-5 nano. Its lead over Haiku 5.5 is 0.006 (80% interval -0.027 to 0.040) and over GPT-6 Luna 0.030 (-0.002 to 0.061), so what it wins on is price, which is DeepInfra's.
- **Opus over time:** Opus 5.6 scores 0.147 above Opus 4.1 (0.126 to 0.169), 16 months older. It rose in two stretches: 0.054 from Opus 4.1 to 4.5 (0.032 to 0.077), and 0.125 from Opus 4.8 to 5.6. Opus 4.1 answers by a tool call, unlike the others, which could move its score.

## Why these choices

Zach chose these on 2026-12-08, with Claude's tests to go by: twelve closed models asked 107 such questions about November's posts, at a `low` thinking setting.

- **Random places, ten a post.** The last run asked each post's twenty hardest words. 36 of 38 models ranked the real word below most of the others there, so one that guessed more at random scored higher.
- **Phrases of six tokens,** whole words, with links stripped.
- **Guesses at temperature 1,** the open model's own distribution. Hotter ones give the real phrase away: with the passage hidden, eight models ranked it above 72% of the other candidates at temperature 1.25 and 57% at 1, where chance is 50%.
- **The last 900 characters.** Models rank nearly the same shown the whole post: the two orders' correlation was 0.98, on one-word questions.
- **A short prompt that says what the task is:** the passage is an excerpt, and one continuation is real.
- **The least thinking, asked for plainly:** each lab's documented settings, and a line in the prompt. The line is from [Anpaure's index](https://github.com/anpaure/pretraining-index). It stopped Gemini 4 Neon, which thought before nearly every answer when told "Don't think, just answer." Gemini 3.1 Pro still thought before 15 of 22 answers: its API has no off switch.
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

1. **Resampling what is refused** (Zach's choice, from January 2027's posts on). Ask the models that refuse most first: in December, Claude Opus 4.7 and 4.8. Replace a question that stays refused after two retries with a new place in the same post, then ask every other model the questions that are left, the same ones for all. This is a plan to use with judgment, not a rule:
   - **No model chooses the questions.** If one model's refusals would replace a lot of them, stop, and think about dropping that model from the ranking instead. The same goes for a model that often runs out of output.
   - **No loop.** A question refused later, by another model, is dropped for all and not replaced.
   - **Spares:** `PLACES` leaves ten a post, which is too few if a model that refuses 40% stays in.
2. **More posts.** A month is all there is: 31 in December. GPT-5, 5 mini, 5 nano and o3 aren't asked about them: OpenAI retired them on 2026-12-11.
3. **One family of guesses.** Every one is Gemma 4 31B's, a Google model, so the score could mix prediction with how a model takes Gemma's phrases. November shows no sign that it favors Google ([Results](#results)). Nor does a rerun of 26 models on Qwen 4 35B A3B's guesses ([PR #2](https://github.com/zachmayer/shannon-game/pull/2), 2026-12-25): the same four Geminis stay on the Pareto frontier, the two rankings correlate at 0.98, and Google's scores change by 0.003 less than the other labs' (95% interval -0.024 to +0.017). So Gemma stays the only writer (Zach, 2026-12-26).
4. **A bridge to cross-entropy.** Open chat models could take the same test, to place closed models on Everything is Tokens' scale.
