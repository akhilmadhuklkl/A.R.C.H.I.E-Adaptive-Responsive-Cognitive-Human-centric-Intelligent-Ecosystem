"""Version 1 API routes."""

from fastapi import APIRouter, Request

from archie_api.routes.calendar_demo import router as calendar_demo_router
from archie_api.routes.conversations import router as conversations_router
from archie_api.routes.planning import router as planning_router
from archie_api.routes.reminders import router as reminders_router
from archie_api.routes.responses import router as responses_router
from archie_api.routes.sessions import router as sessions_router
from archie_api.routes.tasks import router as tasks_router
from archie_api.schemas.system import ApiStatusResponse

router = APIRouter(prefix="/api/v1", tags=["v1"])
router.include_router(sessions_router)
router.include_router(tasks_router)
router.include_router(reminders_router)
router.include_router(planning_router)
router.include_router(calendar_demo_router)
router.include_router(conversations_router)
router.include_router(responses_router)


@router.get("/status", response_model=ApiStatusResponse)
async def status(request: Request) -> ApiStatusResponse:
    """Report API-process readiness without claiming assistant capabilities."""
    return ApiStatusResponse(
        readiness=await request.app.state.get_readiness(),
    )
