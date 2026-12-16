"""Pytest configuration for the RAG-buddy project.

Provides a FastAPI ``TestClient`` whose database dependency is overridden
with a SQLAlchemy session backed by an in-memory SQLite database. This lets
the test suite exercise the session lifecycle, readiness probe and API
behaviour without requiring a live PostgreSQL instance (which is behind the
Docker blocker).
"""

from typing import Generator

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

from backend.app.db.session import get_db
from backend.app.main import app

# In-memory SQLite engine used only for tests. Each test gets a fresh
# session; the database is discarded when the process exits.
test_engine = create_engine(
    "sqlite:///:memory:",
    connect_args={"check_same_thread": False},
)
TestSessionLocal = sessionmaker(
    bind=test_engine,
    autocommit=False,
    autoflush=False,
)


def override_get_db() -> Generator[Session, None, None]:
    db = TestSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db


@pytest.fixture
def client() -> TestClient:
    """FastAPI test client with the database dependency overridden."""
    return TestClient(app)


@pytest.fixture
def db_session() -> Generator[Session, None, None]:
    """A raw SQLAlchemy session for direct database assertions."""
    db = TestSessionLocal()
    try:
        yield db
    finally:
        db.close()


@pytest.fixture
def settings():
    from backend.app.core.config import get_settings

    return get_settings()


def pytest_configure(config):
    config.addinivalue_line("markers", "integration: integration tests")
    config.addinivalue_line("markers", "security: security tests")
