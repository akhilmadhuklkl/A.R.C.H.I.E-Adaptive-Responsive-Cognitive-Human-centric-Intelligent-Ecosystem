"""Tests for local database connection and migration foundations."""

import asyncio
from pathlib import Path

import pytest
from alembic import command
from alembic.config import Config
from archie_api.config import ApiSettings
from archie_api.database import (
    check_database_connection,
    close_database_engine,
    create_database_engine,
)
from pytest import MonkeyPatch
from sqlalchemy import inspect


def test_database_engine_connects_and_disposes(tmp_path: Path, monkeypatch: MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    database_path = tmp_path / "data" / "test.db"
    settings = ApiSettings(
        database_url="sqlite+aiosqlite:///./data/test.db",
        _env_file=None,  # pyright: ignore[reportCallIssue]
    )
    engine = create_database_engine(settings)
    try:
        asyncio.run(check_database_connection(engine))
        assert database_path.exists()
    finally:
        asyncio.run(close_database_engine(engine))


def test_alembic_upgrade_creates_version_table_without_personal_tables(
    tmp_path: Path, monkeypatch: MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    database_path = tmp_path / "migration.db"
    monkeypatch.setenv("ARCHIE_DATABASE_URL", "sqlite+aiosqlite:///./migration.db")
    from archie_api.config import get_settings

    get_settings.cache_clear()
    repository_root = Path(__file__).resolve().parents[3]
    config = Config(str(repository_root / "services" / "api" / "alembic.ini"))
    config.set_main_option("script_location", str(repository_root / "services" / "api" / "alembic"))
    config.set_main_option("sqlalchemy.url", f"sqlite:///{database_path.as_posix()}")

    command.upgrade(config, "head")

    from sqlalchemy import create_engine

    engine = create_engine(f"sqlite:///{database_path.as_posix()}")
    try:
        table_names = set(inspect(engine).get_table_names())
        assert table_names == {"alembic_version"}
    finally:
        engine.dispose()
        get_settings.cache_clear()


def test_database_url_rejects_remote_or_non_sqlite_storage() -> None:
    with pytest.raises(ValueError):
        ApiSettings(database_url="postgresql://example", _env_file=None)  # pyright: ignore[reportCallIssue]
