"""Capability metadata for the current local Ollama adapter."""

from archie_api.config import ApiSettings
from archie_api.schemas.provider_capabilities import CapabilityClaim, ModelCapabilityMetadata

_CONFIGURED_CONTEXT_TOKENS = 4096


def describe_configured_model(settings: ApiSettings) -> ModelCapabilityMetadata:
    """Build non-secret metadata without contacting Ollama or loading a model."""
    return ModelCapabilityMetadata(
        provider_id="ollama",
        model_id=settings.ollama_model,
        processing_route="local",
        text_generation=CapabilityClaim(status="supported", evidence="adapter_tested"),
        model_context_limit_tokens=None,
        configured_context_tokens=_CONFIGURED_CONTEXT_TOKENS,
        model_max_output_tokens=None,
        configured_max_output_tokens=settings.inference_max_output_tokens,
        structured_output=CapabilityClaim(
            status="unsupported", evidence="adapter_configuration"
        ),
        streaming=CapabilityClaim(status="unsupported", evidence="adapter_configuration"),
        client_cancellation=CapabilityClaim(status="supported", evidence="adapter_tested"),
        provider_cancellation=CapabilityClaim(
            status="unknown", evidence="provider_limit_unverified"
        ),
        audio_input=CapabilityClaim(status="unsupported", evidence="adapter_configuration"),
        audio_output=CapabilityClaim(status="unsupported", evidence="adapter_configuration"),
    )
