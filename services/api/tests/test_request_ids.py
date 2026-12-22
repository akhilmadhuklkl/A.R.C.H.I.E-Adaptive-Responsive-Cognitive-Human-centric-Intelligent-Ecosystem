"""Tests for request-wide identifier generation and propagation."""

from uuid import UUID, uuid4

from archie_api.main import create_app
from fastapi.testclient import TestClient
from httpx2 import Response


def _get(client: TestClient, headers: dict[str, str]) -> Response:
    response = client.get("/api/v1/status", headers=headers)  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]
    return response


def test_missing_request_id_is_generated_and_returned_on_success() -> None:
    client = TestClient(create_app())  # pyright: ignore[reportUnknownMemberType]

    response = _get(client, {})

    request_id = UUID(response.headers["x-request-id"])
    assert request_id.version == 4


def test_valid_client_request_id_is_preserved() -> None:
    client = TestClient(create_app())  # pyright: ignore[reportUnknownMemberType]
    supplied_id = str(uuid4())

    response = _get(client, {"X-Request-ID": supplied_id})

    assert response.headers["x-request-id"] == supplied_id


def test_invalid_client_request_id_is_replaced_and_not_echoed() -> None:
    client = TestClient(create_app())  # pyright: ignore[reportUnknownMemberType]
    invalid_id = "private-user-data-is-not-an-id"

    response = _get(client, {"X-Request-ID": invalid_id})

    generated_id = response.headers["x-request-id"]
    assert UUID(generated_id).version == 4
    assert generated_id != invalid_id
    assert invalid_id not in response.text


def test_error_body_and_response_header_share_the_request_id() -> None:
    client = TestClient(create_app())  # pyright: ignore[reportUnknownMemberType]
    supplied_id = str(uuid4())

    response = client.post(
        "/api/v1/responses",
        headers={"Origin": "http://127.0.0.1:3000", "X-Request-ID": supplied_id},
        json={"prompt": "synthetic request", "route_mode": "offline_local", "stream": False},
    )  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]

    assert response.status_code == 401
    assert response.headers["x-request-id"] == supplied_id
    assert response.json()["error"]["request_id"] == supplied_id
