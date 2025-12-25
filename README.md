# FastAPI Machine Learning Template

[![CI](https://github.com/username/repo-name/actions/workflows/ci.yml/badge.svg)](https://github.com/username/repo-name/actions/workflows/ci.yml)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/downloads/)
[![Code style: ruff](https://img.shields.io/badge/code%20style-ruff-000000.svg)](https://github.com/astral-sh/ruff)

A production-ready FastAPI Machine Learning Template designed to jumpstart your ML projects with best practices built-in.

## 🚀 Features

- **FastAPI**: High performance, easy to learn, fast to code, ready for production.
- **Machine Learning**: Pre-configured with XGBoost and Scikit-learn (customizable).
- **Dependency Management**: Uses `uv` for lightning-fast package management.
- **Code Quality**: Pre-configured with Ruff (files & imports) and MyPy (types).
- **Testing**: Pytest with coverage reports.
- **Observability**: Prometheus metrics and Structured Logging (structlog).
- **Docker**: Production-ready Dockerfile and Docker Compose setup.

## 🛠️ How to Use This Template

1.  **Clone the repository**:

    ```bash
    git clone https://github.com/your-username/fastapi-ml-template.git my-ml-project
    cd my-ml-project
    ```

2.  **Install dependencies**:

    ```bash
    make install
    ```

3.  **Setup development environment**:

    ```bash
    make setup
    ```

4.  **Rename project metadata**:
    - Edit `pyproject.toml`: Update `name`, `description`, `authors`.
    - Edit `.env`: Configure your environment variables (copy from `.env.template`).

## 📋 Available Commands

Run `make help` to see all available commands.

```bash
make run         # Start development server
make test        # Run tests
make lint        # Run linters
make format      # Format code
make docker-up   # Start services with Docker
```

## 📦 Tech Stack

- **Framework**: FastAPI + Pydantic V2
- **ML**: XGBoost, scikit-learn
- **Python**: 3.13
- **Tooling**: Ruff, MyPy, uv
- **Observability**: Prometheus metrics, Structured logging
