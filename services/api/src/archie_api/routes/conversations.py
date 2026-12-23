"""Authenticated routes for ephemeral active conversations."""

import asyncio
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Request, Response, status

from archie_api.authorization import AuthorizedSession, require_local_session
from archie_api.conversations import ContextBudgetExceededError, ConversationBusyError
from archie_api.routes.response_execution import ClientDisconnected, execute_response
from archie_api.schemas.conversations import (
    ConversationCreatedResponse,
    ConversationResetResponse,
    ConversationResponseRequest,
    ConversationTurnResponse,
)
from archie_api.schemas.responses import AssistantResponse
from archie_api.services.responses import (
    InferenceExecutionError,
    InferenceRateLimitError,
    InferenceTimeoutError,
    InferenceUnavailableError,
)

router = APIRouter(prefix="/conversations", tags=["conversations"])
_session_dependency = Depends(require_local_session)


@router.post("", response_model=ConversationCreatedResponse, status_code=status.HTTP_201_CREATED)
def create_conversation(
    request: Request,
    session: AuthorizedSession = _session_dependency,
) -> ConversationCreatedResponse:
    """Create a process-local conversation bound to the current app session."""
    info = request.app.state.conversation_store.create(
        session.info.session_id,
        session.info.absolute_expires_at,
    )
    return ConversationCreatedResponse(
        conversation_id=info.conversation_id,
        expires_at=info.expires_at,
    )


@router.post(
    "/{conversation_id}/responses",
    response_model=ConversationTurnResponse,
)
async def create_conversation_response(
    conversation_id: str,
    request: Request,
    payload: ConversationResponseRequest,
    session: AuthorizedSession = _session_dependency,
) -> ConversationTurnResponse | Response:
    """Generate one turn using bounded context owned by this API session."""
    store = request.app.state.conversation_store
    try:
        snapshot = store.begin_turn(
            session.info.session_id,
            conversation_id,
            payload.prompt,
            session.info.absolute_expires_at,
        )
    except ConversationBusyError as exc:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="A response is already being generated for this conversation.",
        ) from exc
    except ContextBudgetExceededError as exc:
        raise HTTPException(
            status_code=status.HTTP_413_CONTENT_TOO_LARGE,
            detail="The prompt exceeds the configured local context budget.",
        ) from exc
    if snapshot is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="The requested conversation was not found.",
        )

    try:
        response: AssistantResponse = await execute_response(
            request,
            payload,
            context=snapshot.context,
        )
    except ClientDisconnected:
        store.abandon_turn(snapshot)
        return Response(status_code=499)
    except asyncio.CancelledError:
        store.abandon_turn(snapshot)
        raise
    except InferenceRateLimitError as exc:
        store.abandon_turn(snapshot)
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
        store.abandon_turn(snapshot)
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="The selected inference route is not available.",
        ) from exc
    except InferenceTimeoutError as exc:
        store.abandon_turn(snapshot)
        raise HTTPException(
            status_code=status.HTTP_504_GATEWAY_TIMEOUT,
            detail="The inference request timed out.",
        ) from exc
    except InferenceExecutionError as exc:
        store.abandon_turn(snapshot)
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="The inference service could not complete the request.",
        ) from exc
    except Exception:
        store.abandon_turn(snapshot)
        raise

    info = store.complete_turn(snapshot, payload.prompt, response.content)
    if info is None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="The conversation changed before the response could be saved.",
        )
    request_id = UUID(str(getattr(request.state, "request_id", "")))
    return ConversationTurnResponse(
        conversation_id=conversation_id,
        request_id=request_id,
        expires_at=info.expires_at,
        content=response.content,
        model=response.model,
        metadata=response.metadata,
        metrics=response.metrics,
        context_truncated=snapshot.context_truncated,
    )


@router.delete(
    "/{conversation_id}",
    response_model=ConversationResetResponse,
)
def reset_conversation(
    conversation_id: str,
    request: Request,
    session: AuthorizedSession = _session_dependency,
) -> ConversationResetResponse:
    """Delete application-managed context for the owned active conversation."""
    try:
        reset = request.app.state.conversation_store.reset(
            session.info.session_id,
            conversation_id,
        )
    except ConversationBusyError as exc:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="A response is being generated for this conversation.",
        ) from exc
    if not reset:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="The requested conversation was not found.",
        )
    return ConversationResetResponse(conversation_id=conversation_id, status="reset")
