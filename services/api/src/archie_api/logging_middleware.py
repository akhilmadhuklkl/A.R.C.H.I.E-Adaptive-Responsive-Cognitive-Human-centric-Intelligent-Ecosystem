"""Emit structured metadata for versioned API requests."""

import logging
from time import perf_counter
from typing import cast

from starlette.types import ASGIApp, Message, Receive, Scope, Send


class ApiRequestLoggingMiddleware:
    """Log API method, route template, status, and duration without request data."""

    def __init__(self, app: ASGIApp) -> None:
        self.app = app
        self.logger = logging.getLogger("archie.api")

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] != "http" or not scope.get("path", "").startswith("/api/v1/"):
            await self.app(scope, receive, send)
            return

        started = perf_counter()
        response_status = 500

        async def capture_response_start(message: Message) -> None:
            nonlocal response_status
            if message["type"] == "http.response.start":
                response_status = int(message["status"])
            await send(message)

        try:
            await self.app(scope, receive, capture_response_start)
        finally:
            route = scope.get("route")
            route_template = getattr(route, "path", None)
            if not isinstance(route_template, str):
                known_routes = {
                    "/api/v1/sessions": "/sessions",
                    "/api/v1/sessions/current": "/sessions/current",
                    "/api/v1/responses": "/responses",
                    "/api/v1/status": "/status",
                }
                route_template = known_routes.get(str(scope.get("path", "")), "/unmatched")
            duration_ms = round((perf_counter() - started) * 1000, 2)
            self.logger.info(
                "api_request_completed",
                extra={
                    "archie_event": "api_request_completed",
                    "archie_method": str(scope.get("method", "UNKNOWN")).upper(),
                    "archie_route": route_template,
                    "archie_status_code": response_status,
                    "archie_duration_ms": duration_ms,
                    "archie_request_id": self._request_id(scope),
                },
            )

    @staticmethod
    def _request_id(scope: Scope) -> str:
        state = cast(dict[str, object], scope.get("state", {}))
        request_id = state.get("request_id")
        if isinstance(request_id, str):
            return request_id
        return ""
