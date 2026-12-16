"""SQLAlchemy declarative base for all domain models."""

from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    """Base class for all SQLAlchemy domain models.

    Phase 1 establishes the SQLAlchemy base and the Alembic migrations chain.
    No concrete domain tables exist yet: users, roles, sources, chunks and
    related models are added in later phases (authentication in Phase 2,
    ingestion in Phase 3) together with their own Alembic revisions.

    Keeping this intentionally empty avoids pre-empting the Phase 2 data
    model while giving later phases a single, versioned metadata target.
    """


__all__ = ["Base"]
