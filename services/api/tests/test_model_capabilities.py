"""Tests for safe, evidence-qualified model capability metadata."""

import pytest
from archie_api.config import ApiSettings
from archie_api.model_capabilities import describe_configured_model
from pydantic import ValidationError


def test_current_model_metadata_marks_unknown_limits_as_unknown() -> None:
    settings = ApiSettings(_env_file=None)  # pyright: ignore[reportCallIssue]

    metadata = describe_configured_model(settings)

    assert metadata.provider_id == "ollama"
    assert metadata.model_id == "qwen3:0.6b"
    assert metadata.processing_route == "local"
    assert metadata.model_context_limit_tokens is None
    assert metadata.configured_context_tokens == 4096
    assert metadata.model_max_output_tokens is None
    assert metadata.configured_max_output_tokens == 512
    assert metadata.provider_cancellation.status == "unknown"
    assert metadata.text_generation.status == "supported"
    assert metadata.structured_output.status == "unsupported"
    assert metadata.streaming.status == "unsupported"
    assert metadata.audio_input.status == "unsupported"
    assert metadata.audio_output.status == "unsupported"


def test_metadata_tracks_configured_model_and_output_limit() -> None:
    settings = ApiSettings(
        ollama_model="qwen3:0.6b",
        inference_max_output_tokens=256,
        _env_file=None,  # pyright: ignore[reportCallIssue]
    )

    metadata = describe_configured_model(settings)

    assert metadata.model_id == "qwen3:0.6b"
    assert metadata.configured_max_output_tokens == 256


def test_metadata_rejects_invalid_claim_values() -> None:
    from archie_api.schemas.provider_capabilities import CapabilityClaim

    with pytest.raises(ValidationError):
        CapabilityClaim(status="supported", evidence="guessed")  # type: ignore[arg-type]
