"""Validated response request boundary without inference dispatch."""

from fastapi import APIRouter, Depends, HTTPException, status

from archie_api.authorization import AuthorizedSession, require_local_session
from archie_api.schemas.requests import ResponseRequest

router = APIRouter(prefix="/responses", tags=["responses"])
_session_dependency = Depends(require_local_session)


@router.post("", status_code=status.HTTP_503_SERVICE_UNAVAILABLE)
def create_response(
    request: ResponseRequest,
    _session: AuthorizedSession = _session_dependency,
) -> None:
    """Validate an authenticated response request without sending it to a model."""
    del request
    raise HTTPException(
        status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
        detail="Inference is not configured for this API process.",
    )
