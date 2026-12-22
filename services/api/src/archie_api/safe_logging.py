"""Structured API logging with an explicit metadata allowlist."""

import json
import logging
from datetime import UTC, datetime
from typing import Any

_LOGGER_NAME = "archie.api"
_HANDLER_MARKER = "_archie_safe_json_handler"
_ALLOWED_EXTRA_FIELDS = (
    "method",
    "route",
    "status_code",
    "duration_ms",
    "request_id",
)
_ALLOWED_EVENTS = {"api_request_completed"}
_ALLOWED_METHODS = {"GET", "HEAD", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"}


class SafeJsonFormatter(logging.Formatter):
    """Serialize only approved operational metadata and omit arbitrary messages."""

    def format(self, record: logging.LogRecord) -> str:
        payload: dict[str, str | int | float] = {
            "timestamp": datetime.now(UTC).isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "event": "api_event",
        }
        event = getattr(record, "archie_event", None)
        if isinstance(event, str) and event in _ALLOWED_EVENTS:
            payload["event"] = event

        for field in _ALLOWED_EXTRA_FIELDS:
            value: Any = getattr(record, f"archie_{field}", None)
            if isinstance(value, (str, int, float)) and not isinstance(value, bool):
                if field == "method":
                    payload[field] = (
                        value if isinstance(value, str) and value in _ALLOWED_METHODS else "OTHER"
                    )
                else:
                    payload[field] = value
        return json.dumps(payload, separators=(",", ":"))


def configure_api_logger(level: str) -> logging.Logger:
    """Configure one JSON stream handler for content-free API events."""
    logger = logging.getLogger(_LOGGER_NAME)
    logger.setLevel(level)
    logger.propagate = False

    if not any(getattr(handler, _HANDLER_MARKER, False) for handler in logger.handlers):
        handler = logging.StreamHandler()
        handler.setFormatter(SafeJsonFormatter())
        setattr(handler, _HANDLER_MARKER, True)
        logger.addHandler(handler)
    return logger
