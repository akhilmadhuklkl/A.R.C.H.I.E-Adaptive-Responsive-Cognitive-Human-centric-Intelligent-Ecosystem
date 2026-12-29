"""Local application-session lifecycle routes."""

from fastapi import APIRouter, Depends, Request, Response, status

from archie_api.authorization import AuthorizedSession, require_local_session
from archie_api.schemas.sessions import SessionCreatedResponse, SessionView

router = APIRouter(prefix="/sessions", tags=["sessions"])
_session_dependency = Depends(require_local_session)


@router.post("", response_model=SessionCreatedResponse, status_code=status.HTTP_201_CREATED)
def create_session(request: Request) -> SessionCreatedResponse:
    """Issue a temporary local-owner bearer session."""
    issued = request.app.state.session_store.create()
    return SessionCreatedResponse(
        session_id=issued.info.session_id,
        issued_at=issued.info.issued_at,
        last_seen_at=issued.info.last_seen_at,
        idle_expires_at=issued.info.idle_expires_at,
        absolute_expires_at=issued.info.absolute_expires_at,
        bearer_token=issued.bearer_token,
    )


@router.get("/current", response_model=SessionView)
def current_session(
    session: AuthorizedSession = _session_dependency,
) -> SessionView:
    """Return metadata for the active session, without the bearer token."""
    info = session.info
    return SessionView(
        session_id=info.session_id,
        issued_at=info.issued_at,
        last_seen_at=info.last_seen_at,
        idle_expires_at=info.idle_expires_at,
        absolute_expires_at=info.absolute_expires_at,
    )


@router.delete("/current", status_code=status.HTTP_204_NO_CONTENT)
def delete_current_session(
    request: Request,
    session: AuthorizedSession = _session_dependency,
) -> Response:
    """Revoke the current process-local application session."""
    request.app.state.conversation_store.clear_session(session.info.session_id)
    request.app.state.task_demo_store.clear_session(session.info.session_id)
    request.app.state.reminder_demo_store.clear_session(session.info.session_id)
    request.app.state.session_store.revoke(session.bearer_token)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
