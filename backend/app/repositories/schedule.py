from datetime import datetime
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.foundation import AuthSession, CourseSession, Enrollment, User


def authenticated_user(db: Session, digest: str, now: datetime):
    return db.scalar(
        select(User)
        .join(AuthSession)
        .where(AuthSession.token_hash == digest, AuthSession.expires_at > now)
    )


def visible_sessions(user: User):
    query = select(CourseSession, User).join(User, User.id == CourseSession.trainer_id)
    if user.role == "trainer":
        return query.where(CourseSession.trainer_id == user.id)
    return query.join(Enrollment, Enrollment.session_id == CourseSession.id).where(
        Enrollment.student_id == user.id
    )


def enrolled_students(db: Session, session_id: UUID):
    return db.scalars(select(Enrollment.student_id).where(Enrollment.session_id == session_id))
