"""Browser-origin safeguards for the local API."""

from starlette.datastructures import Headers
from starlette.middleware.cors import CORSMiddleware
from starlette.responses import Response
from starlette.types import ASGIApp, Receive, Scope, Send

from archie_api.error_handling import make_error_response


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
            return make_error_response(response.status_code, headers)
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
                response = make_error_response(403)
                await response(scope, receive, send)
                return

        await self.app(scope, receive, send)
