"""Creata a new column named hlo

Revision ID: 886a08ebbdfc
Revises: 6a62472e6938
Create Date: 2026-01-20 17:32:19.099307

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '886a08ebbdfc'
down_revision: Union[str, Sequence[str], None] = '6a62472e6938'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('users' , sa.Column('hlo' , sa.String() , nullable = True))


def downgrade() -> None:
    op.drop_column('users' , 'hlo')
