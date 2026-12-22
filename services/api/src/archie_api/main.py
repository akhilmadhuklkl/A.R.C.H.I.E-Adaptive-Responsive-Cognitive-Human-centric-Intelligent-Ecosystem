"""FastAPI application entry point for the A.R.C.H.I.E. backend."""

from typing import Literal

from fastapi import FastAPI
from pydantic import BaseModel

from archie_api.config import ApiSettings, get_settings


class ReadinessChecks(BaseModel):
    """Availability of foundations currently implemented by the API."""

    configuration: Literal["valid"] = "valid"
    inference: Literal["not_configured"] = "not_configured"
    database: Literal["not_configured"] = "not_configured"


class ReadinessResponse(BaseModel):
    """Readiness of the API process, separate from assistant capability status."""

    status: Literal["ready"] = "ready"
    scope: Literal["api_process"] = "api_process"
    checks: ReadinessChecks


def create_app(settings: ApiSettings | None = None) -> FastAPI:
    """Create the API application with its foundational health route."""
    app_settings = settings or get_settings()
    app = FastAPI(
        title="A.R.C.H.I.E. API",
        description="Local development API foundation for A.R.C.H.I.E.",
        version="0.1.0",
    )
    app.state.settings = app_settings

    @app.get("/health", tags=["system"])
    def health() -> dict[str, str]:
        """Report that the API process is responding."""
        return {"status": "ok"}

    @app.get("/ready", response_model=ReadinessResponse, tags=["system"])
    def readiness() -> ReadinessResponse:
        """Report API-process readiness without claiming assistant dependencies."""
        return ReadinessResponse(checks=ReadinessChecks())

    return app


app = create_app()
