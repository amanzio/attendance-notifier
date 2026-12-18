from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Query

from app.routers.schedule import CurrentUser, Database
from app.schemas.contracts import HistoryEntry, Page, Participation, ParticipationInput
from app.services.participation import history, participation

router = APIRouter(tags=["participation"])


@router.get("/sessions/{session_id}/participation/me")
def read_choice(session_id: UUID, db: Database, user: CurrentUser) -> Participation | None:
    return participation(db, user, session_id)


@router.put("/sessions/{session_id}/participation/me")
def save_choice(
    session_id: UUID, data: ParticipationInput, db: Database, user: CurrentUser
) -> Participation:
    return participation(db, user, session_id, data)


@router.get("/me/participations")
def read_history(
    db: Database,
    user: CurrentUser,
    offset: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=100)] = 50,
) -> Page[HistoryEntry]:
    return history(db, user, offset, limit)
