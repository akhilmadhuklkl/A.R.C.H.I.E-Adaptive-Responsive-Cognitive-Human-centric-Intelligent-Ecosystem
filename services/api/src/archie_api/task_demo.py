"""Synthetic-only task workflow used to exercise the local task API boundary."""

from dataclasses import dataclass, replace
from threading import RLock


@dataclass(frozen=True, slots=True)
class DemoTask:
    """A fixed synthetic task record with a monotonically increasing revision."""

    task_id: str
    title: str
    status: str
    revision: int


_FIXTURES = (
    DemoTask("sample-review-outline", "Review the sample project outline", "active", 1),
    DemoTask("sample-organize-notes", "Organize the sample notes", "completed", 2),
    DemoTask("sample-check-calendar", "Check the sample calendar draft", "active", 1),
)


class InMemoryTaskDemoStore:
    """Keep fixed sample tasks separate for each temporary application session."""

    def __init__(self) -> None:
        self._tasks_by_session: dict[str, dict[str, DemoTask]] = {}
        self._lock = RLock()

    def list_for_session(self, session_id: str) -> tuple[DemoTask, ...]:
        """Return the session's synthetic records, initializing the sample set lazily."""
        with self._lock:
            tasks = self._tasks_by_session.setdefault(
                session_id, {task.task_id: task for task in _FIXTURES}
            )
            return tuple(sorted(tasks.values(), key=lambda task: task.task_id))

    def set_status(
        self,
        session_id: str,
        task_id: str,
        status: str,
        expected_revision: int,
    ) -> DemoTask | None:
        """Update a fixed sample task only when the client's revision is current."""
        with self._lock:
            tasks = self._tasks_by_session.setdefault(
                session_id, {task.task_id: task for task in _FIXTURES}
            )
            task = tasks.get(task_id)
            if task is None or task.revision != expected_revision:
                return None
            updated = replace(task, status=status, revision=task.revision + 1)
            tasks[task_id] = updated
            return updated

    def clear_session(self, session_id: str) -> None:
        """Discard all synthetic task state when its temporary session ends."""
        with self._lock:
            self._tasks_by_session.pop(session_id, None)
