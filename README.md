# Technical Intelligence RAG

A secure, multi-user technical intelligence application that ingests documents and websites,
retrieves and ranks evidence, and produces detailed, cited answers with a separate,
reproducible evaluation module.

## Project status

Phase 0 (engineering foundation) in progress. PLAN.md is the authoritative specification.

## Stack

- Python 3.12+, FastAPI, SQLAlchemy 2 + Alembic, Pydantic v2
- PostgreSQL + pgvector (vector + full-text search)
- Redis (optional cache)
- React + TypeScript frontend (planned)
- Docker Compose for local development
- Hosted embedding/generation APIs behind provider adapters (no local LLM)

## Repository structure

See `docs/architecture/REPOSITORY_STRUCTURE.md` and PLAN.md section 15.

## Getting started

```bash
# 1. Copy environment example
copy .env.example .env
# edit .env with your values (never commit real secrets)

# 2. Start infrastructure
docker compose up -d

# 3. Run migrations
python -m alembic upgrade head

# 4. Start the backend
python -m backend.app.main
```

## Verification

```bash
python scripts/verify_environment.py
pytest
ruff check .
mypy backend
```

## Security

Never commit `.env`, credentials, or private documents. See `.gitignore`.

## License

MIT
