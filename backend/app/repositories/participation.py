from sqlalchemy import and_, select

from app.models.foundation import CourseSession, EffectiveAttendance, Enrollment, Participation
from app.repositories.schedule import visible_sessions


def student_session(db, student_id, session_id, *, lock=False):
    query = (
        select(CourseSession)
        .join(Enrollment)
        .where(CourseSession.id == session_id, Enrollment.student_id == student_id)
    )
    if lock:
        query = query.with_for_update(of=CourseSession)
    return db.scalar(query)


def declaration(db, student_id, session_id):
    return db.get(Participation, (session_id, student_id))


def past_sessions(db, student, now, offset, limit):
    query = (
        visible_sessions(student)
        .add_columns(Participation, EffectiveAttendance)
        .outerjoin(
            Participation,
            and_(
                Participation.session_id == CourseSession.id, Participation.student_id == student.id
            ),
        )
        .outerjoin(
            EffectiveAttendance,
            and_(
                EffectiveAttendance.session_id == CourseSession.id,
                EffectiveAttendance.student_id == student.id,
            ),
        )
        .where(CourseSession.ends_at <= now)
        .order_by(CourseSession.starts_at.desc(), CourseSession.id)
        .offset(offset)
        .limit(limit)
    )
    return db.execute(query).all()
