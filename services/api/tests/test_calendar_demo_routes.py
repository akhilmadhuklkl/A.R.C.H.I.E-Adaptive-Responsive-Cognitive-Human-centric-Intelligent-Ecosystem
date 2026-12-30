"""Read-only synthetic calendar route tests."""

from archie_api.main import create_app
from fastapi.testclient import TestClient

_ALLOWED_ORIGIN = "http://127.0.0.1:3000"


def _session_headers(client: TestClient) -> dict[str, str]:
    response = client.post("/api/v1/sessions", headers={"Origin": _ALLOWED_ORIGIN})
    assert response.status_code == 201
    return {
        "Authorization": f"Bearer {response.json()['bearer_token']}",
        "Origin": _ALLOWED_ORIGIN,
    }


def test_calendar_demo_requires_a_valid_session() -> None:
    client = TestClient(create_app())  # pyright: ignore[reportUnknownMemberType]

    response = client.get("/api/v1/calendar/demo/events")

    assert response.status_code == 401


def test_calendar_demo_returns_only_fixed_read_only_utc_samples() -> None:
    client = TestClient(create_app())  # pyright: ignore[reportUnknownMemberType]
    headers = _session_headers(client)

    response = client.get("/api/v1/calendar/demo/events", headers=headers)

    assert response.status_code == 200
    body = response.json()
    assert body["mode"] == "synthetic_demo"
    assert body["calendar_label"] == "A.R.C.H.I.E. sample calendar"
    assert body["source_label"] == "A.R.C.H.I.E. synthetic calendar fixture"
    assert body["time_zone_id"] == "Etc/UTC"
    assert body["changes_applied"] is False
    assert [event["event_id"] for event in body["events"]] == [
        "sample-calendar-event-1",
        "sample-calendar-event-2",
    ]
    assert body["events"][0]["starts_at"] == "2030-04-08T09:00:00Z"
    assert body["events"][0]["ends_at"] == "2030-04-08T09:30:00Z"
    assert all(event["time_zone_id"] == "Etc/UTC" for event in body["events"])
