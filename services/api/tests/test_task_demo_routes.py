"""Synthetic-only task workflow route tests."""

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


def test_demo_task_list_requires_a_valid_session() -> None:
    client = TestClient(create_app())  # pyright: ignore[reportUnknownMemberType]

    response = client.get("/api/v1/tasks/demo")

    assert response.status_code == 401


def test_demo_task_read_and_status_write_are_scoped_to_a_session() -> None:
    client = TestClient(create_app())  # pyright: ignore[reportUnknownMemberType]
    first_session = _session_headers(client)
    second_session = _session_headers(client)

    initial = client.get("/api/v1/tasks/demo", headers=first_session)
    sample = next(
        task for task in initial.json()["tasks"] if task["task_id"] == "sample-review-outline"
    )
    updated = client.patch(
        f"/api/v1/tasks/demo/{sample['task_id']}/status",
        headers=first_session,
        json={"status": "completed", "expected_revision": sample["revision"]},
    )

    assert initial.status_code == 200
    assert initial.json()["mode"] == "synthetic_demo"
    assert updated.status_code == 200
    assert updated.json()["status"] == "completed"
    assert updated.json()["revision"] == sample["revision"] + 1
    other_session = client.get("/api/v1/tasks/demo", headers=second_session)
    other_sample = next(
        task for task in other_session.json()["tasks"] if task["task_id"] == "sample-review-outline"
    )
    assert other_sample["status"] == "active"
    assert other_sample["revision"] == sample["revision"]


def test_demo_task_write_rejects_stale_revision_unknown_id_and_extra_content() -> None:
    client = TestClient(create_app())  # pyright: ignore[reportUnknownMemberType]
    headers = _session_headers(client)

    stale = client.patch(
        "/api/v1/tasks/demo/sample-review-outline/status",
        headers=headers,
        json={"status": "completed", "expected_revision": 99},
    )
    unknown = client.patch(
        "/api/v1/tasks/demo/not-a-sample-task/status",
        headers=headers,
        json={"status": "completed", "expected_revision": 1},
    )
    free_text = client.patch(
        "/api/v1/tasks/demo/sample-review-outline/status",
        headers=headers,
        json={
            "status": "completed",
            "expected_revision": 1,
            "title": "A personal task must not be accepted here",
        },
    )

    assert stale.status_code == 409
    assert unknown.status_code == 404
    assert free_text.status_code == 400


def test_revoking_session_discards_its_demo_task_changes() -> None:
    client = TestClient(create_app())  # pyright: ignore[reportUnknownMemberType]
    headers = _session_headers(client)
    client.get("/api/v1/tasks/demo", headers=headers)
    changed = client.patch(
        "/api/v1/tasks/demo/sample-review-outline/status",
        headers=headers,
        json={"status": "completed", "expected_revision": 1},
    )
    assert changed.status_code == 200

    revoked = client.delete("/api/v1/sessions/current", headers=headers)

    assert revoked.status_code == 204
    assert client.get("/api/v1/tasks/demo", headers=headers).status_code == 401
