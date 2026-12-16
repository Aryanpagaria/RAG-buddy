# Local Development Runbook

How to start, stop, and troubleshoot the RAG-buddy development environment.

## Prerequisites

- Python 3.12+ (use `python3`; 3.13.6 verified)
- Node.js LTS (v24.12.0 verified)
- Git (2.55 verified)
- Docker Desktop + Compose (NOT installed — blocker; see below)

## Setup

```powershell
# 1. Clone / open the repository
cd C:\RAG-buddy

# 2. Copy environment example
copy .env.example .env
# Edit .env if needed (development defaults work for local)

# 3. Create and activate a virtual environment (recommended)
python3 -m venv .venv
.\.venv\Scripts\Activate.ps1

# 4. Install dependencies
python3 -m pip install -e ".[dev]"

# 5. Start infrastructure (requires Docker)
docker compose up -d
```

## Run the backend

```powershell
python3 -m backend.app.main
```

The API is available at `http://127.0.0.1:8000`.
- `GET /health` — liveness
- `GET /ready` — readiness
- `GET /docs` — OpenAPI UI

## Run checks

```powershell
python3 scripts/verify_environment.py
python3 -m ruff check backend scripts
python3 -m mypy backend
python3 -m pytest
```

## Docker (blocked)

Docker is not installed in this environment. `docker compose up -d` cannot run.
Install Docker Desktop (Windows) with WSL2 backend, then verify:

```powershell
docker --version
docker compose version
docker compose up -d
```

Until Docker is available, the backend runs but cannot connect to PostgreSQL
or Redis (DATABASE_URL / REDIS_URL point to localhost services that don't exist).

## Stop

```powershell
# Stop the backend (Ctrl+C in its terminal)
# Stop infrastructure
docker compose down
```

## Troubleshooting

| Problem | Cause | Fix |
|---------|-------|-----|
| `python` is 3.11.9 | `python.exe` resolves to 3.11 | Use `python3.exe` (3.13.6) |
| `pydantic.settings` import error | `BaseSettings` is in `pydantic-settings` | Already fixed in code; ensure `pydantic-settings` installed |
| `docker` not found | Docker not installed | Install Docker Desktop; blocker until then |
| Import errors | Not in venv or deps missing | Activate venv; `pip install -e ".[dev]"` |
