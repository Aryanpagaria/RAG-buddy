# Environment Setup

One-time setup instructions for a clean development machine.

## Before you begin

This project targets a Windows development machine (Intel i3, 8 GB RAM).
Free-tier-first: no local LLM, no GPU, no paid cloud resources, no AWS
provisioning without explicit approval.

## Step 1: Verify core tools

```powershell
python3 --version      # expect 3.12+
node --version         # expect LTS (v24.x)
git --version
```

If Python 3.12+ is not available, install it side-by-side with any existing
Python 3.11. Do not replace the existing installation.

## Step 2: Install Docker Desktop (required for database/cache)

Download Docker Desktop from https://www.docker.com/products/docker-desktop/.
Enable the WSL2 backend. After installation, verify:

```powershell
docker --version
docker compose version
```

## Step 3: Clone the repository

```powershell
git clone <repository-url> RAG-buddy
cd RAG-buddy
```

## Step 4: Configure environment

```powershell
copy .env.example .env
# Review .env; development defaults are safe for local use.
# Never commit real secrets.
```

## Step 5: Create virtual environment and install dependencies

```powershell
python3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python3 -m pip install --upgrade pip
python3 -m pip install -e ".[dev]"
```

## Step 6: Start infrastructure

```powershell
docker compose up -d
```

## Step 7: Verify

```powershell
python3 scripts/verify_environment.py
python3 -m ruff check backend scripts
python3 -m mypy backend
python3 -m pytest
python3 -m backend.app.main
# In another terminal: curl http://127.0.0.1:8000/health
```

## Known environment gaps (as of Phase 0)

| Tool | Required | Installed | Notes |
|------|----------|-----------|-------|
| Python 3.12+ | Yes | Yes (3.13.6 via `python3`) | `python.exe` is 3.11.9; use `python3` |
| Node.js LTS | Yes | Yes (v24.12.0) | For frontend (Phase 1+) |
| Git | Yes | Yes (2.55) | Repository initialized in Phase 0 |
| Docker + Compose | Yes | No | **Blocker** — install Docker Desktop |
| uv | Recommended by PLAN.md | No | Not installed; pip used instead |

## Do not

- Do not provision AWS resources or create paid accounts.
- Do not commit `.env`, credentials, API keys, or private documents.
- Do not install local LLMs or require GPU inference.
- Do not run `docker compose` until Docker is installed.
