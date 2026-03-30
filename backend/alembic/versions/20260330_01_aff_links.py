"""Add aff_links table for auto comment affiliate links.

Revision ID: 20260330_01
Revises: 20260329_07
Create Date: 2026-03-30 13:15:00
"""

from __future__ import annotations

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql


revision = "20260330_01"
down_revision = "20260329_07"
branch_labels = None
depends_on = None


def _inspector(bind):
    return sa.inspect(bind)


def _has_table(bind, table_name: str) -> bool:
    return _inspector(bind).has_table(table_name)


def _uuid_type(bind):
    return postgresql.UUID(as_uuid=True) if bind.dialect.name == "postgresql" else sa.Uuid()


def upgrade() -> None:
    bind = op.get_bind()
    if _has_table(bind, "aff_links"):
        return

    op.create_table(
        "aff_links",
        sa.Column("id", _uuid_type(bind), primary_key=True),
        sa.Column("url", sa.String(), nullable=False),
        sa.Column("text_template", sa.String(), nullable=False, server_default="Shop đây nè 👉"),
        sa.Column("is_active", sa.Boolean(), server_default=sa.text("true"), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
    )


def downgrade() -> None:
    op.drop_table("aff_links")
