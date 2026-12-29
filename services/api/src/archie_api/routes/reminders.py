"""Authenticated synthetic-only reminder preview and confirmation routes."""

from fastapi import APIRouter, Depends, HTTPException, Request, status

from archie_api.authorization import AuthorizedSession, require_local_session
from archie_api.schemas.reminders import (
    DemoReminderListResponse,
    DemoReminderView,
    ReminderConfirmRequest,
    ReminderDraftRequest,
    ReminderDraftView,
    ReminderScheduleOptionView,
    ReminderTaskOptionView,
)

router = APIRouter(prefix="/reminders/demo", tags=["synthetic reminder demo"])
_session_dependency = Depends(require_local_session)


@router.get("", response_model=DemoReminderListResponse)
def list_demo_reminders(
    request: Request,
    session: AuthorizedSession = _session_dependency,
) -> DemoReminderListResponse:
    """List the fixed choices and confirmed samples for one local session."""
    revision, tasks, schedules, reminders = request.app.state.reminder_demo_store.list_for_session(
        session.info.session_id
    )
    return DemoReminderListResponse(
        revision=revision,
        tasks=[ReminderTaskOptionView.model_validate(task) for task in tasks],
        schedules=[ReminderScheduleOptionView.model_validate(item) for item in schedules],
        reminders=[DemoReminderView.model_validate(item) for item in reminders],
    )


@router.post("/drafts", response_model=ReminderDraftView, status_code=status.HTTP_201_CREATED)
def prepare_demo_reminder(
    payload: ReminderDraftRequest,
    request: Request,
    session: AuthorizedSession = _session_dependency,
) -> ReminderDraftView:
    """Prepare a fixed-choice reminder preview without creating a reminder."""
    result, preview = request.app.state.reminder_demo_store.prepare(
        session.info.session_id,
        payload.task_id,
        payload.schedule_id,
        payload.expected_revision,
    )
    if result == "not_found":
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Sample task or schedule option not found.",
        )
    if result == "stale":
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Sample reminder options changed. Refresh before preparing again.",
        )
    if preview is None:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)
    return ReminderDraftView.model_validate(preview)


@router.post("/confirm", response_model=DemoReminderView, status_code=status.HTTP_201_CREATED)
def confirm_demo_reminder(
    payload: ReminderConfirmRequest,
    request: Request,
    session: AuthorizedSession = _session_dependency,
) -> DemoReminderView:
    """Create the temporary sample only after explicit preview confirmation."""
    result, reminder = request.app.state.reminder_demo_store.confirm(
        session.info.session_id,
        payload.draft_id,
        payload.expected_revision,
    )
    if result == "not_found":
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Sample reminder preview not found.",
        )
    if result == "stale":
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Sample reminder changed. Refresh and prepare a new preview.",
        )
    if result == "already_confirmed":
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="This sample reminder preview was already confirmed.",
        )
    if reminder is None:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)
    return DemoReminderView.model_validate(reminder)
