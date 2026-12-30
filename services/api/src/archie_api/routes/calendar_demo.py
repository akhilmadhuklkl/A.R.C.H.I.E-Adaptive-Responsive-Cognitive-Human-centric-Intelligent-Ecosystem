"""Authenticated read-only synthetic calendar workflow."""

from fastapi import APIRouter, Depends

from archie_api.authorization import AuthorizedSession, require_local_session
from archie_api.schemas.calendar_demo import CalendarDemoEvent, CalendarDemoResponse

router = APIRouter(prefix="/calendar/demo", tags=["synthetic calendar demo"])
_session_dependency = Depends(require_local_session)
_SAMPLE_EVENTS = (
    CalendarDemoEvent(
        event_id="sample-calendar-event-1",
        title="Sample project check-in",
        starts_at="2030-04-08T09:00:00Z",
        ends_at="2030-04-08T09:30:00Z",
        time_zone_id="Etc/UTC",
        source_revision=1,
    ),
    CalendarDemoEvent(
        event_id="sample-calendar-event-2",
        title="Sample weekly review",
        starts_at="2030-04-08T13:30:00Z",
        ends_at="2030-04-08T14:00:00Z",
        time_zone_id="Etc/UTC",
        source_revision=1,
    ),
)


@router.get("/events", response_model=CalendarDemoResponse)
def list_sample_calendar_events(
    session: AuthorizedSession = _session_dependency,
) -> CalendarDemoResponse:
    """Return fixed sample events without connecting to a calendar provider."""
    _ = session
    return CalendarDemoResponse(events=list(_SAMPLE_EVENTS))
