"""Tests for database session lifecycle helpers."""

from sqlalchemy import text

from backend.app.db.session import ping_db
from tests.conftest import TestSessionLocal


def test_session_creates_and_executes() -> None:
    """A test session can run a query against the in-memory database."""
    db = TestSessionLocal()
    try:
        assert db.execute(text("SELECT 1")).scalar() == 1
    finally:
        db.close()


def test_ping_db_returns_true(db_session) -> None:
    """ping_db returns True against a live session."""
    assert ping_db(db_session) is True
