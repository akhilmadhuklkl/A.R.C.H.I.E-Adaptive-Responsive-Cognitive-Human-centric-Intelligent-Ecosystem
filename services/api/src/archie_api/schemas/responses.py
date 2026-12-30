"""Provider-neutral assistant response schemas."""

from __future__ import annotations

from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator

from archie_api.schemas.requests import RouteMode


class ResponseMetadata(BaseModel):
    """Safe metadata about the selected request and model completion."""

    model_config = ConfigDict(extra="forbid")

    requested_route_mode: RouteMode
    system_prompt_version: str | None = Field(default=None, min_length=1, max_length=32)
    finish_reason: str | None = Field(default=None, max_length=64, pattern=r"^[A-Za-z0-9_.-]+$")


class ProviderCostRecord(BaseModel):
    """A provider-reported amount or a clearly marked estimate for one request."""

    model_config = ConfigDict(extra="forbid")

    amount: Decimal = Field(ge=0, max_digits=18, decimal_places=8)
    currency: str = Field(pattern=r"^[A-Z]{3}$")
    basis: Literal["provider_reported", "estimate"]


class ResponseMetrics(BaseModel):
    """Provider usage with explicit provenance and optional cost information."""

    model_config = ConfigDict(extra="forbid")

    provider_id: str = Field(min_length=1, max_length=64, pattern=r"^[a-z0-9_-]+$")
    usage_status: Literal["complete", "partial", "unavailable"]
    input_tokens: int | None = Field(default=None, ge=0)
    output_tokens: int | None = Field(default=None, ge=0)
    total_tokens: int | None = Field(default=None, ge=0)
    total_tokens_basis: Literal["provider_reported", "derived", "unavailable"]
    model_duration_ms: float | None = Field(default=None, ge=0)
    cost_status: Literal["provider_reported", "estimated", "unavailable"]
    cost: ProviderCostRecord | None = None

    @model_validator(mode="after")
    def validate_provenance(self) -> ResponseMetrics:
        """Keep absent measurements distinct from zero and validate declared sources."""
        counts_present = self.input_tokens is not None or self.output_tokens is not None
        counts_complete = self.input_tokens is not None and self.output_tokens is not None
        if self.usage_status != (
            "complete" if counts_complete else "partial" if counts_present else "unavailable"
        ):
            raise ValueError("usage_status must match the available token counts")
        if self.total_tokens_basis == "derived":
            if self.input_tokens is None or self.output_tokens is None:
                raise ValueError("derived total_tokens must equal both available token counts")
            if self.total_tokens != self.input_tokens + self.output_tokens:
                raise ValueError("derived total_tokens must equal both available token counts")
        elif self.total_tokens_basis == "unavailable":
            if self.total_tokens is not None:
                raise ValueError("unavailable total_tokens must be omitted")
        elif self.total_tokens is None:
            raise ValueError("provider-reported total_tokens must be present")
        if self.cost_status == "unavailable" and self.cost is not None:
            raise ValueError("unavailable cost must not include an amount")
        if self.cost_status == "provider_reported" and (
            self.cost is None or self.cost.basis != "provider_reported"
        ):
            raise ValueError("provider-reported cost status requires a matching record")
        if self.cost_status == "estimated" and (self.cost is None or self.cost.basis != "estimate"):
            raise ValueError("estimated cost status requires a matching record")
        return self


class AssistantResponse(BaseModel):
    """A completed, non-streaming assistant response."""

    model_config = ConfigDict(extra="forbid")

    content: str = Field(min_length=1)
    model: str = Field(min_length=1, max_length=128)
    metadata: ResponseMetadata | None = None
    metrics: ResponseMetrics | None = None
