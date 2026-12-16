"""API route registration (version 1).

Registers the foundational routes (root, health, readiness) on a single
``APIRouter`` so later phases can add versioned route modules (auth,
sources, ingestion, retrieval, evaluation) without touching the application
bootstrap. Routes are mounted at the root path in Phase 1; a version
prefix is introduced when the first versioned route group is added.
"""

from fastapi import APIRouter, HTTPException

from backend.app.db.session import DbSession, ping_db

api_router = APIRouter()


@api_router.get("/", tags=["root"])
async def root() -> dict[str, object]:
    """Application root. Returns identity and current phase."""
    return {
        "name": "Technical Intelligence RAG",
        "version": "0.1.0",
        "phase": "1",
    }


@api_router.get("/health", tags=["health"])
async def health() -> dict[str, str]:
    """Liveness probe. Returns 200 when the application is running."""
    return {"status": "ok"}


@api_router.get("/ready", tags=["health"])
async def readiness(db: DbSession) -> dict[str, str]:
    """Readiness probe.

    Returns 200 when the application can reach its database dependency
    (``SELECT 1`` succeeds), 503 otherwise. Readiness reflects actual
    dependency state rather than a hardcoded value.
    """
    try:
        ping_db(db)
    except Exception as exc:  # noqa: BLE001 - translate any DB failure to 503
        raise HTTPException(status_code=503, detail="database not ready") from exc
    return {"status": "ready"}
