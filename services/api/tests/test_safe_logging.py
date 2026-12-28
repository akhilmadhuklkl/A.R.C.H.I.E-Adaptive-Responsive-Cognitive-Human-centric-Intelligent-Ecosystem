"""Tests for structured API logging and content redaction."""

import json
import logging
import sys
from typing import cast

import pytest
from archie_api.main import create_app
from archie_api.safe_logging import SafeJsonFormatter, configure_api_logger
from fastapi.testclient import TestClient

_ORIGIN = "http://127.0.0.1:3000"


def test_json_formatter_emits_only_allowlisted_metadata() -> None:
    prompt = "private-prompt-content"
    token = "private-bearer-token"
    provider_key = "synthetic-provider-key-DoNotLog-456"
    record = logging.LogRecord(
        name="archie.api",
        level=logging.INFO,
        pathname=__file__,
        lineno=1,
        msg="provider error %s",
        args=(provider_key,),
        exc_info=None,
    )
    record.archie_event = "api_request_completed"
    record.archie_method = "POST"
    record.archie_route = "/api/v1/responses"
    record.archie_status_code = 503
    record.archie_duration_ms = 1.25
    record.prompt = prompt
    record.authorization = token
    record.provider_key = provider_key
    record.response_body = "private-response-content"

    formatted = SafeJsonFormatter().format(record)
    event = cast(dict[str, object], json.loads(formatted))

    assert event["event"] == "api_request_completed"
    assert event["method"] == "POST"
    assert event["route"] == "/api/v1/responses"
    assert event["status_code"] == 503
    assert event["duration_ms"] == 1.25
    assert prompt not in formatted
    assert token not in formatted
    assert provider_key not in formatted
    assert "private-response-content" not in formatted
    assert "msg" not in event

    record.archie_method = prompt
    untrusted_method = SafeJsonFormatter().format(record)
    assert prompt not in untrusted_method
    assert json.loads(untrusted_method)["method"] == "OTHER"


def test_json_formatter_omits_provider_secret_from_exception_info() -> None:
    provider_key = "synthetic-provider-key-DoNotLog-789"
    try:
        raise RuntimeError(f"provider rejected key {provider_key}")
    except RuntimeError:
        record = logging.LogRecord(
            name="archie.api",
            level=logging.ERROR,
            pathname=__file__,
            lineno=1,
            msg="provider request failed",
            args=(),
            exc_info=sys.exc_info(),
        )

    formatted = SafeJsonFormatter().format(record)

    assert provider_key not in formatted
    assert "provider rejected key" not in formatted


def test_api_requests_emit_structured_metadata_without_prompt_or_token(
    caplog: pytest.LogCaptureFixture,
) -> None:
    logger = configure_api_logger("INFO")
    client = TestClient(create_app())  # pyright: ignore[reportUnknownMemberType]
    previous_propagate = logger.propagate
    logger.propagate = True
    prompt = "private-request-content"
    try:
        with caplog.at_level(logging.INFO, logger="archie.api"):
            created = client.post("/api/v1/sessions", headers={"Origin": _ORIGIN})  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]
            token = cast(dict[str, str], created.json())["bearer_token"]  # pyright: ignore[reportUnknownArgumentType, reportUnknownMemberType]
            response = client.post(
                "/api/v1/responses",
                headers={"Origin": _ORIGIN, "Authorization": f"Bearer {token}"},
                json={"prompt": prompt, "route_mode": "offline_local", "stream": False},
            )  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]
    finally:
        logger.propagate = previous_propagate

    assert response.status_code == 503
    request_events = [
        record
        for record in caplog.records
        if getattr(record, "archie_event", None) == "api_request_completed"
    ]
    response_event = next(
        (
            record
            for record in request_events
            if getattr(record, "archie_route", None) in {"/responses", "/api/v1/responses"}
        ),
        None,
    )
    assert response_event is not None, [
        getattr(record, "archie_route", None) for record in request_events
    ]
    assert getattr(response_event, "archie_method", None) == "POST"
    assert getattr(response_event, "archie_status_code", None) == 503
    assert getattr(response_event, "archie_request_id", None) == response.headers["x-request-id"]
    assert "archie_duration_ms" in response_event.__dict__
    assert prompt not in caplog.text
    assert token not in caplog.text
    assert "prompt" not in response_event.__dict__
    assert "authorization" not in response_event.__dict__
