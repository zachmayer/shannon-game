# Outputs

- `words/`: one `<doc_id>.npz` per document, from `make words`. Not in git: 41 MB for the 22 posts.
  - Each holds the document's words (the UTF-8 byte offsets where a word's whitespace starts, where the word starts and where it ends) and each panel model's loss on each word, in nats.
  - A file is rebuilt when its document's text changes, when the panel's models change in the submodule's `inputs/models.toml`, when the submodule's `SCORING` changes, or when `WORDS_VERSION` changes in `src/shannon_game/panel.py`.
- `guesses/`: one `<doc_id>/<model>.json` per document and open model, from `make guesses`. Not in git.
  - Each holds the 16 tokens of text the model wrote where each of the document's hard words starts, keyed by the byte offset.
  - November's files also hold 82 words that an earlier rule picked and that aren't asked now.
  - A file is redone when its document's text, the model's entry in the submodule's `inputs/models.toml`, the submodule's `SCORING` or `GUESSER_VERSION` changes. A hard word it doesn't cover is added to it.
- `samples/`: one `<doc_id>/<model>.json` per document and open model, from `make samples`. Not in git.
  - Each holds the continuations the model sampled where the text is cut, several at each cut, keyed by the cut's byte offset. The cuts come from a CSV; each is where a word's whitespace starts, as `start` is in `hard_words.csv`.
  - A file's samples are out of date when its document's text, the model's entry in the submodule's `inputs/models.toml`, the submodule's `SCORING`, `SAMPLER_VERSION` or a setting (samples at a cut, new tokens, temperature, seed) changes. `make samples` stops at such a file rather than replace it. A cut a file doesn't cover is added to it.
- `pilot/`: the closed models' answers in the design pilot, paid for through their APIs. Not in git.
- `answers/`: one `<doc_id>/<model>.json` per document and closed model, from `make answers`. Not in git.
  - Each holds, for each of the document's questions, the candidates as shown, the same words in the model's order (or why it gave no ranking), the API calls it took and the tokens the API reported.
  - A file is redone when its document's text, the model's API name or `ASKER_VERSION` changes. A question is asked again when its candidates change.
- `results/`: in git.
  - `hard_words.csv`: each document's ten hardest words outside links and handles, hardest first, from `make hard`: where the whitespace before the word starts, where the word starts and ends (UTF-8 byte offsets), the panel's median loss in nats, the 60 characters before it and the word.
  - `candidates.csv`: each question's candidates in the order shown, from `make questions`: the word as normalized, its kind (`real`, `decoy`, `guess` or `random`), how many open models guessed it, and the best of them with its Everything is Tokens score.
  - `models.csv`: each closed model's score and its three parts, from `make report`, with the share of questions it ranked the real word first on, the questions it gave no ranking for, its rank range and its cost at list prices.
