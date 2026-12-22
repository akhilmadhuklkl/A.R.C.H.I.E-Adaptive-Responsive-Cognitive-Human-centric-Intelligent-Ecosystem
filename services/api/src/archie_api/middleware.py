"""Browser-origin safeguards for the local API."""

from typing import cast
from uuid import RFC_4122, UUID, uuid4

from starlette.datastructures import Headers
from starlette.middleware.cors import CORSMiddleware
from starlette.responses import Response
from starlette.types import ASGIApp, Message, Receive, Scope, Send

from archie_api.error_handling import make_error_response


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
