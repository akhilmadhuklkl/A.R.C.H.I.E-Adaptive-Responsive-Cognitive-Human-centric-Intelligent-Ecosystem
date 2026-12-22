"""FastAPI application entry point for the A.R.C.H.I.E. backend."""

from fastapi import FastAPI

from archie_api.config import ApiSettings, get_settings
from archie_api.error_handling import install_error_handlers
from archie_api.logging_middleware import ApiRequestLoggingMiddleware
from archie_api.middleware import (
    LocalOriginMiddleware,
    NormalizedCORSMiddleware,
    RequestBodyLimitMiddleware,
    RequestIdMiddleware,
)
from archie_api.routes.v1 import router as api_v1_router
from archie_api.safe_logging import configure_api_logger
from archie_api.schemas.system import ReadinessChecks, ReadinessResponse
from archie_api.services.responses import OllamaResponseService, UnconfiguredResponseService
from archie_api.sessions import InMemorySessionStore


def create_app(settings: ApiSettings | None = None) -> FastAPI:
    """Create the API application with its foundational health route."""
    app_settings = settings or get_settings()
    configure_api_logger(app_settings.log_level)
    app = FastAPI(
        title="A.R.C.H.I.E. API",
        description="Local development API foundation for A.R.C.H.I.E.",
        version="0.1.0",
    )
    app.state.settings = app_settings
    app.state.session_store = InMemorySessionStore()
    app.state.response_service = (
        OllamaResponseService(app_settings)
        if app_settings.inference_enabled
        else UnconfiguredResponseService()
    )
    install_error_handlers(app)
    app.add_middleware(RequestBodyLimitMiddleware)
    app.add_middleware(
        LocalOriginMiddleware,
        allowed_origins=app_settings.web_origins,
    )
    app.add_middleware(
        NormalizedCORSMiddleware,
        allow_origins=app_settings.web_origins,
        allow_credentials=False,
        allow_methods=["GET", "POST", "DELETE"],
        allow_headers=["Authorization", "Content-Type", "X-Request-ID"],
        expose_headers=["X-Request-ID"],
    )
    app.add_middleware(RequestIdMiddleware)
    app.add_middleware(ApiRequestLoggingMiddleware)

    @app.get("/health", tags=["system"])
    def health() -> dict[str, str]:
        """Report that the API process is responding."""
        return {"status": "ok"}

    @app.get("/ready", response_model=ReadinessResponse, tags=["system"])
    def readiness() -> ReadinessResponse:
        """Report API-process readiness without claiming assistant dependencies."""
        inference_check = (
            ReadinessChecks(inference="configured_unverified")
            if app_settings.inference_enabled
            else ReadinessChecks()
        )
        return ReadinessResponse(checks=inference_check)

    app.include_router(api_v1_router)
    return app


app = create_app()
