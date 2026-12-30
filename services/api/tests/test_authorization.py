"""Tests for local session authorization and browser-origin controls."""

from datetime import timedelta
from typing import cast

from archie_api.main import create_app
from fastapi import FastAPI
from fastapi.testclient import TestClient
from httpx2 import Response

_ALLOWED_ORIGIN = "http://127.0.0.1:3000"


def _post(client: TestClient, path: str, headers: dict[str, str]) -> Response:
    response = client.post(path, headers=headers)  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]
    return response


def _get(client: TestClient, path: str, headers: dict[str, str]) -> Response:
    response = client.get(path, headers=headers)  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]
    return response


def _delete(client: TestClient, path: str, headers: dict[str, str]) -> Response:
    response = client.delete(path, headers=headers)  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]
    return response


def _options(client: TestClient, path: str, headers: dict[str, str]) -> Response:
    response = client.options(path, headers=headers)  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]
    return response


def _json(response: Response) -> dict[str, str]:
    return cast(dict[str, str], response.json())  # pyright: ignore[reportUnknownMemberType, reportUnknownArgumentType]


def test_session_creation_requires_configured_local_origin() -> None:
    client = TestClient(create_app())  # pyright: ignore[reportUnknownMemberType]

    missing_origin = _post(client, "/api/v1/sessions", {})
    remote_origin = _post(client, "/api/v1/sessions", {"Origin": "https://attacker.example"})
    allowed_origin = _post(client, "/api/v1/sessions", {"Origin": _ALLOWED_ORIGIN})

    assert missing_origin.status_code == 403
    assert remote_origin.status_code == 403
    assert allowed_origin.status_code == 201
    assert "x-request-id" in allowed_origin.headers["access-control-expose-headers"].lower()


def test_session_routes_require_a_valid_bearer_session() -> None:
    client = TestClient(create_app())  # pyright: ignore[reportUnknownMemberType]

    missing_token = _get(client, "/api/v1/sessions/current", {"Origin": _ALLOWED_ORIGIN})
    unknown_token = _get(
        client,
        "/api/v1/sessions/current",
        {"Origin": _ALLOWED_ORIGIN, "Authorization": "Bearer invalid"},
    )

    assert missing_token.status_code == 401
    assert unknown_token.status_code == 401


def test_session_can_be_created_inspected_and_revoked() -> None:
    client = TestClient(create_app())  # pyright: ignore[reportUnknownMemberType]
    origin_headers = {"Origin": _ALLOWED_ORIGIN}
    created = _post(client, "/api/v1/sessions", origin_headers)
    assert created.status_code == 201
    body = _json(created)
    token = body["bearer_token"]
    auth_headers = {**origin_headers, "Authorization": f"Bearer {token}"}

    current = _get(client, "/api/v1/sessions/current", auth_headers)
    revoked = _delete(client, "/api/v1/sessions/current", auth_headers)
    after_revocation = _get(client, "/api/v1/sessions/current", auth_headers)

    assert current.status_code == 200
    assert _json(current)["session_id"] == body["session_id"]
    assert "bearer_token" not in _json(current)
    assert revoked.status_code == 204
    assert after_revocation.status_code == 401


def test_expired_session_clears_all_associated_in_memory_state() -> None:
    client = TestClient(create_app())  # pyright: ignore[reportUnknownMemberType]
    app = cast(FastAPI, client.app)
    created = _post(client, "/api/v1/sessions", {"Origin": _ALLOWED_ORIGIN})
    body = _json(created)
    token = body["bearer_token"]
    session = app.state.session_store.get(token)
    assert session is not None

    app.state.task_demo_store.list_for_session(session.session_id)
    app.state.reminder_demo_store.list_for_session(session.session_id)
    app.state.conversation_store.create(
        session.session_id,
        session.absolute_expires_at,
    )
    app.state.session_store._clock = (  # pyright: ignore[reportPrivateUsage]
        lambda: session.absolute_expires_at + timedelta(seconds=1)
    )

    expired = _get(
        client,
        "/api/v1/sessions/current",
        {"Origin": _ALLOWED_ORIGIN, "Authorization": f"Bearer {token}"},
    )

    assert expired.status_code == 401
    assert app.state.conversation_store.active_count() == 0
    assert session.session_id not in app.state.task_demo_store._tasks_by_session  # pyright: ignore[reportPrivateUsage]
    assert session.session_id not in app.state.reminder_demo_store._states  # pyright: ignore[reportPrivateUsage]


def test_session_route_rejects_disallowed_origin_even_with_valid_token() -> None:
    client = TestClient(create_app())  # pyright: ignore[reportUnknownMemberType]
    created = _post(client, "/api/v1/sessions", {"Origin": _ALLOWED_ORIGIN})
    token = _json(created)["bearer_token"]

    response = _get(
        client,
        "/api/v1/sessions/current",
        {
            "Origin": "https://attacker.example",
            "Authorization": f"Bearer {token}",
        },
    )

    assert response.status_code == 403
    body = cast(dict[str, object], response.json())  # pyright: ignore[reportUnknownMemberType, reportUnknownArgumentType]
    error = cast(dict[str, str], body["error"])
    assert error["code"] == "permission_denied"
    assert response.headers["x-request-id"] == error["request_id"]


def test_cors_preflight_allows_only_configured_local_origin() -> None:
    client = TestClient(create_app())  # pyright: ignore[reportUnknownMemberType]
    allowed = _options(
        client,
        "/api/v1/sessions",
        {
            "Origin": _ALLOWED_ORIGIN,
            "Access-Control-Request-Method": "POST",
            "Access-Control-Request-Headers": "authorization,x-request-id",
        },
    )
    denied = _options(
        client,
        "/api/v1/sessions",
        {
            "Origin": "https://attacker.example",
            "Access-Control-Request-Method": "POST",
            "Access-Control-Request-Headers": "authorization",
        },
    )

    assert allowed.status_code == 200
    assert allowed.headers["access-control-allow-origin"] == _ALLOWED_ORIGIN
    assert "x-request-id" in allowed.headers["access-control-allow-headers"].lower()
    assert denied.status_code == 400
    assert denied.headers["content-type"].startswith("application/json")
    assert int(denied.headers["content-length"]) == len(denied.content)
    assert denied.json()["error"]["code"] == "invalid_request"
    assert denied.headers["x-request-id"] == denied.json()["error"]["request_id"]
    assert "access-control-allow-origin" not in denied.headers
