"""rename_userprofiles_user_to_user_id

Revision ID: 678222079709
Revises: bd8e3b70058b
Create Date: 2026-04-29 14:13:28.790976

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '678222079709'
down_revision: Union[str, Sequence[str], None] = 'bd8e3b70058b'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.alter_column('userprofiles', 'user', new_column_name='user_id')


def downgrade() -> None:
    """Downgrade schema."""
    op.alter_column('userprofiles', 'user_id', new_column_name='user')
