"""Provider-neutral assistant response schemas."""

from pydantic import BaseModel, ConfigDict, Field


class AssistantResponse(BaseModel):
    """A completed, non-streaming assistant response."""

    model_config = ConfigDict(extra="forbid")

    content: str = Field(min_length=1)
    model: str = Field(min_length=1, max_length=128)
