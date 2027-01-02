# shannon-game

- **Merge level: push to main.** Claude may push its own work to `main` after `make check` passes.
- **Results compare every model on one common set of questions,** score and cost alike (Zach's rule): drop or resample a question for all models or for none.
- **`make check`** (ruff, ty, pytest) before every push. No CI: the local run is the gate.
- **`inputs/documents/` holds [Everything is Tokens](https://github.com/zachmayer/everything-is-tokens)' copies of the posts.** Never edit one: the answers about it are kept by its exact text.
- **Modal runs and API calls cost money.** `make samples` and `make answers` need Zach's OK for the amount, each time. `make answers` takes no run without `CAP`: it asks nothing more once that's spent, but the questions already sent still cost, so a run can end a little over.
- **Every folder in `outputs/` but `results/` is paid for:** never delete a file to redo it without Zach's OK. None is in git. Bump `SAMPLER_VERSION` (`samples/__init__.py`) or `ASKER_VERSION` (`answers/__init__.py`) only when a change alters what models write or are asked: it redoes every one. So does a change to how links are stripped (`month.py`) or phrases picked (`phrases.py`).
- **`inputs/models.toml` is the closed models' list.** Prices, release dates and training cutoffs come from each lab's own pages; say when you last read them.
- **`modal/paid.py` is a paid service** that runs the benchmark on a buyer's own files, in a Modal workspace of its own. Deploy it only with `make paid-deploy PROFILE=...`, which waits for the run under way; never `modal run` it. `paid/panel.py`'s `MONTH` and `RETIRED` follow each month's report and each lab's shutdown dates.
