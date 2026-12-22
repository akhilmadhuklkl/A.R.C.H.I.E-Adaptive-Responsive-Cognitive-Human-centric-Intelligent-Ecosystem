"""FastAPI application entry point for the A.R.C.H.I.E. backend."""

from fastapi import FastAPI

from archie_api.config import ApiSettings, get_settings
from archie_api.routes.v1 import router as api_v1_router
from archie_api.schemas.system import ReadinessChecks, ReadinessResponse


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

    app.include_router(api_v1_router)
    return app


app = create_app()
