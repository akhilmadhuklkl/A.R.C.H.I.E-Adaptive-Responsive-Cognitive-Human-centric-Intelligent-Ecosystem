"""Tests for the authenticated, validated response API boundary."""

from collections.abc import Mapping
from typing import cast

import pytest
from archie_api.main import create_app
from archie_api.schemas.requests import ResponseRequest
from archie_api.schemas.responses import AssistantResponse, ResponseMetadata, ResponseMetrics
from archie_api.services.responses import (
    InferenceExecutionError,
    InferenceRateLimitError,
    InferenceTimeoutError,
    InferenceUnavailableError,
    UnconfiguredResponseService,
)
from fastapi import FastAPI
from fastapi.testclient import TestClient
from httpx2 import Response

_ORIGIN = "http://127.0.0.1:3000"
_VALID_REQUEST = {
    "prompt": "Synthetic test request",
    "route_mode": "offline_local",
    "stream": False,
}


def _post(client: TestClient, headers: dict[str, str], payload: Mapping[str, object]) -> Response:
    response = client.post("/api/v1/responses", headers=headers, json=payload)  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]
    return response


def _client_with_session() -> tuple[TestClient, dict[str, str]]:
    client = TestClient(create_app())  # pyright: ignore[reportUnknownMemberType]
    created = client.post("/api/v1/sessions", headers={"Origin": _ORIGIN})  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]
    token = cast(dict[str, str], created.json())["bearer_token"]  # pyright: ignore[reportUnknownArgumentType, reportUnknownMemberType]
    return client, {"Origin": _ORIGIN, "Authorization": f"Bearer {token}"}


def test_response_route_requires_a_valid_local_session() -> None:
    client = TestClient(create_app())  # pyright: ignore[reportUnknownMemberType]

    response = _post(client, {"Origin": _ORIGIN}, _VALID_REQUEST)

    assert response.status_code == 401
    assert response.headers["www-authenticate"] == "Bearer"
    assert response.json()["error"]["code"] == "authentication_required"
    assert response.json()["error"]["request_id"] == response.headers["x-request-id"]


def test_response_route_validates_request_at_the_api_boundary() -> None:
    client, headers = _client_with_session()
    sensitive_prompt = "private-synthetic-phrase"
    invalid_request = {**_VALID_REQUEST, "prompt": sensitive_prompt, "route_mode": "unsupported"}

    response = _post(client, headers, invalid_request)

    assert response.status_code == 400
    assert response.json()["error"]["code"] == "invalid_request"
    assert sensitive_prompt not in response.text


def test_valid_response_request_reaches_boundary_without_inference_dispatch() -> None:
    client, headers = _client_with_session()

    response = _post(client, headers, _VALID_REQUEST)

    assert response.status_code == 503
    assert response.json()["error"]["code"] == "route_unavailable"
    assert response.json()["error"]["retryable"] is False
    assert response.json()["error"]["request_id"] == response.headers["x-request-id"]


def test_response_route_delegates_validated_schema_to_service_boundary() -> None:
    client, headers = _client_with_session()
    app = cast(FastAPI, client.app)
    captured: list[ResponseRequest] = []

    class RecordingService:
        def create_response(self, request: ResponseRequest) -> AssistantResponse:
            captured.append(request)
            raise InferenceUnavailableError

    app.state.response_service = RecordingService()

    response = _post(client, headers, _VALID_REQUEST)

    assert response.status_code == 503
    assert len(captured) == 1
    assert captured[0].prompt == _VALID_REQUEST["prompt"]
    assert captured[0].route_mode == _VALID_REQUEST["route_mode"]


