"""Provider-neutral assistant response schemas."""

from pydantic import BaseModel, ConfigDict, Field

from archie_api.schemas.requests import RouteMode


class ResponseMetadata(BaseModel):
    """Safe metadata about the selected request and model completion."""

    model_config = ConfigDict(extra="forbid")

    requested_route_mode: RouteMode
    system_prompt_version: str | None = Field(default=None, min_length=1, max_length=32)
    finish_reason: str | None = Field(default=None, max_length=64, pattern=r"^[A-Za-z0-9_.-]+$")


class ResponseMetrics(BaseModel):
    """Optional provider-reported usage and model execution duration."""

    model_config = ConfigDict(extra="forbid")

    input_tokens: int | None = Field(default=None, ge=0)
    output_tokens: int | None = Field(default=None, ge=0)
    total_tokens: int | None = Field(default=None, ge=0)
    model_duration_ms: float | None = Field(default=None, ge=0)


class AssistantResponse(BaseModel):
    """A completed, non-streaming assistant response."""

    model_config = ConfigDict(extra="forbid")

    content: str = Field(min_length=1)
    model: str = Field(min_length=1, max_length=128)
    metadata: ResponseMetadata | None = None
    metrics: ResponseMetrics | None = None
