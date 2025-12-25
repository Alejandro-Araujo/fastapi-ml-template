# /Dockerfile

# 1. Builder stage: Install dependencies using uv
FROM python:3.13-slim-bookworm AS builder
COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/uv

WORKDIR /app

# Install dependencies first (caching layer)
COPY pyproject.toml uv.lock ./
# --frozen ensures we use exact versions from uv.lock
# --no-install-project installs deps but not the app itself yet
RUN uv sync --frozen --no-install-project --no-dev

# 2. Runtime stage
FROM python:3.13-slim-bookworm

WORKDIR /app

# Copy virtual environment from builder
COPY --from=builder /app/.venv /app/.venv

# Copy application code
COPY . .

# Add virtual environment to PATH
ENV PATH="/app/.venv/bin:$PATH"
ENV PYTHONPATH="/app:$PYTHONPATH"

# Runtime configuration
ENV PORT=8000
EXPOSE 8000

# Run with uvicorn
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]