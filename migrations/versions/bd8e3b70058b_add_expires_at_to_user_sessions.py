"""add_expires_at_to_user_sessions

Revision ID: bd8e3b70058b
Revises: add_author_to_comment_tables
Create Date: 2026-04-29 14:08:38.053195

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "bd8e3b70058b"
down_revision: Union[str, Sequence[str], None] = "add_author_to_comment_tables"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column(
        "user_sessions",
        sa.Column(
            "expires_at",
            sa.DateTime(),
            nullable=False,
            server_default=sa.text("CURRENT_TIMESTAMP"),
        ),
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column("user_sessions", "expires_at")
