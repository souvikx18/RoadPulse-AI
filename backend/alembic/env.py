"""Alembic migration environment configured for RoadPulse AI."""

from logging.config import fileConfig

from alembic import context
from sqlalchemy import engine_from_config, pool

# Import models package so all ORM tables are registered on Base.metadata.
import app.models  # noqa: F401
from app.core.config import get_settings
from app.core.database import Base

config = context.config

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

target_metadata = Base.metadata

# Exclude PostGIS/Tiger/Topology system tables from autogenerate diffs.
IGNORED_TABLES = {
    "spatial_ref_sys",
    "geometry_columns",
    "geography_columns",
    "raster_columns",
    "raster_overviews",
}


def include_object(object_, name, type_, reflected, compare_to):
    """Filter out PostGIS metadata tables during autogenerate."""
    if type_ == "table" and name in IGNORED_TABLES:
        return False
    return True


def _get_database_url() -> str:
    url = get_settings().resolved_database_url
    if not url:
        raise RuntimeError(
            "SUPABASE_DB_URL is not configured. Copy .env.example to .env and set SUPABASE_DB_URL."
        )
    return url


def run_migrations_offline() -> None:
    """Run migrations in 'offline' mode without opening a DB connection."""
    url = (
        get_settings().resolved_database_url
        or "postgresql+psycopg://postgres:password@db.your-project-ref.supabase.co:5432/postgres?sslmode=require"
    )
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        include_object=include_object,
        compare_type=True,
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """Run migrations in 'online' mode using an active SQLAlchemy engine."""
    url = _get_database_url()
    section = config.get_section(config.config_ini_section, {})
    section["sqlalchemy.url"] = url

    connect_args = {}
    if ":6543/" in url or "pooler.supabase.com" in url:
        connect_args["prepare_threshold"] = None

    connectable = engine_from_config(
        section,
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
        connect_args=connect_args,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            include_object=include_object,
            compare_type=True,
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
