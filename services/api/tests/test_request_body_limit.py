"""Tests for the API total request-body size limit."""

import asyncio
from typing import cast

from archie_api.main import create_app
from archie_api.middleware import MAX_REQUEST_BODY_BYTES, RequestBodyLimitMiddleware
from fastapi import FastAPI
from fastapi.testclient import TestClient
from httpx2 import Response
from starlette.types import Message, Receive, Scope, Send

_ORIGIN = "http://127.0.0.1:3000"


def _client_with_session() -> tuple[TestClient, dict[str, str]]:
    client = TestClient(create_app())  # pyright: ignore[reportUnknownMemberType]
    created = client.post("/api/v1/sessions", headers={"Origin": _ORIGIN})  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]
    token = cast(dict[str, str], created.json())["bearer_token"]  # pyright: ignore[reportUnknownArgumentType, reportUnknownMemberType]
    return client, {"Origin": _ORIGIN, "Authorization": f"Bearer {token}"}


def test_api_rejects_request_larger_than_total_body_limit() -> None:
    client, headers = _client_with_session()
    private_content = b"s" * (MAX_REQUEST_BODY_BYTES + 1)

    response: Response = client.post(
        "/api/v1/responses",
        headers=headers,
        content=private_content,
    )  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]

    assert response.status_code == 413
    assert response.json()["error"]["code"] == "request_too_large"
    assert response.json()["error"]["request_id"] == response.headers["x-request-id"]
    assert "s" * 100 not in response.text


def test_disallowed_origin_is_rejected_before_body_processing() -> None:
    client = TestClient(create_app())  # pyright: ignore[reportUnknownMemberType]

    response = client.post(
        "/api/v1/responses",
        headers={"Origin": "https://attacker.example"},
        content=b"x" * (MAX_REQUEST_BODY_BYTES + 1),
    )  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]

    assert response.status_code == 403
    assert response.json()["error"]["code"] == "permission_denied"


def test_streamed_body_limit_rejects_before_calling_application() -> None:
    async def exercise() -> tuple[bool, int]:
        called = False
        sent: list[Message] = []

        async def app(scope: Scope, receive: Receive, send: Send) -> None:
            nonlocal called
            called = True
            await receive()
            await send({"type": "http.response.start", "status": 204, "headers": []})
            await send({"type": "http.response.body", "body": b""})

        events = [
            {"type": "http.request", "body": b"123", "more_body": True},
            {"type": "http.request", "body": b"45", "more_body": False},
        ]

        async def receive() -> Message:
            return events.pop(0)

        async def send(message: Message) -> None:
            sent.append(message)

        scope: Scope = {
            "type": "http",
            "asgi": {"version": "3.0"},
            "http_version": "1.1",
            "method": "POST",
            "scheme": "http",
            "path": "/api/v1/responses",
            "raw_path": b"/api/v1/responses",
            "query_string": b"",
            "headers": [],
            "server": ("127.0.0.1", 8000),
            "client": ("127.0.0.1", 12345),
            "state": {"request_id": "test-request-id"},
        }
        middleware = RequestBodyLimitMiddleware(app, max_body_bytes=4)
        await middleware(scope, receive, send)
        status_message = next(
            message for message in sent if message["type"] == "http.response.start"
        )
        return called, int(status_message["status"])

    called, response_status = asyncio.run(exercise())

    assert called is False
    assert response_status == 413


def test_body_at_limit_is_replayed_unchanged_to_application() -> None:
    async def exercise() -> tuple[bool, bytes]:
        called = False
        received = bytearray()
        sent: list[Message] = []

        async def app(scope: Scope, receive: Receive, send: Send) -> None:
            nonlocal called
            called = True
            while True:
                message = await receive()
                received.extend(message.get("body", b""))
                if not message.get("more_body", False):
                    break
            await send({"type": "http.response.start", "status": 204, "headers": []})
            await send({"type": "http.response.body", "body": b""})

        events = [
            {"type": "http.request", "body": b"12", "more_body": True},
            {"type": "http.request", "body": b"34", "more_body": False},
        ]

        async def receive() -> Message:
            return events.pop(0)

        async def send(message: Message) -> None:
            sent.append(message)

        scope: Scope = {
            "type": "http",
            "asgi": {"version": "3.0"},
            "http_version": "1.1",
            "method": "POST",
            "scheme": "http",
            "path": "/api/v1/responses",
            "raw_path": b"/api/v1/responses",
            "query_string": b"",
            "headers": [],
            "server": ("127.0.0.1", 8000),
            "client": ("127.0.0.1", 12345),
            "state": {},
        }
        middleware = RequestBodyLimitMiddleware(app, max_body_bytes=4)
        await middleware(scope, receive, send)
        status_message = next(
            message for message in sent if message["type"] == "http.response.start"
        )
        assert status_message["status"] == 204
        return called, bytes(received)

    called, body = asyncio.run(exercise())

    assert called is True
    assert body == b"1234"


def test_request_body_limit_is_installed_on_api_app() -> None:
    app = create_app()

    assert isinstance(app, FastAPI)
    assert any(middleware.cls is RequestBodyLimitMiddleware for middleware in app.user_middleware)
    assert MAX_REQUEST_BODY_BYTES == 128 * 1024
