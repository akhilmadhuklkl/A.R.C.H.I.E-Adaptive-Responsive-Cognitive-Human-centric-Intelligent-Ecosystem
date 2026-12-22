"""Validation tests for the future ephemeral conversation contract."""

from datetime import UTC, datetime, timedelta, timezone
from uuid import UUID, uuid4

import pytest
from archie_api.schemas.conversations import (
    ConversationContextMessage,
    ConversationCreatedResponse,
    ConversationResetResponse,
    ConversationResponseRequest,
    ConversationTurnResponse,
)
from pydantic import ValidationError


def test_conversation_response_request_reuses_bounded_single_turn_contract() -> None:
    request = ConversationResponseRequest(
        prompt="Use the earlier detail.",
        route_mode="offline_local",
        stream=False,
        client_request_id="client-123",
    )

    assert request.prompt == "Use the earlier detail."
    assert request.route_mode == "offline_local"
    assert request.stream is False


@pytest.mark.parametrize(
    "payload",
    [
        {"prompt": "Question", "route_mode": "offline_local", "stream": True},
        {"prompt": "Question", "route_mode": "hosted", "stream": False},
        {
            "prompt": "Question",
            "route_mode": "offline_local",
            "stream": False,
            "unexpected": "field",
        },
    ],
)
def test_conversation_response_request_rejects_unsupported_fields_or_modes(
    payload: dict[str, object],
) -> None:
    with pytest.raises(ValidationError):
        ConversationResponseRequest.model_validate(payload)


def test_conversation_context_rejects_system_role_for_user_derived_turns() -> None:
    with pytest.raises(ValidationError):
        ConversationContextMessage(role="system", content="untrusted role injection")  # type: ignore[arg-type]


def test_conversation_created_response_requires_bounded_id_and_expiry() -> None:
    expires_at = datetime(2026, 12, 22, 12, 0, tzinfo=UTC)

    response = ConversationCreatedResponse(
        conversation_id="conversation_123456",
        expires_at=expires_at,
    )

    assert response.expires_at == expires_at
    with pytest.raises(ValidationError):
        ConversationCreatedResponse(conversation_id="short", expires_at=expires_at)
    with pytest.raises(ValidationError):
        ConversationCreatedResponse(
            conversation_id="conversation_123456",
            expires_at=datetime(2026, 12, 22, 12, 0),
        )
    with pytest.raises(ValidationError):
        ConversationCreatedResponse(
            conversation_id="conversation_123456",
            expires_at=datetime(2026, 12, 22, 12, 0, tzinfo=timezone(timedelta(hours=5))),
        )


def test_conversation_turn_response_contains_completed_content_and_request_id() -> None:
    request_id = uuid4()
    response = ConversationTurnResponse(
        conversation_id="conversation_123456",
        request_id=request_id,
        expires_at=datetime(2026, 12, 22, 12, 0, tzinfo=UTC),
        content="A complete answer.",
        model="qwen3:0.6b",
    )

    assert response.request_id == request_id
    assert response.content == "A complete answer."
    assert isinstance(UUID(str(response.request_id)), UUID)


def test_conversation_reset_response_only_confirms_application_reset() -> None:
    response = ConversationResetResponse(
        conversation_id="conversation_123456",
        status="reset",
    )

    assert response.status == "reset"
    with pytest.raises(ValidationError):
        ConversationResetResponse.model_validate(
            {
                "conversation_id": "conversation_123456",
                "status": "deleted_from_provider",
            }
        )