def test_response_route_returns_service_result() -> None:
    client, headers = _client_with_session()
    app = cast(FastAPI, client.app)

    class RecordingService:
        def create_response(self, request: ResponseRequest) -> AssistantResponse:
            assert request.prompt == _VALID_REQUEST["prompt"]
            return AssistantResponse(
                content="A synthetic answer.",
                model="qwen3:0.6b",
                metadata=ResponseMetadata(
                    requested_route_mode="offline_local",
                    system_prompt_version="0.7.0",
                    finish_reason="stop",
                ),
                metrics=ResponseMetrics(
                    provider_id="ollama",
                    usage_status="complete",
                    input_tokens=23,
                    output_tokens=7,
                    total_tokens=30,
                    total_tokens_basis="derived",
                    model_duration_ms=1250,
                    cost_status="unavailable",
                ),
            )

    app.state.response_service = RecordingService()
    response = _post(client, headers, _VALID_REQUEST)

    assert response.status_code == 200
    assert response.json() == {
        "content": "A synthetic answer.",
        "model": "qwen3:0.6b",
        "metadata": {
            "requested_route_mode": "offline_local",
            "system_prompt_version": "0.7.0",
            "finish_reason": "stop",
        },
        "metrics": {
            "provider_id": "ollama",
            "usage_status": "complete",
            "input_tokens": 23,
            "output_tokens": 7,
            "total_tokens": 30,
            "total_tokens_basis": "derived",
            "model_duration_ms": 1250,
            "cost_status": "unavailable",
            "cost": None,
        },
    }


@pytest.mark.parametrize(
    ("error", "status_code", "code"),
    [
        (InferenceTimeoutError(), 504, "inference_timeout"),
        (InferenceExecutionError(), 502, "inference_failed"),
    ],
)
def test_response_route_normalizes_inference_failures(
    error: Exception, status_code: int, code: str
) -> None:
    client, headers = _client_with_session()
    app = cast(FastAPI, client.app)

    class FailingService:
        def create_response(self, _request: ResponseRequest) -> AssistantResponse:
            raise error

    app.state.response_service = FailingService()
    response = _post(client, headers, _VALID_REQUEST)

    assert response.status_code == status_code
    assert response.json()["error"]["code"] == code
    assert str(_VALID_REQUEST["prompt"]) not in response.text


def test_response_route_hides_secret_like_provider_exception_detail() -> None:
    client, headers = _client_with_session()
    app = cast(FastAPI, client.app)
    provider_key = "synthetic-provider-key-DoNotLog-321"

    class FailingService:
        def create_response(self, _request: ResponseRequest) -> AssistantResponse:
            raise InferenceExecutionError(f"upstream error included {provider_key}")

    app.state.response_service = FailingService()
    response = _post(client, headers, _VALID_REQUEST)

    assert response.status_code == 502
    assert response.json()["error"]["code"] == "inference_failed"
    assert provider_key not in response.text


def test_response_route_returns_safe_provider_rate_limit_and_retry_after() -> None:
    client, headers = _client_with_session()
    app = cast(FastAPI, client.app)

    class RateLimitedService:
        def create_response(self, _request: ResponseRequest) -> AssistantResponse:
            raise InferenceRateLimitError(12)

    app.state.response_service = RateLimitedService()
    response = _post(client, headers, _VALID_REQUEST)

    assert response.status_code == 429
    assert response.headers["retry-after"] == "12"
    assert response.json()["error"]["code"] == "rate_limited"
    assert response.json()["error"]["retryable"] is True
    assert "provider" not in response.text


def test_unconfigured_response_service_fails_closed() -> None:
    service = UnconfiguredResponseService()
    request = ResponseRequest.model_validate(_VALID_REQUEST)

    try:
        service.create_response(request)
    except InferenceUnavailableError:
        pass
    else:
        raise AssertionError("unconfigured service must not execute a response")


def test_response_route_openapi_declares_request_schema_and_session_auth() -> None:
    client = TestClient(create_app())  # pyright: ignore[reportUnknownMemberType]

    operation = client.get("/openapi.json").json()["paths"]["/api/v1/responses"]["post"]  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]

    assert (
        operation["requestBody"]["content"]["application/json"]["schema"]["$ref"]
        == "#/components/schemas/ResponseRequest"
    )
    assert operation["security"] == [{"HTTPBearer": []}]
    assert (
        operation["responses"]["200"]["content"]["application/json"]["schema"]["$ref"]
        == "#/components/schemas/AssistantResponse"
    )


def test_unknown_api_path_uses_normalized_not_found_error() -> None:
    client = TestClient(create_app())  # pyright: ignore[reportUnknownMemberType]

    response = client.get("/api/v1/not-a-route", headers={"Origin": _ORIGIN})  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]

    assert response.status_code == 404
    assert response.json()["error"]["code"] == "not_found"
    assert response.headers["x-request-id"] == response.json()["error"]["request_id"]
