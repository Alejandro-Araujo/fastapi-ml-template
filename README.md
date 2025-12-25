# FastAPI Machine Learning Template

[![CI](https://github.com/Alejandro-Araujo/fastapi-ml-template/actions/workflows/ci.yml/badge.svg)](https://github.com/Alejandro-Araujo/fastapi-ml-template/actions/workflows/ci.yml)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/downloads/)
[![Code style: ruff](https://img.shields.io/badge/code%20style-ruff-000000.svg)](https://github.com/astral-sh/ruff)

A production-ready FastAPI Machine Learning Template designed to jumpstart your ML projects with best practices built-in.

## 🚀 Features

- **FastAPI**: High performance, easy to learn, fast to code, ready for production.
- **Machine Learning**: Pre-configured with XGBoost and Scikit-learn (customizable).
- **Dependency Management**: Uses `uv` for lightning-fast package management and deterministic builds (`uv.lock`).
- **Code Quality**: Pre-configured with Ruff (files & imports) and MyPy (type checking).
- **Testing**: Pytest with coverage reports and `pytest-watcher` for TDD.
- **Observability**: Structured Logging (structlog) for JSON logs.
- **Docker**: Advanced Multi-stage build optimized for security and size.

## 📂 Project Structure

The template follows a clean architecture for ML microservices:

```text
├── app/
│   ├── api/          # API routes & endpoints (v1, v2...)
│   ├── core/         # Global config, logging, middleware
│   ├── services/     # Business logic & model inference
│   └── main.py       # FastAPI application entry point
├── artifacts/        # Directory for ML models (.pkl) and data
├── tests/            # Pytest suite (unit & integration)
├── docker-compose.yml
├── pyproject.toml    # Dependencies & tool configuration
└── Makefile          # Automation shortcuts
```

## 🛠️ How to Use This Template

1.  **Clone the repository**:

    ```bash
    git clone https://github.com/Alejandro-Araujo/fastapi-ml-template.git my-ml-project
    cd my-ml-project
    ```

2.  **Install dependencies**:

    ```bash
    make install
    ```

3.  **Setup Environment**:
    Create your local environment file:

    ```bash
    cp .env.example .env
    # Edit .env with your specific configuration
    ```

4.  **Setup Development Tools**:

    ```bash
    make setup
    ```

5.  **Rename project metadata**:
    - Edit `pyproject.toml`: Update `name`, `description`, `authors`.

## 🐳 Docker Workflow

This template uses a Multi-stage Dockerfile to optimize for size and security.

- **Development Mode**: Includes hot-reload and testing tools.

  ```bash
  make docker-build-dev
  make docker-up
  ```

- **Production Mode**: Minimal image, non-root user, no dev-dependencies.
  ```bash
  make docker-build
  # Deploy the resulting 'fastapi-ml-template:latest' image
  ```

## 📋 Available Commands

Run `make help` to see all available commands.

| Command                 | Description                                        |
| :---------------------- | :------------------------------------------------- |
| `make install`          | Install dependencies using `uv` (frozen lockfile)  |
| `make setup`            | Setup dev environment (install + pre-commit hooks) |
| `make run`              | Start the API server locally (hot-reload)          |
| `make check`            | Run the full quality suite (linting + tests)       |
| `make test`             | Run tests with coverage                            |
| `make test-watch`       | Run tests in watch mode (re-runs on save)          |
| `make lint`             | Run static analysis (Ruff + MyPy)                  |
| `make format`           | Auto-format code                                   |
| `make docker-build`     | Build the Production Docker image                  |
| `make docker-build-dev` | Build the Development Docker image                 |
| `make docker-up`        | Start services using Docker Compose                |
| `make clean`            | Remove cache and temporary files                   |

## 📦 Tech Stack

- **Framework**: FastAPI + Pydantic V2
- **ML**: XGBoost, scikit-learn, Pandas, NumPy
- **Python**: 3.13
- **Tooling**: Ruff, MyPy, uv
- **Observability**: Structured logging

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🔗 Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [uv Documentation](https://github.com/astral-sh/uv)
- [Ruff Documentation](https://docs.astral.sh/ruff/)
