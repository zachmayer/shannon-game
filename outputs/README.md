# Outputs

- `samples/`: one `<doc_id>/<model>.json` per document and open model, from `make samples`. Not in git, and paid for.
  - Each holds the model's samples at each of the document's places, 48 at each, keyed by the character offset where the phrase starts in the text without its links. A sample is the phrase, what the model wrote right after it, and the phrase's log-probability.
  - A file's samples are out of date when its document's text, the model (`src/shannon_game/month.py`) or the settings in `SAMPLING` (`src/shannon_game/samples/__init__.py`) change. `make samples` stops at such a file rather than replace it. A place a file doesn't cover is added to it.
- `answers/`: one `<doc_id>/<model>.json` per document and closed model, from `make answers`. Not in git, and paid for.
  - Each holds, for each of the document's questions, the candidates as shown, the model's ranking of them (or why it gave none), the API calls it took, the tokens the API reported, thinking apart, and every message in full, sent and received: the text, the model version that wrote it and how long it took.
  - A file's answers are out of date when its document's text, the model's API name or `ASKING` (`src/shannon_game/answers/__init__.py`) changes. `make answers` stops at such a file rather than replace it. A question is asked again when its candidates change.
- Earlier designs', paid for, not in git, and read by no code:
  - `hardest-words-answers/` and `hardest-words-samples/`: November's second run, each post's twenty hardest words. Its results are at commit `1e1b803`.
  - `widest-gap-answers/`: November's first run, each post's ten widest-gap words. Its results are at commit `ff8dd3d`.
  - `pilot/` and `guesses/`: the design pilot's answers, and open models' greedy continuations.
  - `answers/<doc_id>/<model>.no-passage.json`: November's and December's answers to every fifth question, asked without the passage. Their results are at commits `498cde7` and `b257d56`.
- `results/`: in git.
  - `candidates.csv`: each question's ten candidates, from `make questions`: the question's document and place, the candidate's rank in the official order, and the candidate.
  - `ranks.csv`: a row per closed model and question, from `make report`: the place the model gave each candidate, and the requests, tokens and dollars the answer took.
  - `models.csv`: a row per closed model, from `make report`: its score and its confidence interval, the share of its answers it thought before, its cost at list prices, its lab, its release date, and its training cutoff where `inputs/models.toml` records one.
