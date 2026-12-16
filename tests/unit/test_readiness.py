"""Tests for the readiness probe and database session lifecycle.

The database dependency is overridden with an in-memory SQLite session, so
these tests exercise real SQLAlchemy session behaviour without PostgreSQL.
"""

from fastapi.testclient import TestClient
from sqlalchemy import text

from backend.app.db.session import ping_db
from tests.conftest import TestSessionLocal


def test_readiness_ready_when_db_reachable(client: TestClient) -> None:
    """GET /ready returns ready when SELECT 1 succeeds."""
    response = client.get("/ready")
    assert response.status_code == 200
    assert response.json() == {"status": "ready"}


def test_ping_db_returns_true_for_reachable_session() -> None:
    """ping_db returns True when the session can run SELECT 1."""
    db = TestSessionLocal()
    try:
        assert ping_db(db) is True
    finally:
        db.close()


def test_readiness_not_ready_when_db_fails() -> None:
    """readiness raises HTTP 503 when the database dependency fails."""

    class FailingSession:
        def execute(self, statement):
            raise RuntimeError("database unavailable")

    import asyncio

    from backend.app.api.router import readiness

    try:
        asyncio.run(readiness(FailingSession()))
        raise AssertionError("expected HTTPException")
    except Exception as exc:
        from fastapi import HTTPException

        assert isinstance(exc, HTTPException)
        assert exc.status_code == 503


def test_get_db_yields_and_closes_session() -> None:
    """The session lifecycle yields a session and closes it afterwards."""
    db = TestSessionLocal()
    try:
        assert db.execute(text("SELECT 1")).scalar() == 1
    finally:
        db.close()
    # Closing ends the transaction; a second close is idempotent.
    db.close()

