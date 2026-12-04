# shannon-game

- **Merge level: push to main.** Claude may push its own work to `main` after `make check` passes.
- **`make check`** (ruff, ty, pytest) before every push. No CI: the local run is the gate.
- **`everything-is-tokens/` is a submodule,** pinned to the commit whose documents, models and scores this benchmark reads. Change that benchmark in its own repo, then move the pin here.
- **`outputs/words/` is a cache:** `make words` rebuilds it in about 25 minutes. [outputs/README.md](outputs/README.md) says what makes a file stale.
- **Bump `WORDS_VERSION`** when a change to `words.py` or `panel.py` could change a word's loss: the cache key is the version, not the code.
- **Modal runs and API calls cost money.** `make guesses` and `make answers` need Zach's OK for the amount, each time.
- **`outputs/guesses/` and `outputs/answers/` are paid for:** never delete a file to redo it without Zach's OK. Neither is in git. Bump `GUESSER_VERSION` (`guess/__init__.py`) or `ASKER_VERSION` (`answers.py`) only when a change alters what models write or are asked: it redoes every one.
- **`inputs/models.toml` is the closed models' list.** Prices and release dates come from each lab's own pages; say when you last read them.
