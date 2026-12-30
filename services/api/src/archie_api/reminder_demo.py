"""Synthetic-only reminder preview and confirmation workflow."""

from dataclasses import dataclass, field
from secrets import token_urlsafe
from threading import RLock


@dataclass(frozen=True, slots=True)
class ReminderTaskOption:
    """One fixed synthetic task that can be used by the reminder preview."""

    task_id: str
    title: str


@dataclass(frozen=True, slots=True)
class ReminderScheduleOption:
    """One fixed relative schedule used by the synthetic reminder preview."""

    schedule_id: str
    label: str
    delay_minutes: int


@dataclass(frozen=True, slots=True)
class DemoReminderPreview:
    """A temporary server-composed preview waiting for an explicit confirmation."""

    draft_id: str
    task_id: str
    task_title: str
    schedule_id: str
    schedule_label: str
    delay_minutes: int
    expected_revision: int


@dataclass(frozen=True, slots=True)
class DemoReminder:
    """One confirmed synthetic reminder held only in process memory."""

    reminder_id: str
    task_id: str
    task_title: str
    schedule_id: str
    schedule_label: str
    delay_minutes: int
    revision: int


@dataclass(slots=True)
class _SessionReminderState:
    revision: int = 1
    draft: DemoReminderPreview | None = None
    reminders: list[DemoReminder] = field(default_factory=lambda: list[DemoReminder]())
    confirmed_drafts: dict[str, DemoReminder] = field(
        default_factory=lambda: dict[str, DemoReminder]()
    )


_TASK_OPTIONS = (
    ReminderTaskOption("sample-review-outline", "Review the sample project outline"),
    ReminderTaskOption("sample-organize-notes", "Organize the sample notes"),
    ReminderTaskOption("sample-check-calendar", "Check the sample calendar draft"),
)
_SCHEDULE_OPTIONS = (
    ReminderScheduleOption("in-15-minutes", "In about 15 minutes", 15),
    ReminderScheduleOption("in-1-hour", "In about 1 hour", 60),
    ReminderScheduleOption("in-1-day", "In about 1 day", 1440),
)
_TASKS_BY_ID = {task.task_id: task for task in _TASK_OPTIONS}
_SCHEDULES_BY_ID = {schedule.schedule_id: schedule for schedule in _SCHEDULE_OPTIONS}


class InMemoryReminderDemoStore:
    """Hold fixed reminder options, drafts, and confirmed samples per session."""

    def __init__(self) -> None:
        self._states: dict[str, _SessionReminderState] = {}
        self._lock = RLock()

    def list_for_session(
        self, session_id: str
    ) -> tuple[
        int,
        tuple[ReminderTaskOption, ...],
        tuple[ReminderScheduleOption, ...],
        tuple[DemoReminder, ...],
    ]:
        """Return fixed choices and the session's temporary confirmed samples."""
        with self._lock:
            state = self._states.setdefault(session_id, _SessionReminderState())
            return (
                state.revision,
                _TASK_OPTIONS,
                _SCHEDULE_OPTIONS,
                tuple(state.reminders),
            )

    def prepare(
        self,
        session_id: str,
        task_id: str,
        schedule_id: str,
        expected_revision: int,
    ) -> tuple[str, DemoReminderPreview | None]:
        """Compose a preview from fixed options without creating a reminder."""
        task = _TASKS_BY_ID.get(task_id)
        schedule = _SCHEDULES_BY_ID.get(schedule_id)
        if task is None or schedule is None:
            return "not_found", None
        with self._lock:
            state = self._states.setdefault(session_id, _SessionReminderState())
            if state.revision != expected_revision:
                return "stale", None
            preview = DemoReminderPreview(
                draft_id=token_urlsafe(18),
                task_id=task.task_id,
                task_title=task.title,
                schedule_id=schedule.schedule_id,
                schedule_label=schedule.label,
                delay_minutes=schedule.delay_minutes,
                expected_revision=state.revision,
            )
            state.draft = preview
            return "prepared", preview

    def confirm(
        self, session_id: str, draft_id: str, expected_revision: int
    ) -> tuple[str, DemoReminder | None]:
        """Create one temporary reminder only after confirming its current preview."""
        with self._lock:
            state = self._states.get(session_id)
            if state is None:
                return "not_found", None
            confirmed = state.confirmed_drafts.get(draft_id)
            if confirmed is not None:
                return "already_confirmed", confirmed
            preview = state.draft
            if preview is None or preview.draft_id != draft_id:
                return "not_found", None
            if (
                state.revision != expected_revision
                or preview.expected_revision != expected_revision
            ):
                return "stale", None
            reminder = DemoReminder(
                reminder_id=f"sample-reminder-{len(state.reminders) + 1}",
                task_id=preview.task_id,
                task_title=preview.task_title,
                schedule_id=preview.schedule_id,
                schedule_label=preview.schedule_label,
                delay_minutes=preview.delay_minutes,
                revision=state.revision + 1,
            )
            state.reminders.append(reminder)
            state.revision = reminder.revision
            state.confirmed_drafts[draft_id] = reminder
            state.draft = None
            return "created", reminder

    def clear_session(self, session_id: str) -> None:
        """Discard drafts and confirmed sample reminders when the session ends."""
        with self._lock:
            self._states.pop(session_id, None)
