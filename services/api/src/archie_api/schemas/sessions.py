"""Public response schemas for local application sessions."""

from datetime import datetime

from pydantic import BaseModel


class SessionView(BaseModel):
    """Non-secret metadata for the current application session."""

    session_id: str
    issued_at: datetime
    last_seen_at: datetime
    idle_expires_at: datetime
    absolute_expires_at: datetime


class SessionCreatedResponse(SessionView):
    """Session metadata and the bearer token returned once at creation."""

    bearer_token: str
