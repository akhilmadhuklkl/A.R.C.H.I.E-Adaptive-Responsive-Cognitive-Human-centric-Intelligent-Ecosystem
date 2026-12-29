"""Synthetic-only reminder preview and confirmation route tests."""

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


def _prepare(client: TestClient, headers: dict[str, str]) -> dict[str, object]:
    response = client.post(
        "/api/v1/reminders/demo/drafts",
        headers=headers,
        json={
            "task_id": "sample-review-outline",
            "schedule_id": "in-15-minutes",
            "expected_revision": 1,
        },
    )
    assert response.status_code == 201
    return response.json()


def test_demo_reminders_require_a_valid_session() -> None:
    client = TestClient(create_app())  # pyright: ignore[reportUnknownMemberType]

    response = client.get("/api/v1/reminders/demo")

    assert response.status_code == 401


def test_reminder_preview_requires_explicit_confirmation_to_create_sample() -> None:
    client = TestClient(create_app())  # pyright: ignore[reportUnknownMemberType]
    headers = _session_headers(client)

    initial = client.get("/api/v1/reminders/demo", headers=headers)
    preview = _prepare(client, headers)
    before_confirmation = client.get("/api/v1/reminders/demo", headers=headers)
    confirmed = client.post(
        "/api/v1/reminders/demo/confirm",
        headers=headers,
        json={"draft_id": preview["draft_id"], "expected_revision": 1},
    )
    after_confirmation = client.get("/api/v1/reminders/demo", headers=headers)

    assert initial.status_code == 200
    assert initial.json()["mode"] == "synthetic_demo"
    assert len(initial.json()["tasks"]) == 3
    assert len(initial.json()["schedules"]) == 3
    assert initial.json()["reminders"] == []
    assert before_confirmation.json()["reminders"] == []
    assert preview["task_title"] == "Review the sample project outline"
    assert preview["schedule_label"] == "In about 15 minutes"
    assert confirmed.status_code == 201
    assert confirmed.json()["status"] == "confirmed"
    assert confirmed.json()["revision"] == 2
    assert len(after_confirmation.json()["reminders"]) == 1


def test_reminder_preview_rejects_unknown_options_and_free_text() -> None:
    client = TestClient(create_app())  # pyright: ignore[reportUnknownMemberType]
    headers = _session_headers(client)
    body = {
        "task_id": "sample-review-outline",
        "schedule_id": "in-15-minutes",
        "expected_revision": 1,
    }

    unknown_option = client.post(
        "/api/v1/reminders/demo/drafts",
        headers=headers,
        json={**body, "schedule_id": "at-a-private-time"},
    )
    free_text = client.post(
        "/api/v1/reminders/demo/drafts",
        headers=headers,
        json={**body, "label": "A private reminder must not be accepted"},
    )

    assert unknown_option.status_code == 400
    assert free_text.status_code == 400
    assert "A private reminder must not be accepted" not in free_text.text


def test_reminder_confirmation_rejects_stale_and_repeated_confirmation() -> None:
    client = TestClient(create_app())  # pyright: ignore[reportUnknownMemberType]
    headers = _session_headers(client)
    preview = _prepare(client, headers)
    draft_id = preview["draft_id"]

    stale = client.post(
        "/api/v1/reminders/demo/confirm",
        headers=headers,
        json={"draft_id": draft_id, "expected_revision": 2},
    )
    confirmed = client.post(
        "/api/v1/reminders/demo/confirm",
        headers=headers,
        json={"draft_id": draft_id, "expected_revision": 1},
    )
    repeated = client.post(
        "/api/v1/reminders/demo/confirm",
        headers=headers,
        json={"draft_id": draft_id, "expected_revision": 1},
    )
    listing = client.get("/api/v1/reminders/demo", headers=headers)

    assert stale.status_code == 409
    assert confirmed.status_code == 201
    assert repeated.status_code == 409
    assert len(listing.json()["reminders"]) == 1


def test_reminder_samples_are_session_isolated_and_cleared_on_revoke() -> None:
    client = TestClient(create_app())  # pyright: ignore[reportUnknownMemberType]
    first_session = _session_headers(client)
    second_session = _session_headers(client)
    preview = _prepare(client, first_session)
    created = client.post(
        "/api/v1/reminders/demo/confirm",
        headers=first_session,
        json={"draft_id": preview["draft_id"], "expected_revision": 1},
    )

    second_list = client.get("/api/v1/reminders/demo", headers=second_session)
    revoked = client.delete("/api/v1/sessions/current", headers=first_session)
    new_session = _session_headers(client)
    fresh_list = client.get("/api/v1/reminders/demo", headers=new_session)

    assert created.status_code == 201
    assert second_list.json()["reminders"] == []
    assert revoked.status_code == 204
    assert fresh_list.json()["reminders"] == []
