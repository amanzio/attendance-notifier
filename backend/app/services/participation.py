from datetime import UTC, datetime

from fastapi import HTTPException

from app.models.foundation import Participation
from app.repositories.participation import declaration, past_sessions, student_session
from app.schemas.contracts import EffectiveAttendance, HistoryEntry, Page, ParticipationInput
from app.schemas.contracts import Participation as ParticipationView
from app.services.schedule import session_view


def check_student(user):
    if user.role != "student":
        raise HTTPException(403, "Accès étudiant uniquement")


def participation(db, user, session_id, data: ParticipationInput | None = None):
    check_student(user)
    course = student_session(db, user.id, session_id, lock=data is not None)
    if course is None:
        raise HTTPException(404, "Séance introuvable")
    row = declaration(db, user.id, session_id)
    if data is not None:
        now = datetime.now(UTC)
        if course.status == "cancelled":
            raise HTTPException(409, {"code": "session_cancelled", "message": "Séance annulée."})
        if now >= (course.declaration_deadline or course.starts_at):
            raise HTTPException(
                409, {"code": "declaration_closed", "message": "Échéance dépassée."}
            )
        if data.choice == "remote" and course.on_site_required:
            raise HTTPException(
                409, {"code": "remote_disallowed", "message": "Présentiel obligatoire."}
            )
        if row is None:
            row = Participation(session_id=session_id, student_id=user.id)
            db.add(row)
        if row.choice != data.choice or row.absence_reason != data.absence_reason:
            row.choice = data.choice
            row.absence_reason = data.absence_reason
            row.updated_at = now
    return ParticipationView.model_validate(row, from_attributes=True) if row else None


def history(db, user, offset, limit):
    check_student(user)
    rows = past_sessions(db, user, datetime.now(UTC), offset, limit + 1)
    return Page[HistoryEntry](
        items=[
            HistoryEntry(
                session=session_view(course, trainer),
                participation=ParticipationView.model_validate(choice, from_attributes=True)
                if choice
                else None,
                effective_attendance=EffectiveAttendance.model_validate(
                    actual, from_attributes=True
                )
                if actual
                else None,
            )
            for course, trainer, choice, actual in rows[:limit]
        ],
        next_offset=offset + limit if len(rows) > limit else None,
    )
