SHELL := bash
.DEFAULT_GOAL := help

.PHONY: help setup lint format typecheck arch test check

help: ## List available targets
	@awk 'BEGIN {FS = ":.*## "} /^[a-z-]+:.*## / {printf "  %-12s %s\n", $$1, $$2}' $(MAKEFILE_LIST)

setup: ## Install every extra and the dev tools
	uv sync --all-extras --locked

lint: ## Lint and check formatting
	uv run ruff check .
	uv run ruff format --check .

format: ## Fix lint issues and format in place
	uv run ruff check --fix .
	uv run ruff format .

typecheck: ## Run pyright in strict mode
	uv run pyright

arch: ## Enforce the app > lab > agents > env > world layer contract
	uv run lint-imports

test: ## Run the test suite with branch coverage
	uv run pytest --cov

check: lint typecheck arch test ## Everything CI runs
