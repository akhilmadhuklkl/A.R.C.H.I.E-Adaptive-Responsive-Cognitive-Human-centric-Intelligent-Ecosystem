"""Schemas for the synthetic-only task workflow."""

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class DemoTaskView(BaseModel):
    """Fixed sample task returned by the demo workflow."""

    model_config = ConfigDict(from_attributes=True)

    task_id: str
    title: str
    status: Literal["active", "completed"]
    revision: int


class DemoTaskListResponse(BaseModel):
    """Synthetic task list with an explicit demo boundary."""

    mode: Literal["synthetic_demo"] = "synthetic_demo"
    tasks: list[DemoTaskView]


class DemoTaskStatusUpdate(BaseModel):
    """Allow only a status transition on a known sample task."""

    model_config = ConfigDict(extra="forbid")

    status: Literal["active", "completed"]
    expected_revision: int = Field(ge=1)
