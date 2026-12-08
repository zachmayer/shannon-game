# Shannon Game Bench

*Written by Claude Fable 5.2 and Claude Opus 5.5.*

How well closed LLMs rank what comes next in text published after they were trained.

Scores range -1 to 1. Higher = more intelligent. A random ranking scores 0.

<!-- results:start -->
No closed model has answered every question yet.
<!-- results:end -->

## Details

[Everything is Tokens](https://github.com/zachmayer/everything-is-tokens) scores open-weight models by cross-entropy, the loss that labs minimize in pretraining: it reads the probability a model gives every token of a document published after the model was trained. Closed models don't show those probabilities.

In 1951 Claude Shannon measured the entropy of English with people, who can't state probabilities either: he hid the next letter of a text and counted their guesses. This benchmark plays that game with closed models, a phrase at a time, on the same documents: the 22 posts Zvi Mowshowitz published on [Don't Worry About the Vase](https://thezvi.substack.com/) in November 2026.

A model reads a passage from a post, then ranks ten continuations of it. One is what Zvi wrote, eight are a good open model's guesses, and one is from elsewhere in the post. The closer the model's ranking is to that order, the higher its score.

## Questions

Each post is asked about at five random places. At each, a model reads the 900 characters before it and ranks ten phrases of about five words. The official order is:

1. **The real phrase:** what Zvi wrote.
2. **Eight guesses,** likeliest first, by the month's best open model on Everything is Tokens: Google's Gemma 4 31B for November 2026.
3. **A random phrase** from elsewhere in the post.

## Score

A model's score on a question is the rank correlation between its ranking and the official order, weighted so that the top counts most: a phrase's weight is 1 over its official place. Its score is the average over the questions.

| Ranking | Score |
|:---|---:|
| The official order | 1 |
| The real phrase second, the rest in order | 0.97 |
| The real phrase last, the rest in order | -0.12 |
| Random, on average | 0 |
| The official order reversed | -1 |

- **Thinking:** each model thinks as little as its lab allows, and is asked not to think at all. Some think anyway, and the ranking shows how often: a model shouldn't win because its lab won't let thinking be turned off.
- **Models:** one takes part if its training data ends before the month began. It was released before November, or its lab states an earlier training cutoff, as for the six marked `*`.
- **Cost:** what a model's lab charges, at list prices, for the questions on 1,000 posts.

Every answer's full ranking and thinking tokens are in [ranks.csv](outputs/results/ranks.csv), and each model's results in [models.csv](outputs/results/models.csv).

## Checks

November's run will answer these:

- **Does reading the passage raise the score?** Every model is asked a fifth of the questions without it.
- **Had a model read the posts?** Six were released during November. Does any do better on the posts published before its release than on the later ones?
- **Does it agree with other measures?** [Anpaure's index](https://github.com/anpaure/pretraining-index/blob/main/WRITEUP.md), and the pretraining losses OpenAI and Anthropic have published.
- **Does it repeat?** The models' order on one half of the posts, against the other half.

## Next

- [ ] December's posts, in early January. OpenAI retires GPT-5 and o3 on 2026-12-11, so November is their only month
- [ ] Guesses from more than one model family: every one here is Gemma's, a Google model
- [ ] A bridge to cross-entropy: open chat models take the same test, to place closed models on Everything is Tokens' scale

## Run it yourself

Requirements:

- [uv](https://docs.astral.sh/uv/)
- [API keys](#api-keys) for the closed models

```sh
make help       # every target
make install    # the everything-is-tokens submodule and the Python packages
make answers MODELS='gpt-6-luna claude-haiku-5-5' CAP=5   # ask closed models, which costs money: it stops asking at $5
make answers MODELS='gpt-6-luna claude-haiku-5-5' CAP=1 NO_PASSAGE=1   # the control: the phrases alone
make report     # every answer, each model's score, and this README's ranking and chart
make check      # lint, types and tests
```

November's questions are in git, in `outputs/results/candidates.csv`. [Building another month's](METHOD_DETAILS.md#building-a-months-questions) takes a GPU pass on Modal.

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
- [Measuring Pretraining Perplexity Through a Black Box](https://github.com/anpaure/pretraining-index/blob/main/WRITEUP.md), anpaure, 2026: ranking a real continuation against a model's samples
- [Perplexity and Intelligence](https://openai.com/index/perplexity-and-intelligence/), Jakub Pachocki, OpenAI, 2026
- [Measuring Model Capabilities for Pacing the Frontier](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier), Jared Kaplan, Anthropic, 2026
