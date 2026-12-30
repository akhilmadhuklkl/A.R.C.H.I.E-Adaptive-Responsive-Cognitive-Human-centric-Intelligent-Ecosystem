"""Read-only synthetic daily planning route tests."""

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


def _confirm_sample_reminder(client: TestClient, headers: dict[str, str]) -> None:
    preview = client.post(
        "/api/v1/reminders/demo/drafts",
        headers=headers,
        json={
            "task_id": "sample-review-outline",
            "schedule_id": "in-1-hour",
            "expected_revision": 1,
        },
    )
    assert preview.status_code == 201
    confirmed = client.post(
        "/api/v1/reminders/demo/confirm",
        headers=headers,
        json={"draft_id": preview.json()["draft_id"], "expected_revision": 1},
    )
    assert confirmed.status_code == 201


def test_daily_plan_requires_a_valid_session() -> None:
    client = TestClient(create_app())  # pyright: ignore[reportUnknownMemberType]

    response = client.get("/api/v1/planning/demo/daily")

    assert response.status_code == 401


def test_daily_plan_is_a_read_only_proposal_from_session_samples() -> None:
    client = TestClient(create_app())  # pyright: ignore[reportUnknownMemberType]
    headers = _session_headers(client)
    _confirm_sample_reminder(client, headers)
    tasks_before = client.get("/api/v1/tasks/demo", headers=headers).json()["tasks"]
    reminders_before = client.get("/api/v1/reminders/demo", headers=headers).json()["reminders"]

    response = client.get("/api/v1/planning/demo/daily", headers=headers)

    tasks_after = client.get("/api/v1/tasks/demo", headers=headers).json()["tasks"]
    reminders_after = client.get("/api/v1/reminders/demo", headers=headers).json()["reminders"]
    assert response.status_code == 200
    assert response.json()["mode"] == "synthetic_demo"
    assert response.json()["planning_method"] == "fixed_sample_order"
    assert response.json()["changes_applied"] is False
    assert [task["task_id"] for task in response.json()["tasks"]] == [
        "sample-review-outline",
        "sample-check-calendar",
    ]
    assert response.json()["tasks"][0]["source_label"] == "A.R.C.H.I.E. synthetic task list"
    assert response.json()["tasks"][0]["source_revision"] == 1
    assert response.json()["completed_sample_count"] == 1
    assert response.json()["reminders"][0]["source_label"] == (
        "A.R.C.H.I.E. synthetic reminder list"
    )
    assert response.json()["reminders"][0]["reminder_id"] == "sample-reminder-1"
    assert response.json()["reminders"][0]["schedule_label"] == "In about 1 hour"
    assert "No clock time, timer, or delivery is calculated" in response.json()["reminder_note"]
    assert tasks_after == tasks_before
    assert reminders_after == reminders_before


def test_daily_plan_excludes_completed_samples_and_is_session_isolated() -> None:
    client = TestClient(create_app())  # pyright: ignore[reportUnknownMemberType]
    first_session = _session_headers(client)
    second_session = _session_headers(client)
    client.patch(
        "/api/v1/tasks/demo/sample-review-outline/status",
        headers=first_session,
        json={"status": "completed", "expected_revision": 1},
    )
    client.patch(
        "/api/v1/tasks/demo/sample-check-calendar/status",
        headers=first_session,
        json={"status": "completed", "expected_revision": 1},
    )

    empty_proposal = client.get("/api/v1/planning/demo/daily", headers=first_session)
    isolated_proposal = client.get("/api/v1/planning/demo/daily", headers=second_session)

    assert empty_proposal.status_code == 200
    assert empty_proposal.json()["tasks"] == []
    assert empty_proposal.json()["completed_sample_count"] == 3
    assert isolated_proposal.status_code == 200
    assert [task["task_id"] for task in isolated_proposal.json()["tasks"]] == [
        "sample-review-outline",
        "sample-check-calendar",
    ]
