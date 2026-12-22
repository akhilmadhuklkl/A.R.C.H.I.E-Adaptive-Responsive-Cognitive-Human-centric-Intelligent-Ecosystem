"""Tests for provider-neutral response request validation."""

import pytest
from archie_api.schemas.requests import ResponseRequest
from pydantic import ValidationError


@pytest.mark.parametrize(
    "route_mode",
    ["offline_local", "online_local_preferred", "online_hosted_selected"],
)
def test_response_request_accepts_documented_route_modes(route_mode: str) -> None:
    request = ResponseRequest(
        prompt="synthetic test prompt",
        route_mode=route_mode,  # pyright: ignore[reportArgumentType]
        stream=False,
        client_request_id="test-request-001",
    )

    assert request.prompt == "synthetic test prompt"
    assert request.route_mode == route_mode


def test_response_request_requires_explicit_route_mode() -> None:
    with pytest.raises(ValidationError):
        ResponseRequest(  # pyright: ignore[reportCallIssue]
            prompt="synthetic test prompt", stream=False
        )


@pytest.mark.parametrize("prompt", ["", "   ", "\t\n"])
def test_response_request_rejects_empty_or_blank_prompt(prompt: str) -> None:
    with pytest.raises(ValidationError):
        ResponseRequest(prompt=prompt, route_mode="offline_local", stream=False)


def test_response_request_rejects_prompt_over_provisional_limit() -> None:
    with pytest.raises(ValidationError):
        ResponseRequest(
            prompt="x" * 16_385,
            route_mode="offline_local",
            stream=False,
        )


def test_response_request_rejects_unknown_fields() -> None:
    with pytest.raises(ValidationError):
        ResponseRequest(
            prompt="synthetic test prompt",
            route_mode="offline_local",
            stream=False,
            unexpected="ignored fields are not allowed",  # pyright: ignore[reportCallIssue]
        )


@pytest.mark.parametrize("field", ["messages", "system", "system_prompt"])
def test_response_request_rejects_client_supplied_instruction_or_history_fields(
    field: str,
) -> None:
    with pytest.raises(ValidationError):
        ResponseRequest.model_validate(
            {
                "prompt": "synthetic test prompt",
                "route_mode": "offline_local",
                "stream": False,
                field: "client content cannot define trusted instructions",
            }
        )


def test_response_request_preserves_nonblank_prompt() -> None:
    request = ResponseRequest(
        prompt="  synthetic test prompt  ",
        route_mode="offline_local",
        stream=False,
    )

    assert request.prompt == "  synthetic test prompt  "


def test_response_request_rejects_invalid_client_request_id() -> None:
    with pytest.raises(ValidationError):
        ResponseRequest(
            prompt="synthetic test prompt",
            route_mode="offline_local",
            stream=False,
            client_request_id="invalid request id",
        )


def test_response_request_validation_error_hides_prompt_input() -> None:
    private_value = "synthetic-sensitive-input"
    with pytest.raises(ValidationError) as error:
        ResponseRequest(
            prompt=private_value,
            route_mode="unsupported_mode",  # type: ignore[arg-type]
            stream=False,
        )

    assert private_value not in str(error.value)
