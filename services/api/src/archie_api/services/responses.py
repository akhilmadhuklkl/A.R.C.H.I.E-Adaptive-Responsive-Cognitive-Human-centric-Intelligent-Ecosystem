"""Application boundary for response execution."""

from typing import Protocol

from archie_api.schemas.requests import ResponseRequest


class ResponseService(Protocol):
    """Own response execution without exposing runtime details to routes."""

    def create_response(self, request: ResponseRequest) -> None:
        """Execute a validated request or report that inference is unavailable."""


class InferenceUnavailableError(Exception):
    """Raised when no explicitly configured inference path can execute a request."""


class UnconfiguredResponseService:
    """Explicit placeholder until an approved inference runtime is implemented."""

    def create_response(self, request: ResponseRequest) -> None:
        """Decline execution without storing or forwarding the request content."""
        del request
        raise InferenceUnavailableError
