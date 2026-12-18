from datetime import UTC, datetime, timedelta
from uuid import uuid4

import pytest
from fastapi import HTTPException
from sqlalchemy import select
from test_schedule import planning  # noqa: F401

from app.models.foundation import Participation, User
from app.routers.participation import read_choice, read_history, save_choice
from app.schemas.contracts import ParticipationInput


def test_private_declaration_and_history(planning):
    db, trainer, student, _, course = planning
    course.starts_at = datetime.now(UTC) + timedelta(days=1)
    course.ends_at = course.starts_at + timedelta(hours=1)
    assert read_choice(course.id, db, student) is None
    for choice in ["remote", "absent", "on_site", "absent"]:
        data = ParticipationInput(
            choice=choice, absence_reason="Exemple" if choice == "absent" else None
        )
        assert save_choice(course.id, data, db, student).choice == choice
    record = db.scalars(select(Participation)).one()
    for other in [trainer, User(id=uuid4(), role="student")]:
        with pytest.raises(HTTPException) as error:
            read_choice(course.id, db, other)
        assert error.value.status_code in (403, 404)
    assert not read_history(db, student).items
    course.starts_at -= timedelta(days=2)
    course.ends_at -= timedelta(days=2)
    record.updated_at = course.starts_at - timedelta(hours=1)
    assert read_history(db, student).items[0].participation.absence_reason == "Exemple"


def test_restrictions(planning):
    db, _, student, _, course = planning
    course.starts_at = datetime.now(UTC) + timedelta(days=1)
    course.on_site_required = True
    with pytest.raises(HTTPException, match="remote_disallowed"):
        save_choice(course.id, ParticipationInput(choice="remote"), db, student)
    data = ParticipationInput(choice="absent")
    assert save_choice(course.id, data, db, student).absence_reason is None
    course.declaration_deadline = datetime.now(UTC)
    with pytest.raises(HTTPException, match="declaration_closed"):
        save_choice(course.id, data, db, student)
    course.status = "cancelled"
    with pytest.raises(HTTPException, match="session_cancelled"):
        save_choice(course.id, data, db, student)
