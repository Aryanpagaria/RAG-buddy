# Repository Structure

This document describes the RAG-buddy repository layout. It follows PLAN.md section 15
as the source of truth, adapted to what has actually been implemented.

## Root

```
RAG-buddy/
├── PLAN.md                      # Authoritative product specification
├── README.md                    # Project overview and quick start
├── README_FIRST.md              # Setup instructions for agents and Paseo
├── pyproject.toml               # Python project config (hatchling, ruff, mypy)
├── alembic.ini                  # Alembic migration configuration
├── Dockerfile                   # Backend container image
├── docker-compose.yml           # Local dev: backend, PostgreSQL/pgvector, Redis
├── .env.example                 # Variable names and safe descriptions (no secrets)
├── .gitignore                   # Excludes venvs, caches, secrets, local DBs, uploads
├── .github/workflows/ci.yml     # GitHub Actions: lint, typecheck, tests
│
├── agents/                      # Paseo agent instruction files (portable Markdown)
│   ├── MAIN_AGENT.md
│   ├── AGENT_1_PLATFORM_FULLSTACK.md
│   ├── AGENT_2_RAG_AI.md
│   ├── AGENT_3_SECURITY.md
│   └── AGENT_4_EVALUATION_QA.md
│
├── backend/                     # FastAPI backend (modular monolith)
│   ├── __init__.py
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py              # FastAPI app, health/readiness endpoints
│   │   ├── core/
│   │   │   ├── config.py        # Pydantic settings from environment
│   │   │   └── logging.py       # Structured logging + correlation IDs
│   │   ├── api/
│   │   │   └── dependencies.py  # DI: settings, correlation ID
│   │   └── ...                  # (future: auth, sources, ingestion, retrieval, etc.)
│   ├── migrations/
│   │   ├── __init__.py
│   │   ├── env.py               # Alembic environment (placeholder)
│   │   ├── script.py.mako       # Migration template
│   │   └── versions/            # Migration scripts (added in Phase 1)
│   └── tests/
│       ├── __init__.py
│       ├── conftest.py
│       ├── unit/
│       ├── integration/
│       ├── security/
│       └── fixtures/
│
├── evaluation/                  # Independent evaluation module (Phase 9)
│   └── ...                      # CLI, datasets, metrics, reports (future)
│
├── frontend/                    # React + TypeScript UI (Phase 1+)
│   └── package.json             # Frontend package configuration (shell only)
│
├── infra/                       # Deployment infrastructure (Docker, AWS, monitoring)
│   └── ...                      # (future)
│
├── scripts/                     # Operational and verification scripts
│   └── verify_environment.py    # Phase 0 environment preflight checks
│
├── data/                        # Safe development-only data (not committed)
│   └── ...                      # gitignored
│
├── tests/                       # Top-level test root
│   ├── __init__.py
│   ├── conftest.py
│   ├── unit/
│   ├── integration/
│   └── fixtures/
│
├── docs/
│   ├── project/                 # AGENT_WORKFLOW.md, PHASE_ROADMAP.md
│   ├── skills/                  # SKILLS_REGISTRY.md, SKILL_USAGE_POLICY.md,
│   │   ecc/<skill>/SKILL.md     # Portable ECC skills (MIT, affaan-m/ECC)
│   │   ponytail/<skill>/SKILL.md# Portable Ponytail skill (MIT, DietrichGebert/ponytail)
│   │   paseo/                   # Paseo orchestration skill references
│   ├── architecture/            # REPOSITORY_STRUCTURE.md, PHASE_0_FOUNDATION.md
│   ├── decisions/               # TECHNICAL_DECISIONS.md (ADRs)
│   ├── runbooks/                # LOCAL_DEVELOPMENT.md, ENVIRONMENT_SETUP.md
│   └── learning/                # PHASE_1_LEARNING.md (per-phase learning guides)
│
└── .git/                        # Git repository (initialized in Phase 0)
```

## Rules

- No empty placeholder source files that appear implemented.
- Directories for future phases exist with documentation of planned responsibility only.
- Secrets, `.env`, local databases, uploads, and caches are gitignored.
- Do not commit large sample datasets or private documents.
