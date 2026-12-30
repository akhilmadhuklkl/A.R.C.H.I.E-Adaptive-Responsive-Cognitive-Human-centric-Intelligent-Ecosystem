"""FastAPI application entry point for the A.R.C.H.I.E. backend."""

from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from sqlalchemy.exc import SQLAlchemyError

from archie_api.config import ApiSettings, get_settings
from archie_api.conversations import InMemoryConversationStore
from archie_api.database import (
    check_database_connection,
    close_database_engine,
    create_database_engine,
)
from archie_api.error_handling import install_error_handlers
from archie_api.logging_middleware import ApiRequestLoggingMiddleware
from archie_api.middleware import (
    LocalOriginMiddleware,
    NormalizedCORSMiddleware,
    RateLimitMiddleware,
    RequestBodyLimitMiddleware,
    RequestIdMiddleware,
)
from archie_api.provider_health import check_ollama_health
from archie_api.reminder_demo import InMemoryReminderDemoStore
from archie_api.routes.v1 import router as api_v1_router
from archie_api.safe_logging import configure_api_logger
from archie_api.schemas.system import ReadinessChecks, ReadinessResponse
from archie_api.services.responses import OllamaResponseService, UnconfiguredResponseService
from archie_api.sessions import InMemorySessionStore
from archie_api.task_demo import InMemoryTaskDemoStore


def create_app(settings: ApiSettings | None = None) -> FastAPI:
    """Create the API application with its foundational health route."""
    app_settings = settings or get_settings()
    configure_api_logger(app_settings.log_level)

    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncGenerator[None]:
        yield
        await close_database_engine(app.state.database_engine)

    app = FastAPI(
        title="A.R.C.H.I.E. API",
        description="Local development API foundation for A.R.C.H.I.E.",
        version="0.1.0",
        lifespan=lifespan,
    )
    app.state.settings = app_settings
    app.state.database_engine = create_database_engine(app_settings)
    conversation_store = InMemoryConversationStore()
    task_demo_store = InMemoryTaskDemoStore()
    reminder_demo_store = InMemoryReminderDemoStore()

    def clear_session_state(session_id: str) -> None:
        conversation_store.clear_session(session_id)
        task_demo_store.clear_session(session_id)
        reminder_demo_store.clear_session(session_id)

    app.state.session_store = InMemorySessionStore(on_session_removed=clear_session_state)
    app.state.task_demo_store = task_demo_store
    app.state.reminder_demo_store = reminder_demo_store
    app.state.conversation_store = conversation_store
    app.state.response_service = (
        OllamaResponseService(app_settings)
        if app_settings.inference_enabled
        else UnconfiguredResponseService()
    )

    async def get_readiness() -> ReadinessResponse:
        inference_check = await check_ollama_health(app_settings)
        try:
            await check_database_connection(app.state.database_engine)
            database_check = "available"
        except SQLAlchemyError:
            database_check = "unavailable"
        return ReadinessResponse(
            checks=ReadinessChecks(inference=inference_check, database=database_check)
        )

    app.state.get_readiness = get_readiness
    install_error_handlers(app)
    app.add_middleware(RequestBodyLimitMiddleware)
    app.add_middleware(
        RateLimitMiddleware,
        requests=app_settings.rate_limit_requests,
        window_seconds=app_settings.rate_limit_window_seconds,
    )
    app.add_middleware(
        LocalOriginMiddleware,
        allowed_origins=app_settings.web_origins,
    )
    app.add_middleware(
        NormalizedCORSMiddleware,
        allow_origins=app_settings.web_origins,
        allow_credentials=False,
        allow_methods=["GET", "POST", "PATCH", "DELETE"],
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
    async def readiness() -> ReadinessResponse:
        """Report API readiness and bounded local-provider availability."""
        return await get_readiness()

    app.include_router(api_v1_router)
    return app


app = create_app()
