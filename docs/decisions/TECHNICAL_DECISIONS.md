# Technical Decisions

Architecture Decision Records (ADRs) for RAG-buddy. Follows PLAN.md section 19
(`docs/decisions/`). Each decision records context, decision, rationale, and consequences.

## ADR-001: Technology stack follows PLAN.md section 5

**Context:** PLAN.md mandates Python 3.12+, FastAPI, SQLAlchemy 2 + Alembic,
PostgreSQL + pgvector, Redis (optional cache), Pydantic v2, React + TypeScript,
Vite, Docker Compose.

**Decision:** Use the exact stack specified in PLAN.md. No substitutions.

**Rationale:** PLAN.md is authoritative. Deviating requires explicit human approval.

**Consequences:** FastAPI backend, SQLAlchemy ORM, Alembic migrations,
Pydantic v2 for validation. Hosted model APIs (no local LLM).

## ADR-002: Modular monolith, not microservices

**Context:** PLAN.md section 4.3 explicitly recommends a modular monolith with
clear package boundaries and warns against microservices, Kubernetes, Kafka,
service mesh.

**Decision:** Single Python package (`backend/app`) with clear submodules
(core, api, auth, sources, ingestion, retrieval, etc. added per phase).

**Rationale:** Avoids unnecessary distributed systems complexity for a
three-user demonstration application on a constrained machine.

**Consequences:** All services share typed contracts and domain services.
Package boundaries enforced by file ownership, not network boundaries.

## ADR-003: Python 3.13.6 as project interpreter (PLAN.md requires >=3.12)

**Context:** The machine has Python 3.11.9 (`python.exe`) and Python 3.13.6
(`python3.exe`). PLAN.md requires Python 3.12+.

**Decision:** Use Python 3.13.6 (`python3`) as the project interpreter.
Do not replace the system Python 3.11 installation.

**Rationale:** Satisfies the >=3.12 requirement without disturbing other
projects that may rely on Python 3.11.

**Consequences:** All commands must use `python3` (not `python`) until PATH
is updated. Documented in runbooks.

## ADR-004: Skills installed as portable SKILL.md files (not Claude Code plugins)

**Context:** ECC and Ponytail are Claude Code plugins by origin. This project
runs under OpenCode/Paseo, not Claude Code. Plugin hooks, slash commands, and
custom tools are unavailable.

**Decision:** Copy the portable SKILL.md instruction files from the official
ECC and Ponytail repositories into `docs/skills/<origin>/<skill>/SKILL.md`.
Document plugin-only features as limitations in SKILLS_REGISTRY.md.

**Rationale:** Preserves the mandatory engineering skills (ECC discipline,
Ponytail simplicity) while being honest about what the runtime supports.

**Consequences:** `/tdd`, `/security`, `/verify`, `/ponytail-review`, etc. are
not active as commands. Agents apply the skills manually per SKILL_USAGE_POLICY.md.

## ADR-005: Phase 0 is preparation only; no RAG application code

**Context:** The user's Phase 0 document defines Phase 0 as engineering foundation,
skills, and environment setup. PLAN.md Phase 1 is the runnable skeleton;
PLAN.md Phase 3 is ingestion.

**Decision:** Do not implement ingestion, parsing, chunking, URL fetching,
embeddings, or retrieval in Phase 0. Only create the foundation, skills, and
verification scaffolding.

**Rationale:** Phase ordering must be preserved per PLAN.md and the user's
Phase 0 instructions. Ingestion belongs in Phase 3.

**Consequences:** No document or URL ingestion code exists yet. Health/readiness
endpoints are the only application surface.
