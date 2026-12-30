"""Provider-neutral schemas for untrusted tool-call proposals."""

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator


class ToolCallProposal(BaseModel):
    """A model-proposed tool identifier and JSON arguments, without execution authority."""

    model_config = ConfigDict(extra="forbid", strict=True, frozen=True)

    tool_name: str = Field(min_length=1, max_length=64, pattern=r"^[a-z][a-z0-9_]*$")
    arguments: dict[str, object]


class ToolCallOutcome(BaseModel):
    """A normalized proposal, refusal, or trusted application validation state."""

    model_config = ConfigDict(extra="forbid", strict=True, frozen=True)

    status: Literal["proposed", "refused", "invalid"]
    proposal: ToolCallProposal | None = None
    reason_code: (
        Literal["model_refusal", "malformed_output", "unknown_tool", "invalid_arguments"] | None
    ) = None

    @model_validator(mode="after")
    def validate_state(self) -> ToolCallOutcome:
        """Ensure the fields match the normalized outcome state."""
        if self.status == "proposed" and (self.proposal is None or self.reason_code is not None):
            raise ValueError("proposed outcomes require only a proposal")
        if self.status == "refused" and (
            self.proposal is not None or self.reason_code != "model_refusal"
        ):
            raise ValueError("refused outcomes require the model_refusal reason code")
        if self.status == "invalid" and (
            self.proposal is not None
            or self.reason_code not in {"malformed_output", "unknown_tool", "invalid_arguments"}
        ):
            raise ValueError("invalid outcomes require an application validation reason code")
        return self
