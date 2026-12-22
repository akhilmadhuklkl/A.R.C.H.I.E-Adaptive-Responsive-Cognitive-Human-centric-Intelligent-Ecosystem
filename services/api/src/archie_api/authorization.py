"""Session authorization for the single local owner."""

from dataclasses import dataclass

from fastapi import Depends, HTTPException, Request, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from archie_api.sessions import SessionInfo

_bearer_scheme = HTTPBearer(auto_error=False)
_bearer_credentials = Depends(_bearer_scheme)


@dataclass(frozen=True, slots=True)
class AuthorizedSession:
    """Validated session context for a protected local API operation."""

    info: SessionInfo
    bearer_token: str


def require_local_session(
    request: Request,
    credentials: HTTPAuthorizationCredentials | None = _bearer_credentials,
) -> AuthorizedSession:
    """Require an active process-local bearer session before a protected route."""
    if credentials is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="A valid local session is required.",
            headers={"WWW-Authenticate": "Bearer"},
        )

    session_store = request.app.state.session_store
    session_info = session_store.get(credentials.credentials)
    if session_info is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="A valid local session is required.",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return AuthorizedSession(info=session_info, bearer_token=credentials.credentials)
