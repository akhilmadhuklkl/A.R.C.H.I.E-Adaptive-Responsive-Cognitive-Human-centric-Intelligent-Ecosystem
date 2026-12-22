"""Validated response request boundary without inference dispatch."""

from fastapi import APIRouter, Depends, HTTPException, Request, status

from archie_api.authorization import AuthorizedSession, require_local_session
from archie_api.schemas.requests import ResponseRequest
from archie_api.services.responses import InferenceUnavailableError

router = APIRouter(prefix="/responses", tags=["responses"])
_session_dependency = Depends(require_local_session)


@router.post("", status_code=status.HTTP_503_SERVICE_UNAVAILABLE)
def create_response(
    request: Request,
    payload: ResponseRequest,
    _session: AuthorizedSession = _session_dependency,
) -> None:
    """Validate an authenticated response request without sending it to a model."""
    try:
        request.app.state.response_service.create_response(payload)
    except InferenceUnavailableError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Inference is not configured for this API process.",
        ) from exc
