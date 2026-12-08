# shannon-game

- **Merge level: push to main.** Claude may push its own work to `main` after `make check` passes.
- **`make check`** (ruff, ty, pytest) before every push. No CI: the local run is the gate.
- **`everything-is-tokens/` is a submodule,** pinned to the commit whose documents, models and scores this benchmark reads. Change that benchmark in its own repo, then move the pin here.
- **Modal runs and API calls cost money.** `make samples` and `make answers` need Zach's OK for the amount, each time. `make answers` takes no run without `CAP`, the most it may spend.
- **Every folder in `outputs/` but `results/` is paid for:** never delete a file to redo it without Zach's OK. None is in git. Bump `SAMPLER_VERSION` (`samples/__init__.py`) or `ASKER_VERSION` (`answers/__init__.py`) only when a change alters what models write or are asked: it redoes every one. So does a change to how links are stripped (`month.py`) or phrases picked (`phrases.py`).
- **`inputs/models.toml` is the closed models' list.** Prices, release dates and training cutoffs come from each lab's own pages; say when you last read them.
