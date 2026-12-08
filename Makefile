# Shannon Game Bench. `make` lists the targets; each runs through uv.
.DEFAULT_GOAL := help
.PHONY: help install samples prune questions answers report lint test check

# The closed models to ask, by their names in inputs/models.toml, and the most the run may spend, in
# dollars at list prices (make answers MODELS='...' CAP=...). NO_PASSAGE=1 asks the control instead: every
# fifth question, without the passage.
MODELS ?=
CAP ?=
NO_PASSAGE ?=
# uv's installer puts uv in ~/.local/bin
export PATH := $(HOME)/.local/bin:$(PATH)

help: ## This list
	@awk 'BEGIN {FS = ":.*## "} /^##@/ {printf "\n%s\n", substr($$0, 5)} /^[a-z-]+:.*## / {printf "  make %-10s %s\n", $$1, $$2}' $(MAKEFILE_LIST)

##@ Run
install: ## The everything-is-tokens submodule and the Python packages (needs uv)
	git submodule update --init
	uv sync --locked

##@ Run on Modal, which costs money (set it up first: everything-is-tokens/modal/README.md)
samples: ## The best open model's phrases at random places in every document, into outputs/samples/
	uv run --locked modal run modal/app.py::sample

prune: ## After a run, delete the models' weights on Modal: the Volume everything-is-tokens shares
	uv run --locked modal volume delete everything-is-tokens-weights --yes --allow-missing

##@ Ask the closed models (their keys: README.md)
questions: ## Every document's questions, from the samples, into outputs/results/candidates.csv
	uv run --locked sg questions

answers: ## Ask closed models through their APIs, which costs money: make answers MODELS='gpt-6-luna claude-haiku-5-5' CAP=5 (NO_PASSAGE=1 asks the control; ARGS=--again asks unranked questions again)
	PYDANTIC_AI_NO_BANNER=1 uv run --locked sg answers $(addprefix --model ,$(MODELS)) $(addprefix --cap ,$(CAP)) $(if $(NO_PASSAGE),--no-passage) $(ARGS)

report: ## Every closed model that has answered every question: outputs/results/ranks.csv and models.csv, and the README's ranking and chart
	uv run --locked sg report

##@ Development
lint: ## ruff (lint, format check) and ty
	uv run --locked ruff check .
	uv run --locked ruff format --check .
	uv run --locked ty check

test: ## pytest, offline
	uv run --locked pytest -q

check: lint test ## Everything that gates a push
