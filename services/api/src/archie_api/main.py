"""FastAPI application entry point for the A.R.C.H.I.E. backend."""

from fastapi import FastAPI


def create_app() -> FastAPI:
    """Create the API application with its foundational health route."""
    app = FastAPI(
        title="A.R.C.H.I.E. API",
        description="Local development API foundation for A.R.C.H.I.E.",
        version="0.1.0",
    )

    @app.get("/health", tags=["system"])
    def health() -> dict[str, str]:
        """Report that the API process is responding."""
        return {"status": "ok"}

    return app


app = create_app()
