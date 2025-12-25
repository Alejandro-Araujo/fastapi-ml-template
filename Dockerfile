# ==========================================
# Stage 1: Base Python setup
# ==========================================
FROM python:3.13-slim-bookworm AS python-base

# Configure Python to run in optimized mode
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy

WORKDIR /app

# ==========================================
# Stage 2: Builder (Install dependencies)
# ==========================================
FROM python-base AS builder

# Pin uv version for reproducibility
COPY --from=ghcr.io/astral-sh/uv:0.5.11 /uv /bin/uv

COPY pyproject.toml uv.lock ./

# Create TWO separate virtual environments:
# 1. For Development: Includes 'dev' dependencies (pytest, ruff, etc.)
RUN uv sync --frozen --no-install-project --dev --install-dir /app/.venv_dev

# 2. For Production: Lean, only runtime dependencies
RUN uv sync --frozen --no-install-project --no-dev --install-dir /app/.venv_prod

# ==========================================
# Stage 3: Development
# ==========================================
FROM python-base AS development

# Copy the DEVELOPMENT venv
COPY --from=builder /app/.venv_dev /app/.venv

# Add venv to PATH
ENV PATH="/app/.venv/bin:$PATH"

COPY . .

# Run in development mode with hot-reload
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]

# ==========================================
# Stage 4: Production
# ==========================================
FROM python-base AS production

# Create a non-root user for security
RUN groupadd -r app && useradd -r -g app app

# Copy ONLY the PRODUCTION venv (no uv binary, no cache)
COPY --from=builder --chown=app:app /app/.venv_prod /app/.venv

# Copy application code
COPY --chown=app:app . .

# Set environment variables
ENV PATH="/app/.venv/bin:$PATH"
ENV PYTHONPATH="/app"

# Switch to non-root user
USER app

EXPOSE 8000

# Run in production mode
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
