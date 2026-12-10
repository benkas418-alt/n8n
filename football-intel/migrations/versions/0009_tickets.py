"""tickets and their legs (D134, phase 2)

Revision ID: 0009
Revises: 0008
Create Date: 2026-12-10 14:00:00

Additive. No foreign key: a restore of an older dump never depends on these tables (27/11).
"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "0009"
down_revision: Union[str, Sequence[str], None] = "0008"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "tickets",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("match_day", sa.Date(), nullable=False),
        sa.Column("generator", sa.String(16), nullable=False),
        sa.Column("tag", sa.String(8), nullable=False),
        sa.Column("name", sa.String(40)),
        sa.Column("made_on", sa.Date(), nullable=False),
        sa.Column("prob", sa.Float()),
        sa.Column("odds", sa.Float()),
        sa.Column("ev", sa.Float()),
        sa.Column("status", sa.String(16), nullable=False),
        sa.Column("state", sa.String(16)),
        sa.Column("settled_at", sa.DateTime(timezone=True)),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.UniqueConstraint("match_day", "generator", "tag", name="uq_ticket_day"),
    )
    op.create_table(
        "ticket_legs",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("ticket_id", sa.Integer(), nullable=False),
        sa.Column("position", sa.Integer(), nullable=False),
        sa.Column("match_id", sa.Integer(), nullable=False),
        sa.Column("key", sa.String(16), nullable=False),
        sa.Column("label", sa.String(120)),
        sa.Column("prob", sa.Float()),
        sa.Column("fair", sa.Float()),
        sa.Column("price", sa.Float()),
        sa.Column("price_known", sa.Boolean()),
        sa.Column("source", sa.String(16)),
        sa.Column("result", sa.SmallInteger()),
        sa.UniqueConstraint("ticket_id", "position", name="uq_ticket_leg"),
    )
    op.create_index("ix_ticket_legs_match", "ticket_legs", ["match_id"])


def downgrade() -> None:
    op.drop_index("ix_ticket_legs_match", table_name="ticket_legs")
    op.drop_table("ticket_legs")
    op.drop_table("tickets")
