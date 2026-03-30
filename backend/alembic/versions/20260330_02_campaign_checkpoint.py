"""add checkpoint fields to campaigns

Revision ID: 20260330_02
Revises: 20260330_01
Create Date: 2026-03-30
"""
from alembic import op
import sqlalchemy as sa

revision = "20260330_02"
down_revision = "20260330_01"
branch_labels = None
depends_on = None


def upgrade():
    op.add_column("campaigns", sa.Column("checkpoint_video_id", sa.String(), nullable=True))
    op.add_column("campaigns", sa.Column("checkpoint_initialized", sa.Boolean(), nullable=True, server_default="false"))


def downgrade():
    op.drop_column("campaigns", "checkpoint_initialized")
    op.drop_column("campaigns", "checkpoint_video_id")
