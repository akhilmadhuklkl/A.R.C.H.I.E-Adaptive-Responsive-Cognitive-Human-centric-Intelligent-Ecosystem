"""Tests for session-bound ephemeral conversation orchestration."""

from collections.abc import Sequence
from datetime import UTC, datetime, timedelta
from typing import cast

import pytest
from archie_api.conversations import ConversationBusyError, InMemoryConversationStore
from archie_api.main import create_app
from archie_api.schemas.conversations import ConversationContextMessage
from archie_api.schemas.requests import ResponseRequest
from archie_api.schemas.responses import AssistantResponse, ResponseMetrics
from archie_api.services.responses import InferenceRateLimitError, InferenceUnavailableError
from fastapi import FastAPI
from fastapi.testclient import TestClient

_ORIGIN = "http://127.0.0.1:3000"
_HEADERS = {"Origin": _ORIGIN}
_PAYLOAD = {"prompt": "A first detail.", "route_mode": "offline_local", "stream": False}


def _session(client: TestClient) -> dict[str, str]:
    created = client.post("/api/v1/sessions", headers=_HEADERS)  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]
    token = cast(dict[str, str], created.json())["bearer_token"]  # pyright: ignore[reportUnknownArgumentType, reportUnknownMemberType]
    return {**_HEADERS, "Authorization": f"Bearer {token}"}


def _conversation(client: TestClient, headers: dict[str, str]) -> str:
    created = client.post("/api/v1/conversations", headers=headers)  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]
    assert created.status_code == 201
    body = cast(dict[str, str], created.json())  # pyright: ignore[reportUnknownArgumentType, reportUnknownMemberType]
    return body["conversation_id"]


class RecordingService:
    """Capture API-owned history while returning safe synthetic answers."""

    def __init__(self) -> None:
        self.calls: list[tuple[str, tuple[ConversationContextMessage, ...]]] = []

    def create_response(
        self,
        request: ResponseRequest,
        context: Sequence[ConversationContextMessage] = (),
    ) -> AssistantResponse:
        self.calls.append((request.prompt, tuple(context)))
        return AssistantResponse(
            content=f"Answer {len(self.calls)}.",
            model="test-model",
            metrics=ResponseMetrics(
                provider_id="test_provider",
                usage_status="complete",
                input_tokens=9,
                output_tokens=3,
                total_tokens=12,
                total_tokens_basis="derived",
                model_duration_ms=80,
                cost_status="unavailable",
            ),
        )


def test_conversation_lifecycle_uses_ephemeral_context_and_reset() -> None:
    client = TestClient(create_app())  # pyright: ignore[reportUnknownMemberType]
    headers = _session(client)
    conversation_id = _conversation(client, headers)
    app = cast(FastAPI, client.app)
    service = RecordingService()
    app.state.response_service = service

    first = client.post(
        f"/api/v1/conversations/{conversation_id}/responses",
        headers=headers,
        json=_PAYLOAD,
    )  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]
    follow_up = client.post(
        f"/api/v1/conversations/{conversation_id}/responses",
        headers=headers,
        json={**_PAYLOAD, "prompt": "What was the first detail?"},
    )  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]

    assert first.status_code == 200
    assert first.json()["conversation_id"] == conversation_id
    assert first.json()["request_id"] == first.headers["x-request-id"]
    assert first.json()["context_truncated"] is False
    assert first.json()["metrics"]["total_tokens"] == 12
    assert first.json()["metrics"]["model_duration_ms"] == 80
    assert follow_up.status_code == 200
    assert [message.role for message in service.calls[1][1]] == ["user", "assistant"]
    assert [message.content for message in service.calls[1][1]] == [
        "A first detail.",
        "Answer 1.",
    ]

    reset = client.delete(
        f"/api/v1/conversations/{conversation_id}",
        headers=headers,
    )  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]
    after_reset = client.post(
        f"/api/v1/conversations/{conversation_id}/responses",
        headers=headers,
        json=_PAYLOAD,
    )  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]

    assert reset.status_code == 200
    assert reset.json() == {"conversation_id": conversation_id, "status": "reset"}
    assert after_reset.status_code == 404
    assert len(service.calls) == 2


def test_conversation_is_bound_to_the_creating_authenticated_session() -> None:
    client = TestClient(create_app())  # pyright: ignore[reportUnknownMemberType]
    owner_headers = _session(client)
    other_headers = _session(client)
    conversation_id = _conversation(client, owner_headers)

    response = client.post(
        f"/api/v1/conversations/{conversation_id}/responses",
        headers=other_headers,
        json=_PAYLOAD,
    )  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]

    assert response.status_code == 404
    assert response.json()["error"]["code"] == "not_found"


def test_revoking_application_session_clears_its_conversations() -> None:
    client = TestClient(create_app())  # pyright: ignore[reportUnknownMemberType]
    headers = _session(client)
    conversation_id = _conversation(client, headers)

    revoked = client.delete("/api/v1/sessions/current", headers=headers)  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]
    app = cast(FastAPI, client.app)
    after_logout = app.state.conversation_store.active_count()

    assert revoked.status_code == 204
    assert after_logout == 0
    assert conversation_id


