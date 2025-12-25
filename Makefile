.PHONY: help install setup test test-watch lint format check run docker-build docker-build-dev docker-up docker-down clean

.DEFAULT_GOAL := help

CYAN := \033[36m
RESET := \033[0m

help: ## Show this help message
	@echo "🛠️  Available commands:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  $(CYAN)%-20s$(RESET) %s\n", $$1, $$2}'

install: ## Install dependencies using uv
	@echo "🚀 Installing dependencies..."
	uv sync --frozen

setup: install ## Setup development environment (pre-commit hooks)
	@echo "🛠️  Setting up pre-commit hooks..."
	uv run pre-commit install
	@echo "✅ Development environment ready!"

test: ## Run tests with pytest
	@echo "🧪 Running tests..."
	uv run pytest --durations=5

test-watch: ## Run tests in watch mode
	@echo "👀 Running tests in watch mode..."
	uv run ptw .

lint: ## Run static code analysis (Ruff & Mypy)
	@echo "🔍 Running Ruff (Lint & Format check)..."
	uv run ruff check .
	uv run ruff format --check .
	@echo "🔍 Running Mypy (Type check)..."
	uv run mypy app

format: ## Format code using Ruff
	@echo "🎨 Formatting code..."
	uv run ruff format .
	uv run ruff check --fix .

check: lint test ## Run all checks (lint + test)

run: ## Run the API server locally
	@echo "🔥 Starting development server..."
	uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

docker-build: ## Build PRODUCTION Docker image
	@echo "🐳 Building PRODUCTION Docker image..."
	docker build --target production -t fastapi-ml-template:latest .

docker-build-dev: ## Build DEVELOPMENT Docker image
	@echo "🐳 Building DEVELOPMENT Docker image..."
	docker build --target development -t fastapi-ml-template:dev .

docker-up: ## Start Docker services
	@echo "🚀 Starting Docker services..."
	docker compose up -d

docker-down: ## Stop Docker services
	@echo "🛑 Stopping Docker services..."
	docker compose down

clean: ## Clean up cache and temporary files
	@echo "🧹 Cleaning up..."
	rm -rf .pytest_cache .ruff_cache .mypy_cache .uv .venv .venv_dev .venv_prod .coverage htmlcov
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete 2>/dev/null || true
