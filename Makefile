# Shannon Game Benchmark. `make` lists the targets; each runs through uv.
.DEFAULT_GOAL := help
.PHONY: help install words lint test check

# everything-is-tokens' score cache. It isn't in git: the default is where the submodule's own `make all`
# puts it, and a machine with the scores elsewhere passes that folder (make words SCORES=...).
SCORES ?= everything-is-tokens/outputs/scores
# uv's installer puts uv in ~/.local/bin
export PATH := $(HOME)/.local/bin:$(PATH)

help: ## This list
	@awk 'BEGIN {FS = ":.*## "} /^##@/ {printf "\n%s\n", substr($$0, 5)} /^[a-z-]+:.*## / {printf "  make %-10s %s\n", $$1, $$2}' $(MAKEFILE_LIST)

##@ Run
install: ## The everything-is-tokens submodule and the Python packages (needs uv)
	git submodule update --init
	uv sync --locked

words: ## Each open model's loss on every word of every document, into outputs/words/ (about 25 minutes)
	uv run --locked sg words --scores $(SCORES)

##@ Development
lint: ## ruff (lint, format check) and ty
	uv run --locked ruff check .
	uv run --locked ruff format --check .
	uv run --locked ty check

test: ## pytest, offline
	uv run --locked pytest -q

check: lint test ## Everything that gates a push
