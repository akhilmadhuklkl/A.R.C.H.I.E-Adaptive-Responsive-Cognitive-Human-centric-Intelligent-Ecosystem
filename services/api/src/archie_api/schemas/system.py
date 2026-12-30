"""System-level response schemas shared by API route groups."""

from typing import Literal

from pydantic import BaseModel


class ReadinessChecks(BaseModel):
    """Availability of foundations currently implemented by the API."""

    configuration: Literal["valid"] = "valid"
    inference: Literal["not_configured", "available", "model_unavailable", "unavailable"] = (
        "not_configured"
    )
    database: Literal["not_configured", "configured_unverified", "available", "unavailable"] = (
        "not_configured"
    )


class ReadinessResponse(BaseModel):
    """Readiness of the API process, separate from assistant capability status."""

    status: Literal["ready"] = "ready"
    scope: Literal["api_process"] = "api_process"
    checks: ReadinessChecks


class ApiStatusResponse(BaseModel):
    """Versioned summary of the API process and its current foundations."""

    api_version: Literal["v1"] = "v1"
    readiness: ReadinessResponse
