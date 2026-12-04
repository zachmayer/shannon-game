# Outputs

- `words/`: one `<doc_id>.npz` per document, from `make words`. Not in git: about 1 GB for November 2026.
  - Each holds the document's words (the UTF-8 byte offsets where a word's whitespace starts, where the word starts and where it ends) and each panel model's loss on each word, in nats.
  - A file is rebuilt when its document's text changes, when the panel's models change in the submodule's `inputs/models.toml`, when the submodule's `SCORING` changes, or when `WORDS_VERSION` changes in `src/shannon_game/panel.py`.
