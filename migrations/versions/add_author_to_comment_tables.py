"""add author to comment tables

Revision ID: add_author_to_comment_tables
Revises: fc08070eda89
Create Date: 2026-04-26 00:00:00.000000

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision: str = "add_author_to_comment_tables"
down_revision: Union[str, Sequence[str], None] = "fc08070eda89"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column(
        "post_comments",
        sa.Column("author", postgresql.UUID(as_uuid=True), nullable=True),
    )
    op.create_foreign_key(
        "fk_post_comments_author_users",
        "post_comments",
        "users",
        ["author"],
        ["id"],
    )
    op.add_column(
        "post_comment_replies",
        sa.Column("author", postgresql.UUID(as_uuid=True), nullable=True),
    )
    op.create_foreign_key(
        "fk_post_comment_replies_author_users",
        "post_comment_replies",
        "users",
        ["author"],
        ["id"],
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_constraint(
        "fk_post_comment_replies_author_users",
        "post_comment_replies",
        type_="foreignkey",
    )
    op.drop_column("post_comment_replies", "author")
    op.drop_constraint(
        "fk_post_comments_author_users", "post_comments", type_="foreignkey"
    )
    op.drop_column("post_comments", "author")
