from datetime import UTC, datetime, timedelta
from hashlib import sha256
from secrets import token_urlsafe

from cryptography.exceptions import InvalidKey
from cryptography.hazmat.primitives.kdf.argon2 import Argon2id
from fastapi import APIRouter, HTTPException, Request, Response
from sqlalchemy import delete, select

from app.models.foundation import AuthSession, User
from app.routers.schedule import CurrentUser, Database
from app.schemas.contracts import Account, Login

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/login")
def login(data: Login, request: Request, response: Response, db: Database) -> Account:
    origin = request.headers.get("origin")
    if origin and origin != str(request.base_url).rstrip("/"):
        raise HTTPException(403, "Origine refusée")
    user = db.scalar(select(User).where(User.email == data.email.strip().lower()))
    invalid = HTTPException(401, "Identifiants incorrects")
    if not user:
        raise invalid
    try:
        Argon2id.verify_phc_encoded(data.password.get_secret_value().encode(), user.password_hash)
    except (InvalidKey, ValueError):
        raise invalid from None
    token = token_urlsafe(32)
    db.add(
        AuthSession(
            user_id=user.id,
            token_hash=sha256(token.encode()).hexdigest(),
            expires_at=datetime.now(UTC) + timedelta(hours=8),
        )
    )
    secure = request.url.scheme == "https"
    response.set_cookie("session", token, max_age=28800, httponly=True, secure=secure, path="/api")
    response.set_cookie("XSRF-TOKEN", token_urlsafe(32), max_age=28800, secure=secure)
    return Account.model_validate(user, from_attributes=True)


@router.post("/logout", status_code=204)
def logout(request: Request, response: Response, db: Database, user: CurrentUser) -> None:
    digest = sha256(request.cookies["session"].encode()).hexdigest()
    db.execute(
        delete(AuthSession).where(AuthSession.token_hash == digest, AuthSession.user_id == user.id)
    )
    response.delete_cookie("session", path="/api")
    response.delete_cookie("XSRF-TOKEN")
