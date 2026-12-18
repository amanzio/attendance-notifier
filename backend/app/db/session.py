from functools import cache

from sqlalchemy import URL, Engine, create_engine, make_url
from sqlalchemy.exc import ArgumentError
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from app.core.config import Settings


class Base(DeclarativeBase):
    pass


def database_url(settings: Settings) -> URL:
    if settings.database_url is None:
        raise RuntimeError("Define DATABASE_URL to use PostgreSQL.")

    try:
        url = make_url(settings.database_url.get_secret_value())
    except (ArgumentError, ValueError):
        raise RuntimeError("DATABASE_URL is invalid.") from None

    if url.drivername != "postgresql+psycopg" or not url.database:
        raise RuntimeError("DATABASE_URL must use postgresql+psycopg and name a database.")

    return url


def create_database_engine(settings: Settings) -> Engine:
    return create_engine(database_url(settings), hide_parameters=True, pool_pre_ping=True)


@cache
def session_factory() -> sessionmaker[Session]:
    return sessionmaker(bind=create_database_engine(Settings.from_environment()))
