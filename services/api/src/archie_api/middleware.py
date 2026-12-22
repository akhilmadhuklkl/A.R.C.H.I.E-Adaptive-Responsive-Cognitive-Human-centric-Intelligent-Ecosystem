"""Browser-origin safeguards for the local API."""

from collections import deque
from threading import Lock
from time import monotonic
from typing import cast
from uuid import RFC_4122, UUID, uuid4

from starlette.datastructures import Headers
from starlette.middleware.cors import CORSMiddleware
from starlette.responses import Response
from starlette.types import ASGIApp, Message, Receive, Scope, Send

from archie_api.error_handling import make_error_response

MAX_REQUEST_BODY_BYTES = 128 * 1024


class RequestBodyLimitMiddleware:
    """Reject oversized API bodies before downstream parsing or buffering."""

    def __init__(self, app: ASGIApp, max_body_bytes: int = MAX_REQUEST_BODY_BYTES) -> None:
        if max_body_bytes <= 0:
            raise ValueError("maximum request body size must be positive")
        self.app = app
        self.max_body_bytes = max_body_bytes

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] != "http" or not scope.get("path", "").startswith("/api/v1/"):
            await self.app(scope, receive, send)
            return

        headers = Headers(scope=scope)
        content_length = headers.get("content-length")
        if content_length is not None:
            try:
                declared_size = int(content_length)
            except ValueError:
                declared_size = 0
            if declared_size > self.max_body_bytes:
                await self._reject(scope, receive, send)
                return

        messages: list[Message] = []
        received_size = 0
        while True:
            message = await receive()
            messages.append(message)
            if message["type"] == "http.disconnect":
                break
            if message["type"] != "http.request":
                continue
            received_size += len(message.get("body", b""))
            if received_size > self.max_body_bytes:
                await self._reject(scope, receive, send)
                return
            if not message.get("more_body", False):
                break

        replay = list(messages)

        async def replay_receive() -> Message:
            if replay:
                return replay.pop(0)
            return await receive()

        await self.app(scope, replay_receive, send)

    @staticmethod
    async def _reject(scope: Scope, receive: Receive, send: Send) -> None:
        state_value = scope.get("state", {})
        request_id: str | None = None
        if isinstance(state_value, dict):
            state = cast(dict[str, object], state_value)
            candidate = state.get("request_id")
            if isinstance(candidate, str):
                request_id = candidate
        response = make_error_response(
            413,
            request_id=request_id,
        )
        await response(scope, receive, send)


class RateLimitMiddleware:
    """Apply a bounded in-memory sliding window to versioned API requests."""

    def __init__(
        self,
        app: ASGIApp,
        requests: int = 120,
        window_seconds: int = 60,
    ) -> None:
        if requests < 1 or window_seconds < 1:
            raise ValueError("rate limit values must be positive")
        self.app = app
        self.requests = requests
        self.window_seconds = window_seconds
        self._entries: dict[str, deque[float]] = {}
        self._lock = Lock()

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] != "http" or not scope.get("path", "").startswith("/api/v1/"):
            await self.app(scope, receive, send)
            return
        client = scope.get("client")
        key = str(client[0]) if client is not None else "unknown"
        now = monotonic()
        with self._lock:
            timestamps = self._entries.setdefault(key, deque())
            while timestamps and now - timestamps[0] >= self.window_seconds:
                timestamps.popleft()
            limited = len(timestamps) >= self.requests
            if not limited:
                timestamps.append(now)
                retry_after = 0
            else:
                retry_after = max(1, int(self.window_seconds - (now - timestamps[0]) + 0.999))
        if not limited:
            await self.app(scope, receive, send)
            return
        state_value = scope.get("state", {})
        state = cast(dict[str, object], state_value) if isinstance(state_value, dict) else {}
        request_id = state.get("request_id")
        response = make_error_response(
            429,
            headers={"Retry-After": str(retry_after)},
            request_id=request_id if isinstance(request_id, str) else None,
        )
        await response(scope, receive, send)


class RequestIdMiddleware:
    """Validate or create one request ID and carry it through the API response."""

    def __init__(self, app: ASGIApp) -> None:
        self.app = app

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] != "http" or not scope.get("path", "").startswith("/api/v1/"):
            await self.app(scope, receive, send)
            return

        incoming = Headers(scope=scope).get("x-request-id")
        request_id = self._validated_request_id(incoming) or str(uuid4())
        state = scope.setdefault("state", {})
        state["request_id"] = request_id
        scope["headers"] = [
            (name, value) for name, value in scope["headers"] if name.lower() != b"x-request-id"
        ] + [(b"x-request-id", request_id.encode("ascii"))]

        async def add_request_id(message: Message) -> None:
            if message["type"] == "http.response.start":
                headers = message["headers"]
                message["headers"] = [
                    (name, value) for name, value in headers if name.lower() != b"x-request-id"
                ] + [(b"x-request-id", request_id.encode("ascii"))]
            await send(message)

        await self.app(scope, receive, add_request_id)

    @staticmethod
    def _validated_request_id(value: str | None) -> str | None:
        if value is None or len(value) != 36:
            return None
        try:
            parsed = UUID(value)
        except ValueError:
            return None
        if parsed.version != 4 or parsed.variant != RFC_4122 or str(parsed) != value.lower():
            return None
        return str(parsed)


class NormalizedCORSMiddleware(CORSMiddleware):
    """Keep CORS preflight failures in the API's JSON error format."""

    def preflight_response(self, request_headers: Headers) -> Response:
        response = super().preflight_response(request_headers)
        if response.status_code >= 400:
            headers = {
                name: value
                for name, value in response.headers.items()
                if name.lower() not in {"content-length", "content-type"}
            }
            return make_error_response(
                response.status_code,
                headers,
                request_id=request_headers.get("x-request-id"),
            )
        return response


class LocalOriginMiddleware:
    """Require an allowlisted browser Origin for session and write requests."""

    def __init__(self, app: ASGIApp, allowed_origins: list[str]) -> None:
        self.app = app
        self.allowed_origins = frozenset(allowed_origins)

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return

        path = scope.get("path", "")
        method = scope.get("method", "GET").upper()
        is_api = path.startswith("/api/v1/")
        is_session_route = path.startswith("/api/v1/sessions")
        is_write = method in {"POST", "PUT", "PATCH", "DELETE"}
        if is_api and (is_session_route or is_write):
            origin = Headers(scope=scope).get("origin")
            if origin not in self.allowed_origins:
                request_id = self._request_id(scope)
                response = make_error_response(403, request_id=request_id)
                await response(scope, receive, send)
                return

        await self.app(scope, receive, send)

    @staticmethod
    def _request_id(scope: Scope) -> str | None:
        state = scope.get("state", {})
        if isinstance(state, dict):
            request_id = cast(dict[str, object], state).get("request_id")
            if isinstance(request_id, str):
                return request_id
        return None
