.PHONY: help install setup test lint format run clean docker-build docker-up docker-down

.DEFAULT_GOAL := help

help: ## Show this help message
	@echo "🛠️  Available commands:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-15s\033[0m %s\n", $$1, $$2}'

install: ## Install dependencies using uv
	@echo "🚀 Installing dependencies..."
	uv sync

setup: install ## Setup development environment (pre-commit hooks)
	@echo "🛠️  Setting up pre-commit hooks..."
	uv run pre-commit install
	@echo "✅ Development environment ready!"

test: ## Run tests with pytest
	@echo "🧪 Running tests..."
	uv run pytest

test-watch: ## Run tests in watch mode
	@echo "👀 Running tests in watch mode..."
	uv run pytest-watch

lint: ## Run static code analysis (Ruff & Mypy)
	@echo "🔍 Linting code..."
	uv run ruff check .
	@echo "🔍 Type checking..."
	uv run mypy app

format: ## Format code using Ruff
	@echo "🎨 Formatting code..."
	uv run ruff format .
	uv run ruff check --fix .

check: lint test ## Run all checks (lint + test)

run: ## Run the API server locally
	@echo "🔥 Starting development server..."
	uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

docker-build: ## Build Docker image
	@echo "🐳 Building Docker image..."
	docker build -t fastapi-ml-template:latest .

docker-up: ## Start Docker services
	@echo "🚀 Starting Docker services..."
	docker-compose up -d

docker-down: ## Stop Docker services
	@echo "🛑 Stopping Docker services..."
	docker-compose down

clean: ## Clean up cache and temporary files
	@echo "🧹 Cleaning up..."
	rm -rf .pytest_cache .ruff_cache .mypy_cache __pycache__ htmlcov .coverage
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete 2>/dev/null || true
