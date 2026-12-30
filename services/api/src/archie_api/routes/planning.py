"""Authenticated read-only synthetic daily planning route."""

from fastapi import APIRouter, Depends, Request

from archie_api.authorization import AuthorizedSession, require_local_session
from archie_api.schemas.daily_plan import (
    DailyPlanReminderView,
    DailyPlanResponse,
    DailyPlanTaskView,
)

router = APIRouter(prefix="/planning/demo", tags=["synthetic daily plan demo"])
_session_dependency = Depends(require_local_session)
_TASK_ORDER = {
    "sample-review-outline": 1,
    "sample-check-calendar": 2,
    "sample-organize-notes": 3,
}
_TASK_REASON = "Active sample task placed in the fixed demo order; no personal priority is inferred."
_REMINDER_NOTE = (
    "Confirmed sample reminders are references only. No clock time, timer, or delivery is calculated."
)


@router.get("/daily", response_model=DailyPlanResponse)
def get_daily_plan_proposal(
    request: Request,
    session: AuthorizedSession = _session_dependency,
) -> DailyPlanResponse:
    """Return a fixed-order planning proposal without changing source records."""
    session_id = session.info.session_id
    task_store = request.app.state.task_demo_store
    reminder_store = request.app.state.reminder_demo_store
    tasks = task_store.list_for_session(session_id)
    _, _, _, reminders = reminder_store.list_for_session(session_id)
    active_tasks = sorted(
        (task for task in tasks if task.status == "active"),
        key=lambda task: (_TASK_ORDER.get(task.task_id, 99), task.task_id),
    )
    return DailyPlanResponse(
        tasks=[
            DailyPlanTaskView(
                task_id=task.task_id,
                title=task.title,
                source_label="A.R.C.H.I.E. synthetic task list",
                sequence=sequence,
                source_revision=task.revision,
                reason=_TASK_REASON,
            )
            for sequence, task in enumerate(active_tasks, start=1)
        ],
        completed_sample_count=sum(1 for task in tasks if task.status == "completed"),
        reminders=[
            DailyPlanReminderView(
                reminder_id=reminder.reminder_id,
                task_title=reminder.task_title,
                source_label="A.R.C.H.I.E. synthetic reminder list",
                schedule_label=reminder.schedule_label,
                delay_minutes=reminder.delay_minutes,
                source_revision=reminder.revision,
            )
            for reminder in reminders
        ],
        reminder_note=_REMINDER_NOTE,
    )
