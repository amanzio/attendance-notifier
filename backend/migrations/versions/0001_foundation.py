"""Create the shared attendance schema."""

import sqlalchemy as sa
from alembic import op

revision = "0001_foundation"
down_revision = None


def upgrade() -> None:
    op.create_table(
        "users",
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column("email", sa.String(), nullable=False),
        sa.Column("first_name", sa.String(), nullable=False),
        sa.Column("last_name", sa.String(), nullable=False),
        sa.Column("password_hash", sa.String(), nullable=False),
        sa.Column("role", sa.String(), nullable=False),
        sa.CheckConstraint("email = lower(trim(email)) AND email <> ''", name="normalized_email"),
        sa.CheckConstraint("password_hash LIKE '$argon2id$%'", name="argon2id_hash"),
        sa.CheckConstraint("role IN ('student','trainer')", name="user_role"),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("email"),
    )
    op.create_table(
        "auth_sessions",
        sa.Column("token_hash", sa.String(), nullable=False),
        sa.Column("user_id", sa.Uuid(), nullable=False),
        sa.Column("expires_at", sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(
            ["user_id"],
            ["users.id"],
        ),
        sa.PrimaryKeyConstraint("token_hash"),
    )
    op.create_table(
        "course_sessions",
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column("trainer_id", sa.Uuid(), nullable=False),
        sa.Column("title", sa.String(), nullable=False),
        sa.Column("starts_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("ends_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("mode", sa.String(), nullable=False),
        sa.Column("status", sa.String(), server_default="scheduled", nullable=False),
        sa.Column(
            "on_site_required", sa.Boolean(), server_default=sa.text("false"), nullable=False
        ),
        sa.Column("on_site_threshold_percent", sa.Integer(), server_default="50", nullable=False),
        sa.Column("declaration_deadline", sa.DateTime(timezone=True), nullable=True),
        sa.Column("mode_confirmed_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("meeting_url", sa.String(), nullable=True),
        sa.Column("location", sa.String(), nullable=True),
        sa.CheckConstraint("NOT on_site_required OR mode = 'on_site'", name="required_mode"),
        sa.CheckConstraint("mode IN ('on_site','remote')", name="session_mode"),
        sa.CheckConstraint("status IN ('scheduled','cancelled')", name="session_status"),
        sa.CheckConstraint("declaration_deadline <= starts_at", name="deadline_before_start"),
        sa.CheckConstraint("ends_at > starts_at", name="session_interval"),
        sa.CheckConstraint("on_site_threshold_percent BETWEEN 0 AND 100", name="threshold_range"),
        sa.ForeignKeyConstraint(
            ["trainer_id"],
            ["users.id"],
        ),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(
        "ix_trainer_schedule", "course_sessions", ["trainer_id", "starts_at"], unique=False
    )
    op.create_table(
        "enrollments",
        sa.Column("session_id", sa.Uuid(), nullable=False),
        sa.Column("student_id", sa.Uuid(), nullable=False),
        sa.ForeignKeyConstraint(
            ["session_id"],
            ["course_sessions.id"],
        ),
        sa.ForeignKeyConstraint(
            ["student_id"],
            ["users.id"],
        ),
        sa.PrimaryKeyConstraint("session_id", "student_id"),
    )
    op.create_index(
        "ix_student_schedule", "enrollments", ["student_id", "session_id"], unique=False
    )
    op.create_table(
        "notifications",
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column("session_id", sa.Uuid(), nullable=False),
        sa.Column("recipient_id", sa.Uuid(), nullable=False),
        sa.Column("kind", sa.String(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("read_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("mode", sa.String(), nullable=True),
        sa.CheckConstraint(
            "kind IN ('mode_changed','on_site_confirmed','session_cancelled','declaration_reminder')",
            name="notification_kind",
        ),
        sa.CheckConstraint("mode IN ('on_site','remote')", name="notification_mode"),
        sa.ForeignKeyConstraint(
            ["recipient_id"],
            ["users.id"],
        ),
        sa.ForeignKeyConstraint(
            ["session_id"],
            ["course_sessions.id"],
        ),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(
        "ix_recipient_date", "notifications", ["recipient_id", "created_at"], unique=False
    )
    op.create_index(
        "uq_reminder",
        "notifications",
        ["session_id", "recipient_id"],
        unique=True,
        postgresql_where=sa.text("kind = 'declaration_reminder'"),
    )
    op.create_table(
        "effective_attendances",
        sa.Column("session_id", sa.Uuid(), nullable=False),
        sa.Column("student_id", sa.Uuid(), nullable=False),
        sa.Column("choice", sa.String(), nullable=False),
        sa.Column("recorded_at", sa.DateTime(timezone=True), nullable=False),
        sa.CheckConstraint("choice IN ('on_site','remote','absent')", name="attendance_choice"),
        sa.ForeignKeyConstraint(
            ["session_id", "student_id"],
            ["enrollments.session_id", "enrollments.student_id"],
        ),
        sa.PrimaryKeyConstraint("session_id", "student_id"),
    )
    op.create_table(
        "participations",
        sa.Column("session_id", sa.Uuid(), nullable=False),
        sa.Column("student_id", sa.Uuid(), nullable=False),
        sa.Column("choice", sa.String(), nullable=False),
        sa.Column("absence_reason", sa.String(length=500), nullable=True),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.CheckConstraint("absence_reason IS NULL OR choice = 'absent'", name="absence_only"),
        sa.CheckConstraint("choice IN ('on_site','remote','absent')", name="participation_choice"),
        sa.ForeignKeyConstraint(
            ["session_id", "student_id"],
            ["enrollments.session_id", "enrollments.student_id"],
        ),
        sa.PrimaryKeyConstraint("session_id", "student_id"),
    )


def downgrade() -> None:
    op.drop_table("participations")
    op.drop_table("effective_attendances")
    op.drop_index(
        "uq_reminder",
        table_name="notifications",
        postgresql_where=sa.text("kind = 'declaration_reminder'"),
    )
    op.drop_index("ix_recipient_date", table_name="notifications")
    op.drop_table("notifications")
    op.drop_index("ix_student_schedule", table_name="enrollments")
    op.drop_table("enrollments")
    op.drop_index("ix_trainer_schedule", table_name="course_sessions")
    op.drop_table("course_sessions")
    op.drop_table("auth_sessions")
    op.drop_table("users")
