"""decision probabilities (D131, phase 1)

Revision ID: 0008
Revises: 0007
Create Date: 2026-12-10 12:00:00

Additive. No foreign key: a restore of an older dump never depends on this table (27/11).
"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql


revision: str = "0008"
down_revision: Union[str, Sequence[str], None] = "0007"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "decision_probabilities",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("decided_on", sa.Date(), nullable=False),
        sa.Column("match_id", sa.Integer(), nullable=False),
        sa.Column("market", sa.String(16), nullable=False),
        sa.Column("prob", sa.Float(), nullable=False),
        sa.Column("source", sa.String(16), nullable=False),
        sa.Column("p_hermes", sa.Float()),
        sa.Column("p_lightgbm", sa.Float()),
        sa.Column("p_market", sa.Float()),
        sa.Column("market_captured_at", sa.DateTime(timezone=True)),
        sa.Column("scenarios", postgresql.JSONB()),
        sa.Column("engine_version", sa.String(16), nullable=False),
        sa.Column("decided_at", sa.DateTime(timezone=True), nullable=False),
        sa.UniqueConstraint("decided_on", "match_id", "market", "engine_version", name="uq_decision_day"),
        sa.CheckConstraint("prob >= 0 AND prob <= 1", name="ck_decision_prob"),
        sa.CheckConstraint("source IN ('market','adjusted','hermes','lightgbm','derived')", name="ck_decision_source"),
    )
    op.create_index("ix_decision_match", "decision_probabilities", ["match_id"])


def downgrade() -> None:
    op.drop_index("ix_decision_match", table_name="decision_probabilities")
    op.drop_table("decision_probabilities")
