"""SQLAlchemy metadata for future approved application data."""

from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    """Root metadata registry. No personal-data tables are defined in v0.1."""
