"""Non-secret metadata for configured inference-provider capabilities."""

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

CapabilityStatus = Literal["supported", "unsupported", "unknown"]
CapabilityEvidence = Literal[
    "adapter_tested", "adapter_configuration", "provider_limit_unverified"
]


class CapabilityClaim(BaseModel):
    """A capability state paired with the evidence supporting the claim."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    status: CapabilityStatus
    evidence: CapabilityEvidence


class ModelCapabilityMetadata(BaseModel):
    """Safe capability and configured-limit metadata for a selected model."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    schema_version: Literal["1"] = "1"
    provider_id: Literal["ollama"]
    model_id: str = Field(min_length=1, max_length=128)
    processing_route: Literal["local"]
    text_generation: CapabilityClaim
    model_context_limit_tokens: int | None = Field(default=None, ge=1)
    configured_context_tokens: int = Field(ge=1)
    model_max_output_tokens: int | None = Field(default=None, ge=1)
    configured_max_output_tokens: int = Field(ge=1, le=512)
    structured_output: CapabilityClaim
    streaming: CapabilityClaim
    client_cancellation: CapabilityClaim
    provider_cancellation: CapabilityClaim
    audio_input: CapabilityClaim
    audio_output: CapabilityClaim
