#################################################################################
# GLOBALS                                                                       #
#################################################################################

PYTHON_VERSION = 3.13

# Colors
GREEN  := \033[0;32m
YELLOW := \033[0;33m
BLUE   := \033[0;34m
RESET  := \033[0m

#################################################################################
# HELP                                                                          #
#################################################################################

.PHONY: help
help: ## Show this help message
	@echo "$(BLUE)Available commands:$(RESET)"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | \
		awk 'BEGIN {FS = ":.*?## "}; \
		{printf "  $(GREEN)%-22s$(RESET) %s\n", $$1, $$2}'

#################################################################################
# COMMANDS                                                                      #
#################################################################################

.PHONY: create-environment
create-environment: ## Set up Python environment using uv
	uv venv --python $(PYTHON_VERSION)

.PHONY: install-requirements
install-requirements: ## Install dependencies
	uv sync --extra dev
	uv lock
	pre-commit install --hook-type commit-msg --hook-type pre-push

.PHONY: lint
lint: ## Lint using ruff (use `make format` to do formatting)
	uv run ruff format --check
	uv run ruff check

.PHONY: format
format: ## Format source code with ruff
	uv run ruff check --fix
	uv run ruff format

.PHONY: test
test: ## Run unit tests
	uv run pytest

.PHONY: clean
clean: ## Delete all compiled Python files
	find . -type f -name "*.py[co]" -delete
	find . -type d -name "__pycache__" -delete

.PHONY: docker
docker: ## Build Docker image and run a container
	docker build -t python_async:latest .
	docker run --name my-container -p 8000:8000 python_async:latest
