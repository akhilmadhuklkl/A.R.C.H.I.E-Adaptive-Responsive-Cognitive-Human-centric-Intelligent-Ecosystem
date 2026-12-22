"""Establish the initial migration baseline without storing personal data."""

from collections.abc import Sequence

revision: str = "20261222_0001"
down_revision: str | None = None
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """Record a baseline only. No personal-data tables are created."""
    pass


def downgrade() -> None:
    """Remove the baseline marker if the initial migration is rolled back."""
    pass
