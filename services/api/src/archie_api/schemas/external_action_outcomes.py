"""Content-minimizing records for future external action outcomes."""

from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator


class ExternalActionOutcome(BaseModel):
    """A normalized outcome record without action arguments or response content."""

    model_config = ConfigDict(extra="forbid", strict=True, frozen=True)

    operation_id: str = Field(min_length=15, max_length=35, pattern=r"^op_[a-z0-9]{12,32}$")
    action_kind: str = Field(min_length=1, max_length=64, pattern=r"^[a-z][a-z0-9_]*$")
    status: Literal["succeeded", "failed", "cancelled", "unknown"]
    failure_code: Literal[
        "none",
        "validation",
        "permission_denied",
        "provider_rejected",
        "provider_unavailable",
        "timeout",
        "connection_lost",
        "user_cancelled",
        "ambiguous",
    ]
    recorded_at: datetime
    result_reference: str | None = Field(
        default=None, max_length=80, pattern=r"^[A-Za-z0-9_-]+$"
    )

    @model_validator(mode="after")
    def validate_outcome(self) -> ExternalActionOutcome:
        """Require the status and failure category to agree and a timezone-aware timestamp."""
        if self.recorded_at.tzinfo is None or self.recorded_at.utcoffset() is None:
            raise ValueError("outcome timestamps must include a timezone")

        allowed_codes = {
            "succeeded": {"none"},
            "failed": {
                "validation",
                "permission_denied",
                "provider_rejected",
            },
            "cancelled": {"user_cancelled"},
        "unknown": {"timeout", "connection_lost", "provider_unavailable", "ambiguous"},
        }
        if self.failure_code not in allowed_codes[self.status]:
            raise ValueError("outcome status and failure code do not match")
        return self
