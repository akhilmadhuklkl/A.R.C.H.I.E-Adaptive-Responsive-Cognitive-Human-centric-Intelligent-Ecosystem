"""Run the local API using validated development settings."""

import uvicorn

from archie_api.config import get_settings


def main() -> None:
    """Start Uvicorn on the configured local interface."""
    settings = get_settings()
    uvicorn.run(
        "archie_api.main:app",
        host=settings.api_host,
        port=settings.api_port,
        log_level=settings.log_level.lower(),
        access_log=False,
    )


if __name__ == "__main__":
    main()
