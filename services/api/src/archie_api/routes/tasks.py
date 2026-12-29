"""Authenticated synthetic-only task workflow routes."""

from fastapi import APIRouter, Depends, HTTPException, Request, status

from archie_api.authorization import AuthorizedSession, require_local_session
from archie_api.schemas.tasks import (
    DemoTaskListResponse,
    DemoTaskStatusUpdate,
    DemoTaskView,
)

router = APIRouter(prefix="/tasks/demo", tags=["synthetic task demo"])
_session_dependency = Depends(require_local_session)


@router.get("", response_model=DemoTaskListResponse)
def list_demo_tasks(
    request: Request,
    session: AuthorizedSession = _session_dependency,
) -> DemoTaskListResponse:
    """List fixed synthetic tasks for the authenticated temporary session."""
    store = request.app.state.task_demo_store
    return DemoTaskListResponse(
        tasks=[
            DemoTaskView.model_validate(task)
            for task in store.list_for_session(session.info.session_id)
        ]
    )


@router.patch("/{task_id}/status", response_model=DemoTaskView)
def update_demo_task_status(
    task_id: str,
    payload: DemoTaskStatusUpdate,
    request: Request,
    session: AuthorizedSession = _session_dependency,
) -> DemoTaskView:
    """Complete or reopen one known sample task using optimistic revision checks."""
    store = request.app.state.task_demo_store
    current_tasks = store.list_for_session(session.info.session_id)
    current = next((task for task in current_tasks if task.task_id == task_id), None)
    if current is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Sample task not found.")
    if current.revision != payload.expected_revision:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Sample task changed. Refresh the list before updating it.",
        )
    updated = store.set_status(
        session.info.session_id,
        task_id,
        payload.status,
        payload.expected_revision,
    )
    if updated is None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Sample task changed. Refresh the list before updating it.",
        )
    return DemoTaskView.model_validate(updated)
