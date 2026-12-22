"""Safe, provider-neutral error response schemas."""

from pydantic import BaseModel, ConfigDict


class ErrorDetail(BaseModel):
    """Public error fields safe for the browser client."""

    model_config = ConfigDict(extra="forbid")

    code: str
    message: str
    retryable: bool
    request_id: str


class ErrorResponse(BaseModel):
    """Consistent JSON envelope for API errors."""

    model_config = ConfigDict(extra="forbid")

    error: ErrorDetail
