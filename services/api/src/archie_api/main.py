"""FastAPI application entry point for the A.R.C.H.I.E. backend."""

from fastapi import FastAPI

from archie_api.config import ApiSettings, get_settings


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

    return app


app = create_app()
