# syntax=docker/dockerfile:1
FROM python:3.12-slim

WORKDIR /app

# System dependencies (minimal; no local LLM, no GPU)
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Python dependencies
COPY pyproject.toml ./
RUN pip install --no-cache-dir -e ".[dev]"

# Application code
COPY backend ./backend
COPY scripts ./scripts

# Non-root runtime
RUN useradd -m -r ragapp && chown -R ragapp:ragapp /app
USER ragapp

EXPOSE 8000

CMD ["uvicorn", "backend.app.main:app", "--host", "0.0.0.0", "--port", "8000"]
