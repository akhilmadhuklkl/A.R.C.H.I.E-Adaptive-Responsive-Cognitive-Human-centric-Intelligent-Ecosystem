"""Normalize API failures without exposing request or internal data."""

from collections.abc import Mapping
from uuid import uuid4

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from archie_api.schemas.errors import ErrorDetail, ErrorResponse

_ERRORS: dict[int, tuple[str, str, bool]] = {
    400: ("invalid_request", "The request is invalid.", False),
    401: ("authentication_required", "A valid local session is required.", False),
    403: ("permission_denied", "This request is not allowed.", False),
    404: ("not_found", "The requested resource was not found.", False),
    405: ("method_not_allowed", "This request method is not allowed.", False),
    409: ("request_state_conflict", "The request conflicts with the current state.", False),
    413: ("request_too_large", "The request exceeds the allowed size.", False),
    415: ("unsupported_media_type", "The request content type is not supported.", False),
    429: ("rate_limited", "Too many requests. Try again later.", True),
    422: ("invalid_request", "The request is invalid.", False),
    503: ("route_unavailable", "The selected inference route is not available.", False),
    502: ("inference_failed", "The inference service could not complete the request.", False),
    504: ("inference_timeout", "The inference request timed out.", False),
}


def make_error_response(
    status_code: int,
    headers: Mapping[str, str] | None = None,
    request_id: str | None = None,
) -> JSONResponse:
    """Build a safe error envelope and matching response request identifier."""
    if status_code not in _ERRORS and status_code != 500:
        status_code = 500
    code, message, retryable = _ERRORS.get(
        status_code,
        ("internal_error", "The API could not complete the request.", False),
    )
    request_id = request_id or str(uuid4())
    body = ErrorResponse(
        error=ErrorDetail(
            code=code,
            message=message,
            retryable=retryable,
            request_id=request_id,
        )
    )
    response_headers = dict(headers or {})
    response_headers["X-Request-ID"] = request_id
    return JSONResponse(
        status_code=status_code,
        content=body.model_dump(mode="json"),
        headers=response_headers,
    )


def install_error_handlers(app: FastAPI) -> None:
    """Install stable handlers for validation, HTTP, and unexpected failures."""

    @app.exception_handler(RequestValidationError)
    async def handle_validation_error(
        request: Request,
        _exception: RequestValidationError,
    ) -> JSONResponse:
        return make_error_response(400, request_id=getattr(request.state, "request_id", None))

    @app.exception_handler(StarletteHTTPException)
    async def handle_http_error(
        request: Request,
        exception: StarletteHTTPException,
    ) -> JSONResponse:
        return make_error_response(
            exception.status_code,
            exception.headers,
            request_id=getattr(request.state, "request_id", None),
        )

    @app.exception_handler(Exception)
    async def handle_unexpected_error(request: Request, _exception: Exception) -> JSONResponse:
        return make_error_response(500, request_id=getattr(request.state, "request_id", None))
