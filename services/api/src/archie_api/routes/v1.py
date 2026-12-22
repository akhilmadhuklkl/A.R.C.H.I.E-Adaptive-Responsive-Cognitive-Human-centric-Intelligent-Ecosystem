"""Version 1 API routes."""

from fastapi import APIRouter

from archie_api.routes.responses import router as responses_router
from archie_api.routes.sessions import router as sessions_router
from archie_api.schemas.system import ApiStatusResponse, ReadinessChecks, ReadinessResponse

router = APIRouter(prefix="/api/v1", tags=["v1"])
router.include_router(sessions_router)
router.include_router(responses_router)


@router.get("/status", response_model=ApiStatusResponse)
def status() -> ApiStatusResponse:
    """Report API-process readiness without claiming assistant capabilities."""
    return ApiStatusResponse(
        readiness=ReadinessResponse(checks=ReadinessChecks()),
    )
