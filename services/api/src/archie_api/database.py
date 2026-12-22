"""Local database engine and session lifecycle for the API."""

from collections.abc import AsyncIterator
from pathlib import Path

from sqlalchemy import text
from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

from archie_api.config import ApiSettings


def create_database_engine(settings: ApiSettings) -> AsyncEngine:
    """Create a bounded SQLite engine and prepare its local parent directory."""
    if not settings.database_url.endswith(":memory:"):
        database_path = settings.database_url.removeprefix("sqlite+aiosqlite:///")
        Path(database_path).parent.mkdir(parents=True, exist_ok=True)
    return create_async_engine(settings.database_url, pool_pre_ping=True)


def create_session_factory(engine: AsyncEngine) -> async_sessionmaker[AsyncSession]:
    """Create non-expiring async sessions bound to one application engine."""
    return async_sessionmaker(engine, expire_on_commit=False)


async def check_database_connection(engine: AsyncEngine) -> None:
    """Verify that the configured local database can execute a trivial query."""
    async with engine.connect() as connection:
        await connection.execute(text("SELECT 1"))


async def close_database_engine(engine: AsyncEngine) -> None:
    """Dispose the engine and all pooled connections during application shutdown."""
    await engine.dispose()


async def session_dependency(engine: AsyncEngine) -> AsyncIterator[AsyncSession]:
    """Yield a short-lived session and always close it after the request."""
    factory = create_session_factory(engine)
    async with factory() as session:
        yield session
