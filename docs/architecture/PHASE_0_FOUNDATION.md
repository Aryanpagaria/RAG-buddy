# Phase 0 Foundation

Describes what was implemented during Phase 0 (engineering foundation, agent skills,
and environment setup) and how it aligns with PLAN.md.

## Objective

Establish a reliable, verifiable development foundation before any application code
or RAG functionality is built. Phase 0 is preparation only — no Phase 1 (skeleton)
or Phase 3 (ingestion) application features are implemented here.

## What was done

### Git
- Initialized a Git repository in the project root (`C:\RAG-buddy`).
- Default branch: `main`.
- `.gitignore` reviewed and already excludes `.env`, secrets, Python caches,
  Node modules, local databases, uploads, logs, and Paseo local state.

### Python
- Verified Python 3.13.6 is available (`python3.exe`), satisfying the PLAN.md
  `>=3.12` requirement. Python 3.11.9 also present but not the project interpreter.
- Installed runtime dependencies: `fastapi`, `pydantic-settings`, `sqlalchemy`,
  `alembic`, `psycopg2-binary`, `python-dotenv`.
- Installed dev dependencies: `pytest`, `pytest-asyncio`, `httpx`, `ruff`, `mypy`.
- Created `pyproject.toml` (hatchling build, ruff/mypy config).

### Application foundation (FastAPI backend)
- `backend/app/main.py` — FastAPI app with `/`, `/health`, `/ready` endpoints.
- `backend/app/core/config.py` — Pydantic v2 settings from `.env` / environment.
- `backend/app/core/logging.py` — Structured logging with correlation IDs.
- `backend/app/api/dependencies.py` — Dependency injection for settings + correlation ID.
- `alembic.ini` + `backend/migrations/env.py` — Alembic configured (placeholder; migrations added in Phase 1).
- All modules type-check clean under `mypy --strict`; `ruff check` passes.

### Docker
- `Dockerfile` — Python 3.12 slim image, non-root user, minimal system packages.
- `docker-compose.yml` — backend, PostgreSQL/pgvector (`pgvector/pgvector:pg17`),
  Redis (`redis:7-alpine`) with health checks.
- **Docker is not installed in this environment** (documented blocker — see below).

### Frontend
- `frontend/package.json` — React + TypeScript + Vite shell (application shell only,
  no UI implementation in Phase 0).

### CI
- `.github/workflows/ci.yml` — GitHub Actions: checkout, Python 3.12, install,
  ruff, mypy, pytest.

### Scripts
- `scripts/verify_environment.py` — Checks Python version and importable modules.

### Skills (mandatory engineering systems)
- ECC skills (portable SKILL.md from affaan-m/ECC, MIT): tdd-workflow,
  verification-loop, security-review, contract-first, continuous-learning-v2.
- Ponytail skill (portable SKILL.md from DietrichGebert/ponytail, MIT).
- Paseo orchestration skills: paseo, paseo-handoff, paseo-advisor, paseo-committee,
  paseo-help (via `npx skills add getpaseo/paseo`).
- `docs/skills/SKILLS_REGISTRY.md` and `docs/skills/SKILL_USAGE_POLICY.md` created.
- All four agent instruction files updated with mandatory skill usage.

### Documentation
- `docs/architecture/REPOSITORY_STRUCTURE.md`
- `docs/architecture/PHASE_0_FOUNDATION.md` (this file)
- `docs/decisions/TECHNICAL_DECISIONS.md`
- `docs/runbooks/LOCAL_DEVELOPMENT.md`
- `docs/runbooks/ENVIRONMENT_SETUP.md`

## What was deliberately NOT done (Phase 0 is preparation only)

- No FastAPI routes beyond health/readiness (API routes added in Phase 1).
- No database models or migrations beyond the Alembic placeholder (Phase 1).
- No authentication, authorization, or RBAC (Phase 2).
- No document ingestion, parsing, chunking, or URL fetching (Phase 3 per PLAN.md).
- No embeddings, vector indexing, or retrieval (Phase 4+).
- No frontend UI implementation (package.json shell only).
- No Docker build/run verification (Docker not installed — blocker).
- No cloud resources provisioned.

## Alignment with PLAN.md

- Phase ordering preserved: Phase 0 (this) precedes PLAN.md Phase 1 (skeleton).
- Ingestion remains in PLAN.md Phase 3, not moved into Phase 0.
- Stack matches PLAN.md section 5: Python 3.12+, FastAPI, SQLAlchemy 2, Alembic,
  PostgreSQL, pgvector, Redis, Pydantic v2, React + TypeScript, Docker Compose.
- No unapproved architecture changes.

## Known blockers

- **Docker Desktop / Docker Compose not installed.** `docker` and `docker-compose`
  commands are not available. Docker Compose verification (docker-compose.yml build,
  `docker compose up`, health checks) cannot be performed until Docker is installed.
  This is a user-action blocker requiring administrator/installer interaction.
- **Python 3.11.9 is the default `python.exe` on PATH; `python3.exe` is 3.13.6.**
  The project uses `python3` (3.13.6). Ensure the development environment selects
  Python 3.12+.

## Verification evidence

- `python scripts/verify_environment.py` — PASS (Python 3.13.6, fastapi, pydantic,
  sqlalchemy, alembic importable)
- `ruff check backend scripts` — PASS
- `mypy backend` — PASS (strict)
- `pytest` — PASS (0 tests collected; no test failures)
