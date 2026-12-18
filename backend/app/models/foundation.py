from datetime import datetime
from uuid import UUID, uuid4

from sqlalchemy import (
    CheckConstraint,
    DateTime,
    ForeignKey,
    ForeignKeyConstraint,
    Index,
    String,
    text,
)
from sqlalchemy.orm import Mapped, mapped_column

from app.db.session import Base


class User(Base):
    __tablename__ = "users"
    __table_args__ = (
        CheckConstraint("role IN ('student','trainer')", name="user_role"),
        CheckConstraint("email = lower(trim(email)) AND email <> ''", name="normalized_email"),
        CheckConstraint("password_hash LIKE '$argon2id$%'", name="argon2id_hash"),
    )
    id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4)
    email: Mapped[str] = mapped_column(unique=True)
    first_name: Mapped[str]
    last_name: Mapped[str]
    password_hash: Mapped[str]
    role: Mapped[str]


class AuthSession(Base):
    __tablename__ = "auth_sessions"
    token_hash: Mapped[str] = mapped_column(primary_key=True)
    user_id: Mapped[UUID] = mapped_column(ForeignKey("users.id"))
    expires_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))


class CourseSession(Base):
    __tablename__ = "course_sessions"
    __table_args__ = (
        CheckConstraint("ends_at > starts_at", name="session_interval"),
        CheckConstraint("declaration_deadline <= starts_at", name="deadline_before_start"),
        CheckConstraint("mode IN ('on_site','remote')", name="session_mode"),
        CheckConstraint("status IN ('scheduled','cancelled')", name="session_status"),
        CheckConstraint("NOT on_site_required OR mode = 'on_site'", name="required_mode"),
        CheckConstraint("on_site_threshold_percent BETWEEN 0 AND 100", name="threshold_range"),
        Index("ix_trainer_schedule", "trainer_id", "starts_at"),
    )
    id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4)
    trainer_id: Mapped[UUID] = mapped_column(ForeignKey("users.id"))
    title: Mapped[str]
    starts_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    ends_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    mode: Mapped[str]
    status: Mapped[str] = mapped_column(server_default="scheduled")
    on_site_required: Mapped[bool] = mapped_column(server_default=text("false"))
    on_site_threshold_percent: Mapped[int] = mapped_column(server_default="50")
    declaration_deadline: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    mode_confirmed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    meeting_url: Mapped[str | None]
    location: Mapped[str | None]


class Enrollment(Base):
    __tablename__ = "enrollments"
    __table_args__ = (Index("ix_student_schedule", "student_id", "session_id"),)
    session_id: Mapped[UUID] = mapped_column(ForeignKey("course_sessions.id"), primary_key=True)
    student_id: Mapped[UUID] = mapped_column(ForeignKey("users.id"), primary_key=True)


def enrollment_reference() -> ForeignKeyConstraint:
    return ForeignKeyConstraint(
        ["session_id", "student_id"], ["enrollments.session_id", "enrollments.student_id"]
    )


class Participation(Base):
    __tablename__ = "participations"
    __table_args__ = (
        enrollment_reference(),
        CheckConstraint("choice IN ('on_site','remote','absent')", name="participation_choice"),
        CheckConstraint("absence_reason IS NULL OR choice = 'absent'", name="absence_only"),
    )
    session_id: Mapped[UUID] = mapped_column(primary_key=True)
    student_id: Mapped[UUID] = mapped_column(primary_key=True)
    choice: Mapped[str]
    absence_reason: Mapped[str | None] = mapped_column(String(500))
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))


class EffectiveAttendance(Base):
    __tablename__ = "effective_attendances"
    __table_args__ = (
        enrollment_reference(),
        CheckConstraint("choice IN ('on_site','remote','absent')", name="attendance_choice"),
    )
    session_id: Mapped[UUID] = mapped_column(primary_key=True)
    student_id: Mapped[UUID] = mapped_column(primary_key=True)
    choice: Mapped[str]
    recorded_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))


class Notification(Base):
    __tablename__ = "notifications"
    __table_args__ = (
        CheckConstraint(
            "kind IN ('mode_changed','on_site_confirmed','session_cancelled','declaration_reminder')",
            name="notification_kind",
        ),
        CheckConstraint("mode IN ('on_site','remote')", name="notification_mode"),
        Index("ix_recipient_date", "recipient_id", "created_at"),
        Index(
            "uq_reminder",
            "session_id",
            "recipient_id",
            unique=True,
            postgresql_where=text("kind = 'declaration_reminder'"),
        ),
    )
    id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4)
    session_id: Mapped[UUID] = mapped_column(ForeignKey("course_sessions.id"))
    recipient_id: Mapped[UUID] = mapped_column(ForeignKey("users.id"))
    kind: Mapped[str]
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    read_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    mode: Mapped[str | None]
