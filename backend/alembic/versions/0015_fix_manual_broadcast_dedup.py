"""allow multiple manual broadcast notifications per drive

Revision ID: 0015_fix_manual_broadcast_dedup
Revises: 0014_seed_admin_officer
Create Date: 2026-12-02 19:25:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '0015_fix_manual_broadcast_dedup'
down_revision: Union[str, None] = '0014_seed_admin_officer'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.execute(
        "ALTER TABLE notifications DROP CONSTRAINT IF EXISTS uq_notifications_dedup;"
    )
    op.create_index(
        "uq_notifications_dedup_non_manual",
        "notifications",
        ["user_id", "notification_type", "reference_id"],
        unique=True,
        postgresql_where=sa.text("notification_type != 'MANUAL_BROADCAST'"),
        if_not_exists=True,
    )


def downgrade() -> None:
    op.drop_index(
        "uq_notifications_dedup_non_manual",
        table_name="notifications",
        if_exists=True,
    )
    op.create_unique_constraint(
        "uq_notifications_dedup",
        "notifications",
        ["user_id", "notification_type", "reference_id"],
    )
