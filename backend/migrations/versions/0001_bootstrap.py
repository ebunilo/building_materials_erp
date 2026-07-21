"""Bootstrap schema — no business tables yet.

Revision ID: 0001_bootstrap
Revises:
Create Date: 2026-07-21
"""

from collections.abc import Sequence

revision: str = "0001_bootstrap"
down_revision: str | None = None
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    # Platform foundation: Alembic is wired; domain tables arrive with later stories.
    pass


def downgrade() -> None:
    pass
