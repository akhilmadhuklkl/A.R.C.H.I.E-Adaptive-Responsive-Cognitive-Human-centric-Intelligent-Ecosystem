"""Synthetic validation tests for content-minimizing action outcome records."""

from datetime import UTC, datetime

import pytest
from archie_api.schemas.external_action_outcomes import ExternalActionOutcome
from pydantic import ValidationError

_BASE = {
    "operation_id": "op_0123456789ab",
    "action_kind": "calendar_event_create",
    "recorded_at": datetime(2030, 4, 8, 9, 30, tzinfo=UTC),
    "result_reference": None,
}


@pytest.mark.parametrize(
    ("status", "failure_code"),
    [
        ("succeeded", "none"),
        ("failed", "provider_rejected"),
        ("cancelled", "user_cancelled"),
        ("unknown", "timeout"),
        ("unknown", "provider_unavailable"),
    ],
)
def test_synthetic_outcome_accepts_matching_status_and_failure_code(
    status: str, failure_code: str
) -> None:
    record = ExternalActionOutcome.model_validate(
        {**_BASE, "status": status, "failure_code": failure_code}
    )

    assert record.status == status
    assert record.failure_code == failure_code


@pytest.mark.parametrize(
    ("status", "failure_code"),
    [
        ("succeeded", "timeout"),
        ("failed", "none"),
        ("failed", "provider_unavailable"),
        ("cancelled", "provider_rejected"),
        ("unknown", "permission_denied"),
    ],
)
def test_outcome_rejects_ambiguous_status_and_failure_combinations(
    status: str, failure_code: str
) -> None:
    with pytest.raises(ValidationError):
        ExternalActionOutcome.model_validate(
            {**_BASE, "status": status, "failure_code": failure_code}
        )


def test_outcome_requires_a_timezone_aware_timestamp() -> None:
    with pytest.raises(ValidationError):
        ExternalActionOutcome.model_validate(
            {
                **_BASE,
                "status": "succeeded",
                "failure_code": "none",
                "recorded_at": datetime(2030, 4, 8, 9, 30),
            }
        )


def test_outcome_rejects_free_text_or_action_payload_fields() -> None:
    with pytest.raises(ValidationError):
        ExternalActionOutcome.model_validate(
            {
                **_BASE,
                "status": "failed",
                "failure_code": "provider_rejected",
                "provider_response_body": "private event details",
            }
        )


def test_outcome_rejects_content_in_opaque_identifiers() -> None:
    with pytest.raises(ValidationError):
        ExternalActionOutcome.model_validate(
            {
                **_BASE,
                "operation_id": "op_private-event-title",
                "status": "failed",
                "failure_code": "provider_rejected",
            }
        )
