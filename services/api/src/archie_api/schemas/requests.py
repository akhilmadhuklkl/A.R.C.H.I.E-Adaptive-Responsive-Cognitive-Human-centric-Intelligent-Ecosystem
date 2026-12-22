"""Validated request schemas for provider-neutral API operations."""

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator

RouteMode = Literal[
    "offline_local",
    "online_local_preferred",
    "online_hosted_selected",
]


class ResponseRequest(BaseModel):
    """Validate a response request before selected local inference dispatch."""

    model_config = ConfigDict(extra="forbid", hide_input_in_errors=True)

    prompt: str = Field(min_length=1, max_length=16_384)
    route_mode: RouteMode
    stream: Literal[False]
    client_request_id: str | None = Field(
        default=None,
        min_length=1,
        max_length=128,
        pattern=r"^[A-Za-z0-9._:-]+$",
    )

    @field_validator("prompt")
    @classmethod
    def reject_blank_prompt(cls, value: str) -> str:
        """Reject whitespace-only prompts while preserving valid input exactly."""
        if not value.strip():
            raise ValueError("prompt must contain non-whitespace text")
        return value
