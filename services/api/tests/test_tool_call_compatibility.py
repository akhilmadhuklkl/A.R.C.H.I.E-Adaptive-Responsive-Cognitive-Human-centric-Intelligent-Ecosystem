"""Synthetic contract tests for parsed tool-call proposals without execution."""

import pytest
from archie_api.schemas.tool_calls import ToolCallOutcome, ToolCallProposal
from archie_api.structured_output import validate_structured_output
from pydantic import ValidationError


def test_synthetic_tool_proposal_is_parseable_but_remains_only_a_proposal() -> None:
    result = validate_structured_output(
        '{"status":"proposed","proposal":{"tool_name":"calendar_search",'
        '"arguments":{"query":"synthetic meeting"}}}',
        ToolCallOutcome,
    )

    assert result.status == "proposed"
    assert result.proposal is not None
    assert result.proposal.tool_name == "calendar_search"
    assert result.proposal.arguments == {"query": "synthetic meeting"}


def test_synthetic_refusal_state_is_represented_without_a_proposal() -> None:
    result = validate_structured_output(
        '{"status":"refused","reason_code":"model_refusal"}', ToolCallOutcome
    )

    assert result.status == "refused"
    assert result.proposal is None
    assert result.reason_code == "model_refusal"


@pytest.mark.parametrize(
    "payload",
    [
        '{"status":"proposed"}',
        '{"status":"proposed","reason_code":"unknown_tool",'
        '"proposal":{"tool_name":"calendar_search","arguments":{}}}',
        '{"status":"refused","reason_code":"unknown_tool"}',
        '{"status":"invalid"}',
        '{"status":"invalid","reason_code":"invalid_arguments",'
        '"proposal":{"tool_name":"calendar_search","arguments":{}}}',
        '{"status":"proposed","proposal":{"tool_name":"CalendarSearch",'
        '"arguments":{}}}',
        '{"status":"proposed","proposal":{"tool_name":"calendar_search",'
        '"arguments":{},"approved":true}}',
    ],
)
def test_malformed_or_ambiguous_tool_outcomes_fail_schema_validation(payload: str) -> None:
    with pytest.raises(ValueError):
        validate_structured_output(payload, ToolCallOutcome)


def test_proposal_schema_rejects_unknown_fields() -> None:
    with pytest.raises(ValidationError):
        ToolCallProposal.model_validate(
            {"tool_name": "calendar_search", "arguments": {}, "approved": True}
        )
