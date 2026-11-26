"""add level to courses

Revision ID: b834afc10265
Revises: dcd9bba88db0
"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = 'b834afc10265'
down_revision: Union[str, Sequence[str], None] = 'dcd9bba88db0'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column(
        "courses",
        sa.Column(
            "level",
            sa.Text(),
            server_default=sa.text("'beginner'"),
            nullable=False,
        ),
    )


def downgrade() -> None:
    op.drop_column("courses", "level")
