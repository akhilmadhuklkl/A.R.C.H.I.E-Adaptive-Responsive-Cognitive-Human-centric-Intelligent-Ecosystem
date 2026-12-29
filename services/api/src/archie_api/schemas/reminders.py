"""Schemas for the synthetic-only reminder preview and confirmation routes."""

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

TaskOptionId = Literal[
    "sample-review-outline",
    "sample-organize-notes",
    "sample-check-calendar",
]
ScheduleOptionId = Literal["in-15-minutes", "in-1-hour", "in-1-day"]


class ReminderTaskOptionView(BaseModel):
    """One fixed sample task offered by the preview."""

    model_config = ConfigDict(from_attributes=True)

    task_id: TaskOptionId
    title: str


class ReminderScheduleOptionView(BaseModel):
    """One fixed relative delay offered by the preview."""

    model_config = ConfigDict(from_attributes=True)

    schedule_id: ScheduleOptionId
    label: str
    delay_minutes: int


class DemoReminderView(BaseModel):
    """A confirmed sample reminder stored temporarily for one session."""

    model_config = ConfigDict(from_attributes=True)

    reminder_id: str
    task_id: TaskOptionId
    task_title: str
    schedule_id: ScheduleOptionId
    schedule_label: str
    delay_minutes: int
    revision: int
    status: Literal["confirmed"] = "confirmed"


class DemoReminderListResponse(BaseModel):
    """Current fixed options and confirmed reminders for a demo session."""

    mode: Literal["synthetic_demo"] = "synthetic_demo"
    revision: int
    tasks: list[ReminderTaskOptionView]
    schedules: list[ReminderScheduleOptionView]
    reminders: list[DemoReminderView]


class ReminderDraftRequest(BaseModel):
    """Request a preview from fixed task and relative-time options."""

    model_config = ConfigDict(extra="forbid", hide_input_in_errors=True)

    task_id: TaskOptionId
    schedule_id: ScheduleOptionId
    expected_revision: int = Field(ge=1)


class ReminderDraftView(BaseModel):
    """Server-composed reminder details that require owner confirmation."""

    model_config = ConfigDict(from_attributes=True)

    draft_id: str
    task_id: TaskOptionId
    task_title: str
    schedule_id: ScheduleOptionId
    schedule_label: str
    delay_minutes: int
    expected_revision: int


class ReminderConfirmRequest(BaseModel):
    """Explicitly confirm one current preview at the revision it displayed."""

    model_config = ConfigDict(extra="forbid", hide_input_in_errors=True)

    draft_id: str = Field(min_length=1, max_length=64)
    expected_revision: int = Field(ge=1)
