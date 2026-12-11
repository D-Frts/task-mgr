"""altera coluna name de task_list para VARCHAR 50

Revision ID: 1a94abdb24cf
Revises: c5c3d65a7cbd
Create Date: 2026-12-10 16:11:22.154186

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '1a94abdb24cf'
down_revision: Union[str, Sequence[str], None] = 'c5c3d65a7cbd'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
  with op.batch_alter_table("task_list") as batch_op:
    batch_op.alter_column(
        "name",
        existing_type=sa.String(length=100),  # ajuste para o tamanho anterior
        type_=sa.String(length=50),
        existing_nullable=False,  # ajuste conforme o schema atual
    )


def downgrade() -> None:
  with op.batch_alter_table("task_list") as batch_op:
    batch_op.alter_column(
        "name",
        existing_type=sa.String(length=50),
        type_=sa.String(length=100),  # ajuste para o tamanho anterior
        existing_nullable=False,
    )
