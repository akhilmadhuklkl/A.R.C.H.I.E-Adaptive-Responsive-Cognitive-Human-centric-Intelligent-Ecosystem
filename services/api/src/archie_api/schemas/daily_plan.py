"""Schemas for the read-only synthetic daily planning preview."""

from typing import Literal

from pydantic import BaseModel, ConfigDict


class DailyPlanTaskView(BaseModel):
    """An active sample task placed in the fixed planning sequence."""

    task_id: str
    title: str
    source_label: Literal["A.R.C.H.I.E. synthetic task list"]
    sequence: int
    source_revision: int
    reason: str


class DailyPlanReminderView(BaseModel):
    """A confirmed reminder sample shown as a reference only."""

    model_config = ConfigDict(from_attributes=True)

    reminder_id: str
    task_title: str
    source_label: Literal["A.R.C.H.I.E. synthetic reminder list"]
    schedule_label: str
    delay_minutes: int
    source_revision: int


class DailyPlanResponse(BaseModel):
    """A read-only plan assembled from fixed session-scoped demo records."""

    mode: Literal["synthetic_demo"] = "synthetic_demo"
    planning_method: Literal["fixed_sample_order"] = "fixed_sample_order"
    tasks: list[DailyPlanTaskView]
    completed_sample_count: int
    reminders: list[DailyPlanReminderView]
    reminder_note: str
    changes_applied: Literal[False] = False
