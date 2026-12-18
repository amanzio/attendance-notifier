from datetime import UTC, datetime

from fastapi import HTTPException

from app.models.foundation import CourseSession, Notification
from app.repositories.schedule import enrolled_students, visible_sessions
from app.schemas.contracts import Session, StudentSummary


def session_view(course, trainer):
    return Session(
        trainer=StudentSummary.model_validate(trainer, from_attributes=True),
        **{key: getattr(course, key) for key in Session.model_fields if key != "trainer"},
    )


def find_session(db, user, session_id, *, edit=False):
    if edit and user.role != "trainer":
        raise HTTPException(403, "Action réservée au formateur")
    query = visible_sessions(user).where(CourseSession.id == session_id)
    if edit:
        query = query.with_for_update(of=CourseSession)
    row = db.execute(query).one_or_none()
    if row is None:
        raise HTTPException(404, "Séance introuvable")
    return row


def update_session(course, patch):
    changes = patch.model_dump(exclude_unset=True)
    if changes.keys() - {"on_site_required", "declaration_deadline"}:
        raise HTTPException(422, "Champ hors planning")
    if course.status == "cancelled":
        raise HTTPException(409, {"code": "session_cancelled", "message": "Séance annulée"})
    if patch.declaration_deadline and patch.declaration_deadline > course.starts_at:
        raise HTTPException(422, "Échéance après le début du cours")
    if patch.on_site_required and course.mode == "remote":
        raise HTTPException(409, {"code": "incompatible_mode", "message": "Séance à distance"})
    for key, value in changes.items():
        setattr(course, key, value)


def cancel_session(db, course):
    if course.status == "cancelled":
        return
    course.status = "cancelled"
    now = datetime.now(UTC)
    for student_id in enrolled_students(db, course.id):
        db.add(
            Notification(
                session_id=course.id,
                recipient_id=student_id,
                kind="session_cancelled",
                created_at=now,
            )
        )
