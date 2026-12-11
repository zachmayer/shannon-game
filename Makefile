# Shannon Game Benchmark. `make` lists the targets; each runs through uv.
.DEFAULT_GOAL := help
.PHONY: help install samples questions page answers report paid-deploy lint test check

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
install: ## The Python packages (needs uv)
	uv sync --locked

##@ Run on Modal, which costs money (set it up first: METHOD_DETAILS.md)
samples: ## Gemma's phrases at random places in every document, into outputs/samples/
	uv run --locked modal run modal/app.py::sample

##@ Ask the closed models (their keys: README.md)
questions: ## Every document's questions, from the samples, into outputs/results/candidates.csv
	uv run --locked sg questions

page: ## docs/index.html, the page that walks through every question
	uv run --locked sg page

answers: ## Ask closed models through their APIs, which costs money: make answers MODELS='gpt-6-luna claude-haiku-5-5' CAP=5 (NO_PASSAGE=1 asks the control; ARGS=--again asks unranked questions again)
	PYDANTIC_AI_NO_BANNER=1 uv run --locked sg answers $(addprefix --model ,$(MODELS)) $(addprefix --cap ,$(CAP)) $(if $(NO_PASSAGE),--no-passage) $(ARGS)

report: ## Every closed model that has answered every question: outputs/results/ranks.csv and models.csv, and the README's ranking and chart
	uv run --locked sg report

##@ The paid service (modal/paid.py), in a Modal workspace of its own
paid-deploy: ## Deploy it with that workspace's Modal profile: make paid-deploy PROFILE=... It refuses while a job runs, which a deploy cuts off
	$(if $(PROFILE),,$(error PROFILE names the paid service's Modal profile))
	MODAL_PROFILE=$(PROFILE) uv run --locked sg paid-idle
	MODAL_PROFILE=$(PROFILE) uv run --locked modal deploy modal/paid.py

##@ Development
lint: ## ruff (lint, format check) and ty
	uv run --locked ruff check .
	uv run --locked ruff format --check .
	uv run --locked ty check

test: ## pytest, offline
	uv run --locked pytest -q

check: lint test ## Everything that gates a push
