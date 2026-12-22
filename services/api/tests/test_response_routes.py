"""Tests for the authenticated, validated response API boundary."""

from collections.abc import Mapping
from typing import cast

from archie_api.main import create_app
from fastapi.testclient import TestClient
from httpx import Response

_ORIGIN = "http://127.0.0.1:3000"
_VALID_REQUEST = {
    "prompt": "Synthetic test request",
    "route_mode": "offline_local",
    "stream": False,
}


def _post(client: TestClient, headers: dict[str, str], payload: Mapping[str, object]) -> Response:
    response = client.post("/api/v1/responses", headers=headers, json=payload)  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]
    return cast(Response, response)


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


def test_response_route_openapi_declares_request_schema_and_session_auth() -> None:
    client = TestClient(create_app())  # pyright: ignore[reportUnknownMemberType]

    operation = client.get("/openapi.json").json()["paths"]["/api/v1/responses"]["post"]  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]

    assert (
        operation["requestBody"]["content"]["application/json"]["schema"]["$ref"]
        == "#/components/schemas/ResponseRequest"
    )
    assert operation["security"] == [{"HTTPBearer": []}]


def test_unknown_api_path_uses_normalized_not_found_error() -> None:
    client = TestClient(create_app())  # pyright: ignore[reportUnknownMemberType]

    response = client.get("/api/v1/not-a-route", headers={"Origin": _ORIGIN})  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]
    result = cast(Response, response)

    assert result.status_code == 404
    assert result.json()["error"]["code"] == "not_found"
    assert result.headers["x-request-id"] == result.json()["error"]["request_id"]
