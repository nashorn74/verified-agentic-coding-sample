"""Create and seed the booking schema."""

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects.postgresql import ExcludeConstraint


revision = "0002"
down_revision = "0001"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute("CREATE EXTENSION IF NOT EXISTS btree_gist WITH SCHEMA public")
    users = op.create_table(
        "users",
        sa.Column("id", sa.Text(), primary_key=True),
        sa.Column("name", sa.Text(), nullable=False),
    )
    resources = op.create_table(
        "resources",
        sa.Column("id", sa.Text(), primary_key=True),
        sa.Column("name", sa.Text(), nullable=False),
    )
    op.create_table(
        "bookings",
        sa.Column("id", sa.Text(), primary_key=True),
        sa.Column("resource_id", sa.Text(), sa.ForeignKey("resources.id"), nullable=False),
        sa.Column("user_id", sa.Text(), sa.ForeignKey("users.id"), nullable=False),
        sa.Column("start_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("end_at", sa.DateTime(timezone=True), nullable=False),
        sa.CheckConstraint("start_at < end_at", name="bookings_positive_duration"),
        ExcludeConstraint(
            ("resource_id", "="),
            (sa.text("tstzrange(start_at, end_at, '[)')"), "&&"),
            name="bookings_resource_time_excl",
        ),
    )
    op.bulk_insert(users, [{"id": "user-1", "name": "Alice"}, {"id": "user-2", "name": "Bob"}])
    op.bulk_insert(
        resources,
        [{"id": "room-a", "name": "Room A"}, {"id": "room-b", "name": "Room B"}],
    )


def downgrade() -> None:
    op.drop_table("bookings")
    op.drop_table("resources")
    op.drop_table("users")
