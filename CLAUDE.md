# shannon-game

- **Merge level: push to main.** Claude may push its own work to `main` after `make check` passes.
- **`make check`** (ruff, ty, pytest) before every push. No CI: the local run is the gate.
- **`everything-is-tokens/` is a submodule,** pinned to the commit whose documents, models and scores this benchmark reads. Change that benchmark in its own repo, then move the pin here.
- **`outputs/words/` is a cache:** `make words` rebuilds it in about a minute. [outputs/README.md](outputs/README.md) says what makes a file stale.
- **Bump `WORDS_VERSION`** when a change to `words.py` or `panel.py` could change a word's loss: the cache key is the version, not the code.
- **Modal runs and API calls cost money.** `make samples` and `make answers` need Zach's OK for the amount, each time. `make answers` takes no run without `CAP`, the most it may spend.
- **`outputs/samples/`, `outputs/answers/`, `outputs/widest-gap-answers/`, `outputs/guesses/` and `outputs/pilot/` are paid for:** never delete a file to redo it without Zach's OK. None is in git. Bump `SAMPLER_VERSION` (`samples/__init__.py`) or `ASKER_VERSION` (`answers/__init__.py`) only when a change alters what models write or are asked: it redoes every one. So does a change to `SAMPLING`, the settings the questions' samples are drawn with.
- **`inputs/models.toml` is the closed models' list.** Prices, release dates and training cutoffs come from each lab's own pages; say when you last read them.
