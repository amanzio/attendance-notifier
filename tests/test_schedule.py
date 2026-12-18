from datetime import UTC, datetime, timedelta
from uuid import uuid4

import pytest
from fastapi import HTTPException
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session

from app.db.session import Base
from app.models.foundation import CourseSession, Enrollment, Notification, User
from app.routers.schedule import cancel, edit, schedule
from app.schemas.contracts import SessionPatch


@pytest.fixture
def planning():
    engine = create_engine("sqlite://")
    Base.metadata.create_all(engine)
    with Session(engine) as db:
        trainer, student, other = [
            User(
                id=uuid4(),
                email=f"{i}@example.org",
                first_name="Test",
                last_name="Lot",
                role=role,
                password_hash="$argon2id$synthetic",
            )
            for i, role in enumerate(["trainer", "student", "trainer"])
        ]
        start = datetime(2027, 1, 1, 10, tzinfo=UTC)
        course = CourseSession(
            id=uuid4(),
            trainer_id=trainer.id,
            title="Cours",
            mode="on_site",
            starts_at=start,
            ends_at=start + timedelta(hours=1),
        )
        db.add_all(
            [
                trainer,
                student,
                other,
                course,
                Enrollment(session_id=course.id, student_id=student.id),
            ]
        )
        db.flush()
        yield db, trainer, student, other, course


def test_schedule_scope_and_boundaries(planning):
    db, trainer, student, other, course = planning
    start = course.starts_at
    for user in [student, trainer, other]:
        page = schedule(start, course.ends_at, db, user)
        assert [item.id for item in page.items] == ([] if user == other else [course.id])
    assert not schedule(start - timedelta(days=1), start, db, student).items


def test_trainer_settings(planning):
    db, trainer, student, other, course = planning
    patch = SessionPatch(on_site_required=True, declaration_deadline=course.starts_at)
    for user, status in [(student, 403), (other, 404)]:
        with pytest.raises(HTTPException) as error:
            edit(course.id, patch, db, user)
        assert error.value.status_code == status
    assert edit(course.id, patch, db, trainer).on_site_required
    assert course.declaration_deadline == course.starts_at
    with pytest.raises(HTTPException) as error:
        edit(course.id, SessionPatch(declaration_deadline=course.ends_at), db, trainer)
    assert error.value.status_code == 422


def test_cancellation_once(planning):
    db, trainer, student, _, course = planning
    for _ in range(2):
        assert cancel(course.id, db, trainer).status == "cancelled"
    notice = db.scalars(select(Notification)).one()
    assert notice.recipient_id == student.id and notice.kind == "session_cancelled"
    with pytest.raises(HTTPException) as error:
        edit(course.id, SessionPatch(on_site_required=True), db, trainer)
    assert error.value.status_code == 409
