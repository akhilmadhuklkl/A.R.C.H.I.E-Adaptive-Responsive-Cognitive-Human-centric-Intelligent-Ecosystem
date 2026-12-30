"""Schemas for the read-only synthetic calendar demo."""

from typing import Literal

from pydantic import BaseModel


class CalendarDemoEvent(BaseModel):
    """One fixed sample event with explicit UTC instants and source details."""

    event_id: str
    title: str
    starts_at: str
    ends_at: str
    time_zone_id: Literal["Etc/UTC"]
    source_revision: int


class CalendarDemoResponse(BaseModel):
    """Read-only response containing fixed, non-personal calendar samples."""

    mode: Literal["synthetic_demo"] = "synthetic_demo"
    calendar_label: Literal["A.R.C.H.I.E. sample calendar"] = "A.R.C.H.I.E. sample calendar"
    source_label: Literal["A.R.C.H.I.E. synthetic calendar fixture"] = (
        "A.R.C.H.I.E. synthetic calendar fixture"
    )
    time_zone_id: Literal["Etc/UTC"] = "Etc/UTC"
    events: list[CalendarDemoEvent]
    changes_applied: Literal[False] = False