def test_failed_inference_does_not_append_an_incomplete_turn() -> None:
    client = TestClient(create_app())  # pyright: ignore[reportUnknownMemberType]
    headers = _session(client)
    conversation_id = _conversation(client, headers)
    app = cast(FastAPI, client.app)

    class FailingService:
        def create_response(
            self,
            _request: ResponseRequest,
            context: Sequence[ConversationContextMessage] = (),
        ) -> AssistantResponse:
            del context
            raise InferenceUnavailableError

    app.state.response_service = FailingService()
    failed = client.post(
        f"/api/v1/conversations/{conversation_id}/responses",
        headers=headers,
        json=_PAYLOAD,
    )  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]
    service = RecordingService()
    app.state.response_service = service
    retried = client.post(
        f"/api/v1/conversations/{conversation_id}/responses",
        headers=headers,
        json=_PAYLOAD,
    )  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]

    assert failed.status_code == 503
    assert retried.status_code == 200
    assert service.calls[0][1] == ()


def test_provider_rate_limit_does_not_commit_conversation_turn() -> None:
    client = TestClient(create_app())  # pyright: ignore[reportUnknownMemberType]
    headers = _session(client)
    conversation_id = _conversation(client, headers)
    app = cast(FastAPI, client.app)

    class RateLimitedService:
        def create_response(
            self,
            _request: ResponseRequest,
            context: Sequence[ConversationContextMessage] = (),
        ) -> AssistantResponse:
            del context
            raise InferenceRateLimitError(8)

    app.state.response_service = RateLimitedService()
    limited = client.post(
        f"/api/v1/conversations/{conversation_id}/responses",
        headers=headers,
        json=_PAYLOAD,
    )  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]
    service = RecordingService()
    app.state.response_service = service
    retry = client.post(
        f"/api/v1/conversations/{conversation_id}/responses",
        headers=headers,
        json={**_PAYLOAD, "prompt": "A second attempt."},
    )  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]

    assert limited.status_code == 429
    assert limited.headers["retry-after"] == "8"
    assert retry.status_code == 200
    assert service.calls[0][1] == ()


def test_response_marks_when_old_complete_turns_are_trimmed() -> None:
    client = TestClient(create_app())  # pyright: ignore[reportUnknownMemberType]
    headers = _session(client)
    conversation_id = _conversation(client, headers)
    app = cast(FastAPI, client.app)
    service = RecordingService()
    app.state.response_service = service

    first = client.post(
        f"/api/v1/conversations/{conversation_id}/responses",
        headers=headers,
        json={**_PAYLOAD, "prompt": "A" * 1_800},
    )  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]
    second = client.post(
        f"/api/v1/conversations/{conversation_id}/responses",
        headers=headers,
        json={**_PAYLOAD, "prompt": "B" * 1_800},
    )  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]

    assert first.status_code == 200
    assert second.status_code == 200
    assert second.json()["context_truncated"] is True
    assert service.calls[1][1] == ()


def test_conversation_store_rejects_concurrent_turns_and_reset() -> None:
    store = InMemoryConversationStore()
    info = store.create("owner-session", datetime.now(UTC) + timedelta(hours=1))
    first = store.begin_turn(
        "owner-session",
        info.conversation_id,
        "First prompt",
        datetime.now(UTC) + timedelta(hours=1),
    )
    assert first is not None

    with pytest.raises(ConversationBusyError):
        store.begin_turn(
            "owner-session",
            info.conversation_id,
            "Concurrent prompt",
            datetime.now(UTC) + timedelta(hours=1),
        )
    with pytest.raises(ConversationBusyError):
        store.reset("owner-session", info.conversation_id)

    store.abandon_turn(first)
    assert store.reset("owner-session", info.conversation_id)
    assert store.active_count() == 0


def test_context_budget_drops_only_whole_old_turns_and_marks_truncation() -> None:
    store = InMemoryConversationStore()
    info = store.create("owner-session", datetime.now(UTC) + timedelta(hours=1))
    first = store.begin_turn(
        "owner-session",
        info.conversation_id,
        "A" * 1_800,
        datetime.now(UTC) + timedelta(hours=1),
    )
    assert first is not None
    store.complete_turn(first, "A" * 1_800, "First answer.")

    second = store.begin_turn(
        "owner-session",
        info.conversation_id,
        "B" * 1_800,
        datetime.now(UTC) + timedelta(hours=1),
    )

    assert second is not None
    assert second.context == ()
    assert second.context_truncated is True
    store.abandon_turn(second)


def test_conversation_rejects_prompt_over_conservative_utf8_budget() -> None:
    client = TestClient(create_app())  # pyright: ignore[reportUnknownMemberType]
    headers = _session(client)
    conversation_id = _conversation(client, headers)

    response = client.post(
        f"/api/v1/conversations/{conversation_id}/responses",
        headers=headers,
        json={**_PAYLOAD, "prompt": "🙂" * 1_000},
    )  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]

    assert response.status_code == 413
    assert response.json()["error"]["code"] == "request_too_large"


def test_fresh_conversation_store_does_not_restore_old_context() -> None:
    store = InMemoryConversationStore()
    info = store.create("owner-session", datetime.now(UTC) + timedelta(hours=1))
    snapshot = store.begin_turn(
        "owner-session",
        info.conversation_id,
        "A synthetic exchange.",
        datetime.now(UTC) + timedelta(hours=1),
    )
    assert snapshot is not None
    assert store.complete_turn(snapshot, "A synthetic exchange.", "A synthetic answer.")

    restarted_store = InMemoryConversationStore()

    assert restarted_store.active_count() == 0
