"""Provider-neutral schemas for a future ephemeral conversation API."""

from datetime import datetime, timedelta
from typing import Literal
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, field_validator

from archie_api.schemas.requests import ResponseRequest


class ConversationResponseRequest(ResponseRequest):
    """One user turn for an active conversation identified by the route path."""


class ConversationCreatedResponse(BaseModel):
    """Metadata returned when an ephemeral conversation is created."""

    model_config = ConfigDict(extra="forbid")

    conversation_id: str = Field(min_length=16, max_length=128)
    expires_at: datetime

    @field_validator("expires_at")
    @classmethod
    def require_timezone_aware_expiry(cls, value: datetime) -> datetime:
        """Require an explicit timezone so expiry timestamps are unambiguous."""
        if value.tzinfo is None or value.utcoffset() != timedelta(0):
            raise ValueError("conversation expiry must be timezone-aware UTC")
        return value


class ConversationTurnResponse(BaseModel):
    """One completed response associated with an active conversation."""

    model_config = ConfigDict(extra="forbid")

    conversation_id: str = Field(min_length=16, max_length=128)
    request_id: UUID
    content: str = Field(min_length=1)
    model: str = Field(min_length=1, max_length=128)


class ConversationResetResponse(BaseModel):
    """Confirmation that application-managed conversation state was reset."""

    model_config = ConfigDict(extra="forbid")

    conversation_id: str = Field(min_length=16, max_length=128)
    status: Literal["reset"]
