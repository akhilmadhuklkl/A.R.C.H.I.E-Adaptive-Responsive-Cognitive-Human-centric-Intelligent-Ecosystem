"""Tests for safe normalized API errors."""

import json
from typing import cast

import pytest
from archie_api.error_handling import make_error_response
from archie_api.main import create_app
from fastapi.testclient import TestClient
from httpx import Response


@pytest.mark.parametrize(
    ("status_code", "code", "retryable"),
    [
        (400, "invalid_request", False),
        (401, "authentication_required", False),
        (403, "permission_denied", False),
        (404, "not_found", False),
        (405, "method_not_allowed", False),
        (409, "request_state_conflict", False),
        (413, "request_too_large", False),
        (415, "unsupported_media_type", False),
        (429, "rate_limited", True),
        (422, "invalid_request", False),
        (503, "route_unavailable", False),
        (504, "inference_timeout", False),
        (500, "internal_error", False),
    ],
)
def test_error_response_uses_documented_safe_mapping(
    status_code: int,
    code: str,
    retryable: bool,
) -> None:
    response = make_error_response(
        status_code, {"Retry-After": "30"} if status_code == 429 else None
    )
    body = cast(dict[str, dict[str, object]], json.loads(bytes(response.body)))
    error = body["error"]

    assert response.status_code == status_code
    assert error["code"] == code
    assert error["retryable"] is retryable
    assert error["request_id"] == response.headers["x-request-id"]
    if status_code == 429:
        assert response.headers["retry-after"] == "30"


def test_unexpected_exception_is_redacted_and_has_request_id() -> None:
    app = create_app()

    @app.get("/api/v1/test-failure")
    def fail() -> None:
        raise RuntimeError("private internal diagnostic")

    client = TestClient(app, raise_server_exceptions=False)  # pyright: ignore[reportUnknownMemberType]
    response = client.get("/api/v1/test-failure")  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]
    result = cast(Response, response)

    assert result.status_code == 500
    assert "private internal diagnostic" not in result.text
    assert result.json()["error"]["code"] == "internal_error"
    assert result.json()["error"]["request_id"] == result.headers["x-request-id"]


def test_unrecognized_http_status_is_replaced_with_safe_internal_error() -> None:
    response = make_error_response(418)

    assert response.status_code == 500
    assert json.loads(bytes(response.body))["error"]["code"] == "internal_error"
