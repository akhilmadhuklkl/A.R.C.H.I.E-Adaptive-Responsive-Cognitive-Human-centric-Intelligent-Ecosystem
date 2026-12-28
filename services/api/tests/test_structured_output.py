"""Tests for bounded validation of untrusted synthetic structured model output."""

import pytest
from archie_api.structured_output import (
    StructuredOutputValidationError,
    validate_structured_output,
)
from pydantic import BaseModel, ConfigDict


class SyntheticPlan(BaseModel):
    model_config = ConfigDict(extra="forbid")

    title: str
    steps: list[str]


def test_validate_structured_output_accepts_schema_valid_json() -> None:
    result = validate_structured_output(
        '{"title":"Synthetic plan","steps":["Review","Confirm"]}', SyntheticPlan
    )

    assert result == SyntheticPlan(title="Synthetic plan", steps=["Review", "Confirm"])


@pytest.mark.parametrize(
    "content",
    [
        "not json",
        '{"title":"Plan","title":"Override","steps":[]}',
        '{"title":"Plan","steps":[],"unexpected":"value"}',
        '{"title":"Plan","steps":"not a list"}',
        '{"title":"Plan","steps":[],"score":NaN}',
    ],
)
def test_validate_structured_output_rejects_malformed_duplicate_or_invalid_data(
    content: str,
) -> None:
    with pytest.raises(StructuredOutputValidationError) as raised:
        validate_structured_output(content, SyntheticPlan)

    assert content not in str(raised.value)


def test_validate_structured_output_rejects_data_over_limit() -> None:
    content = '{"title":"Plan","steps":[]}'

    with pytest.raises(StructuredOutputValidationError, match="size limit"):
        validate_structured_output(content, SyntheticPlan, max_bytes=8)


def test_validate_structured_output_rejects_zero_byte_limit() -> None:
    with pytest.raises(ValueError, match="max_bytes must be positive"):
        validate_structured_output("{}", SyntheticPlan, max_bytes=0)


def test_validate_structured_output_uses_strict_types() -> None:
    with pytest.raises(StructuredOutputValidationError, match="declared schema"):
        validate_structured_output('{"title":12,"steps":[]}', SyntheticPlan)
