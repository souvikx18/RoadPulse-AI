"""SQLAlchemy 2.0 database engine, session management, and declarative base for Supabase."""

from collections.abc import Generator
from functools import lru_cache
from typing import Any

from sqlalchemy import Engine, create_engine, text
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from app.core.config import get_settings


class Base(DeclarativeBase):
    """Base class for all SQLAlchemy ORM models."""


def _build_connect_args(url: str) -> dict[str, Any]:
    """Configure psycopg connect_args for Supabase SSL and PgBouncer pooler compatibility."""
    connect_args: dict[str, Any] = {}
    # Supabase Transaction Pooler (port 6543 / pooler.supabase.com) does not support
    # psycopg server-side prepared statements cleanly across pooled connections.
    if ":6543/" in url or "pooler.supabase.com" in url:
        connect_args["prepare_threshold"] = None
    return connect_args


@lru_cache
def get_engine() -> Engine:
    """Create and cache the SQLAlchemy engine targeting Supabase."""
    url = get_settings().resolved_database_url
    if not url:
        raise RuntimeError(
            "SUPABASE_DB_URL is not configured. Copy .env.example to .env and set "
            "SUPABASE_DB_URL (from Supabase Dashboard -> Project Settings -> Database / Connect)."
        )
    return create_engine(
        url,
        pool_pre_ping=True,
        connect_args=_build_connect_args(url),
        future=True,
    )


@lru_cache
def get_session_factory() -> sessionmaker[Session]:
    """Create and cache the session factory bound to the SQLAlchemy engine."""
    return sessionmaker(
        bind=get_engine(),
        autoflush=False,
        autocommit=False,
        expire_on_commit=False,
    )


def get_db() -> Generator[Session, None, None]:
    """FastAPI dependency yielding a database session per request."""
    session_factory = get_session_factory()
    db = session_factory()
    try:
        yield db
    finally:
        db.close()


def check_database_connection() -> tuple[bool, str]:
    """Check whether the configured Supabase database responds to a simple SELECT 1."""
    if not get_settings().resolved_database_url:
        return False, "SUPABASE_DB_URL is not configured."

    try:
        engine = get_engine()
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        return True, "connected (supabase)"
    except Exception as exc:  # pragma: no cover - runtime connectivity check
        return False, str(exc)
