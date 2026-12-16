"""Phase 1 baseline migration.

Establishes the Alembic revisions chain for the application. Phase 1
deliberately creates no concrete domain tables: users, roles, sources,
chunks and related models are introduced in later phases (authentication
in Phase 2, ingestion in Phase 3) together with their own Alembic
revisions.

Running ``alembic upgrade head`` applies this baseline and records the
revision in the ``alembic_version`` table, proving the migrations chain
applies cleanly against the configured database.

Revises:
    (none) - initial baseline
Create Date:
    2026-12-16
"""

from typing import Sequence, Union

revision: str = "0001_initial_schema"
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Phase 1 baseline: no schema changes, establishes the revision chain."""
    pass


def downgrade() -> None:
    """Remove the baseline revision (returns the database to a pre-migration state)."""
    pass
