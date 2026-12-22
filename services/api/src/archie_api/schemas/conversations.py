"""Provider-neutral schemas for a future ephemeral conversation API."""

from datetime import datetime, timedelta
from typing import Literal
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, field_validator

from archie_api.schemas.requests import ResponseRequest
from archie_api.schemas.responses import ResponseMetadata, ResponseMetrics


class ConversationResponseRequest(ResponseRequest):
    """One user turn for an active conversation identified by the route path."""


class ConversationContextMessage(BaseModel):
    """Trusted API-owned prior turn content passed to the local model adapter."""

    model_config = ConfigDict(extra="forbid")

    role: Literal["user", "assistant"]
    content: str = Field(min_length=1)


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
    expires_at: datetime
    content: str = Field(min_length=1)
    model: str = Field(min_length=1, max_length=128)
    metadata: ResponseMetadata | None = None
    metrics: ResponseMetrics | None = None
    context_truncated: bool = False

    @field_validator("expires_at")
    @classmethod
    def require_timezone_aware_expiry(cls, value: datetime) -> datetime:
        """Require an explicit UTC expiry value in the response."""
        if value.tzinfo is None or value.utcoffset() != timedelta(0):
            raise ValueError("conversation expiry must be timezone-aware UTC")
        return value


class ConversationResetResponse(BaseModel):
    """Confirmation that application-managed conversation state was reset."""

    model_config = ConfigDict(extra="forbid")

    conversation_id: str = Field(min_length=16, max_length=128)
    status: Literal["reset"]
