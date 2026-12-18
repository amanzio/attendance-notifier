from datetime import UTC, datetime
from hashlib import sha256
from secrets import compare_digest
from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query, Request
from pydantic import AwareDatetime
from sqlalchemy.orm import Session as DatabaseSession

from app.db.session import session_factory
from app.models.foundation import CourseSession, User
from app.repositories.schedule import authenticated_user, visible_sessions
from app.schemas.contracts import Account, Page, Session, SessionPatch
from app.services.schedule import cancel_session, find_session, session_view, update_session

router = APIRouter(prefix="/sessions", tags=["planning"])


def connection():
    with session_factory().begin() as db:
        yield db


Database = Annotated[DatabaseSession, Depends(connection, scope="function")]


def current_user(request: Request, db: Database):
    token = request.cookies.get("session")
    if not token:
        raise HTTPException(401, "Connexion requise")
    user = authenticated_user(db, sha256(token.encode()).hexdigest(), datetime.now(UTC))
    if user is None:
        raise HTTPException(401, "Session expirée")
    if request.method != "GET":
        cookie = request.cookies.get("XSRF-TOKEN", "")
        if not cookie or not compare_digest(
            cookie.encode(), request.headers.get("X-XSRF-TOKEN", "").encode()
        ):
            raise HTTPException(403, "Protection XSRF")
    return user


CurrentUser = Annotated[User, Depends(current_user)]


@router.get("")
def schedule(
    start: Annotated[AwareDatetime, Query(alias="from")],
    end: Annotated[AwareDatetime, Query(alias="to")],
    db: Database,
    user: CurrentUser,
    limit: Annotated[int, Query(ge=1, le=100)] = 50,
    offset: Annotated[int, Query(ge=0)] = 0,
) -> Page[Session]:
    if start >= end:
        raise HTTPException(422, "Intervalle invalide")
    query = (
        visible_sessions(user)
        .where(CourseSession.starts_at >= start, CourseSession.starts_at < end)
        .order_by(CourseSession.starts_at, CourseSession.id)
    )
    rows = db.execute(query.offset(offset).limit(limit + 1)).all()
    return Page(
        items=[session_view(*row) for row in rows[:limit]],
        next_offset=offset + limit if len(rows) > limit else None,
    )


@router.get("/{session_id}")
def detail(session_id: UUID, db: Database, user: CurrentUser) -> Session:
    return session_view(*find_session(db, user, session_id))


@router.patch("/{session_id}")
def edit(session_id: UUID, patch: SessionPatch, db: Database, user: CurrentUser) -> Session:
    course, trainer = find_session(db, user, session_id, edit=True)
    update_session(course, patch)
    return session_view(course, trainer)


@router.put("/{session_id}/cancellation")
def cancel(session_id: UUID, db: Database, user: CurrentUser) -> Session:
    course, trainer = find_session(db, user, session_id, edit=True)
    cancel_session(db, course)
    return session_view(course, trainer)


def account(user: CurrentUser) -> Account:
    return Account.model_validate(user, from_attributes=True)
