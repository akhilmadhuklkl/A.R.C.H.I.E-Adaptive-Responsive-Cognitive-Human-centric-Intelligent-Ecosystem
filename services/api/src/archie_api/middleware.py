"""Browser-origin safeguards for the local API."""

from starlette.datastructures import Headers
from starlette.responses import JSONResponse
from starlette.types import ASGIApp, Receive, Scope, Send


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
                response = JSONResponse(
                    status_code=403,
                    content={"detail": "Request origin is not allowed."},
                )
                await response(scope, receive, send)
                return

        await self.app(scope, receive, send)
