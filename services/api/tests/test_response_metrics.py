"""Validation tests for provider usage and cost provenance."""

from decimal import Decimal

import pytest
from archie_api.schemas.responses import ProviderCostRecord, ResponseMetrics
from pydantic import ValidationError


def test_provider_reported_cost_is_explicitly_labeled() -> None:
    record = ProviderCostRecord(amount=Decimal("0.0125"), currency="USD", basis="provider_reported")
    metrics = ResponseMetrics(
        provider_id="sample_provider",
        usage_status="complete",
        input_tokens=12,
        output_tokens=4,
        total_tokens=16,
        total_tokens_basis="derived",
        cost_status="provider_reported",
        cost=record,
    )

    assert metrics.cost is not None
    assert metrics.cost.amount == Decimal("0.0125")
    assert metrics.cost.currency == "USD"
    assert metrics.cost_status == "provider_reported"


def test_estimated_cost_must_be_labeled_as_estimate() -> None:
    metrics = ResponseMetrics(
        provider_id="sample_provider",
        usage_status="unavailable",
        total_tokens_basis="unavailable",
        cost_status="estimated",
        cost=ProviderCostRecord(amount=Decimal("0.01"), currency="USD", basis="estimate"),
    )

    assert metrics.cost_status == "estimated"
    assert metrics.cost is not None and metrics.cost.basis == "estimate"


@pytest.mark.parametrize(
    "record_values",
    [
        {"amount": Decimal("-0.01"), "currency": "USD", "basis": "estimate"},
        {"amount": Decimal("0.01"), "currency": "usd", "basis": "estimate"},
        {"amount": Decimal("0.01"), "currency": "US", "basis": "estimate"},
    ],
)
def test_cost_record_rejects_invalid_amount_or_currency(record_values: dict[str, object]) -> None:
    with pytest.raises(ValidationError):
        ProviderCostRecord.model_validate(record_values)


def test_unavailable_cost_cannot_carry_a_zero_amount() -> None:
    with pytest.raises(ValidationError, match="unavailable cost"):
        ResponseMetrics(
            provider_id="ollama",
            usage_status="unavailable",
            total_tokens_basis="unavailable",
            cost_status="unavailable",
            cost=ProviderCostRecord(amount=Decimal("0"), currency="USD", basis="estimate"),
        )


def test_derived_total_must_match_both_provider_counts() -> None:
    with pytest.raises(ValidationError, match="derived total_tokens"):
        ResponseMetrics(
            provider_id="ollama",
            usage_status="complete",
            input_tokens=12,
            output_tokens=4,
            total_tokens=15,
            total_tokens_basis="derived",
            cost_status="unavailable",
        )
