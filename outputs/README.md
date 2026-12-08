# Outputs

- `words/`: one `<doc_id>.npz` per document, from `make words`. Not in git: 41 MB for the 22 posts.
  - Each holds the document's words (the UTF-8 byte offsets where a word's whitespace starts, where the word starts and where it ends) and each panel model's loss on each word, in nats.
  - A file is rebuilt when its document's text changes, when the panel's models change in the submodule's `inputs/models.toml`, when the submodule's `SCORING` changes, or when `WORDS_VERSION` changes in `src/shannon_game/panel.py`.
- `samples/`: one `<doc_id>/<model>.json` per document and open model, from `make samples`. Not in git, and paid for.
  - Each holds the continuations the model sampled where the text is cut, 32 at each cut, keyed by the cut's byte offset. The cuts come from a CSV, `picked_words.csv` unless another is named; each is where a word's whitespace starts, as `start` is there.
  - November's files also hold cuts that earlier designs asked about and this one doesn't.
  - A file's samples are out of date when its document's text, the model's entry in the submodule's `inputs/models.toml`, the submodule's `SCORING`, `SAMPLER_VERSION` or a setting (samples at a cut, new tokens, temperature, seed) changes. `make samples` stops at such a file rather than replace it. A cut a file doesn't cover is added to it.
- `answers/`: one `<doc_id>/<model>.json` per document and closed model, from `make answers`. Not in git, and paid for.
  - Each holds, for each of the document's questions, the candidates as shown, the same words in the model's order (or why it gave no ranking), the API calls it took and the tokens the API reported.
  - `<doc_id>/<model>.no-document.json` holds the model's answers to the no-document control, in the same form.
  - A file is redone when its document's text, the model's API name or `ASKER_VERSION` changes. A question is asked again when its candidates change.
- `guesses/`: the open models' greedy continuations at an earlier design's words, paid for on Modal. Not in git, and no code reads it.
- `pilot/`: the closed models' answers in the design pilot, paid for through their APIs. Not in git, and no code reads it.
- `results/`: in git.
  - `picked_words.csv`: each document's twenty picked words in the text's order, from `make picks`: its rank among the twenty (1 is the hardest), where the whitespace before the word starts, where the word starts and ends (UTF-8 byte offsets), the panel's median loss on it in bits, the 60 characters before it and the word.
  - `candidates.csv`: each question's candidates in the order shown, from `make questions`: the word as normalized and its kind (`real` or `sampled`).
  - `ranks.csv`: a row per closed model and question, from `make report`: whether the text was shown, how many candidates, the real word's place, and the requests, tokens and dollars the answer took.
  - `models.csv`: a row per closed model, from `make report`: its score on every measure, its score on the control, its cost at list prices, its lab and its release date.
