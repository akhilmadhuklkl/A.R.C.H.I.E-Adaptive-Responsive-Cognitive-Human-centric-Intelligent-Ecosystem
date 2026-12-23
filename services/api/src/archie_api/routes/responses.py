"""Authenticated response request and local inference boundary."""

import asyncio

from fastapi import APIRouter, Depends, HTTPException, Request, Response, status

from archie_api.authorization import AuthorizedSession, require_local_session
from archie_api.routes.response_execution import ClientDisconnected, execute_response
from archie_api.schemas.requests import ResponseRequest
from archie_api.schemas.responses import AssistantResponse
from archie_api.services.responses import (
    InferenceExecutionError,
    InferenceRateLimitError,
    InferenceTimeoutError,
    InferenceUnavailableError,
)

router = APIRouter(prefix="/responses", tags=["responses"])
_session_dependency = Depends(require_local_session)


@router.post("", response_model=AssistantResponse)
async def create_response(
    request: Request,
    payload: ResponseRequest,
    _session: AuthorizedSession = _session_dependency,
) -> AssistantResponse | Response:
    """Return a response through the configured, explicit local inference route."""
    try:
        return await execute_response(request, payload)
    except ClientDisconnected:
        return Response(status_code=499)
    except asyncio.CancelledError:
        raise
    except InferenceRateLimitError as exc:
        headers = (
            {"Retry-After": str(exc.retry_after_seconds)}
            if exc.retry_after_seconds is not None
            else None
        )
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail="The inference route is rate-limited. Wait before retrying.",
            headers=headers,
        ) from exc
    except InferenceUnavailableError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="The selected inference route is not available.",
        ) from exc
    except InferenceTimeoutError as exc:
        raise HTTPException(
            status_code=status.HTTP_504_GATEWAY_TIMEOUT,
            detail="The inference request timed out.",
        ) from exc
    except InferenceExecutionError as exc:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="The inference service could not complete the request.",
        ) from exc
