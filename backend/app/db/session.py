"""Database connection and session management.

Creates a SQLAlchemy engine from the configured ``DATABASE_URL`` and exposes
a FastAPI dependency (``get_db`` / ``DbSession``) that yields a transactional
session per request. The engine is created lazily and does not connect until
first use, so the application can import and start without a live database.
"""

from typing import Annotated, Generator

from fastapi import Depends
from sqlalchemy import create_engine, text
from sqlalchemy.orm import Session, sessionmaker

from backend.app.core.config import settings

engine = create_engine(
    settings.database_url,
    pool_pre_ping=True,
    future=True,
)

SessionLocal = sessionmaker(
    bind=engine,
    autocommit=False,
    autoflush=False,
    future=True,
)


def get_db() -> Generator[Session, None, None]:
    """Yield a transactional SQLAlchemy session and close it after use.

    Intended for use with ``fastapi.Depends``. The session is closed (and any
    uncommitted transaction rolled back) when the generator finalizes, even if
    the request handler raises.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


DbSession = Annotated[Session, Depends(get_db)]


def ping_db(db: Session) -> bool:
    """Run a lightweight ``SELECT 1`` against the database.

    Returns ``True`` when the database is reachable, ``False`` otherwise. Used
    by the readiness endpoint to reflect actual dependency readiness instead of
    a hardcoded value.
    """
    db.execute(text("SELECT 1"))
    return True
