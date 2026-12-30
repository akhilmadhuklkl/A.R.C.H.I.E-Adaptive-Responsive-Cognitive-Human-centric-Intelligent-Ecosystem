"""Content-free, bounded health check for the configured local Ollama service."""

import json
from typing import Literal, cast

from httpx2 import AsyncClient, RequestError, TimeoutException

from archie_api.config import ApiSettings

InferenceHealth = Literal["not_configured", "available", "model_unavailable", "unavailable"]
_HEALTH_TIMEOUT_SECONDS = 2.0
_MAX_HEALTH_RESPONSE_BYTES = 262_144


async def check_ollama_health(settings: ApiSettings) -> InferenceHealth:
    """Check loopback service and configured model without sending user content."""
    if not settings.inference_enabled:
        return "not_configured"

    body = bytearray()
    try:
        async with AsyncClient(
            timeout=_HEALTH_TIMEOUT_SECONDS,
            follow_redirects=False,
            trust_env=False,
        ) as client:
            async with client.stream(
                "GET",
                f"{settings.ollama_base_url}/api/tags",
                headers={"Accept": "application/json"},
            ) as response:
                if response.status_code != 200:
                    return "unavailable"
                async for chunk in response.aiter_bytes():
                    if len(body) + len(chunk) > _MAX_HEALTH_RESPONSE_BYTES:
                        return "unavailable"
                    body.extend(chunk)
    except RequestError, TimeoutException, TimeoutError:
        return "unavailable"

    try:
        payload = json.loads(body)
    except ValueError, json.JSONDecodeError:
        return "unavailable"
    if not isinstance(payload, dict):
        return "unavailable"
    models = cast(dict[str, object], payload).get("models")
    if not isinstance(models, list):
        return "unavailable"

    configured_model = settings.ollama_model
    for item in cast(list[object], models):
        if not isinstance(item, dict):
            continue
        model = cast(dict[str, object], item)
        if model.get("name") == configured_model or model.get("model") == configured_model:
            return "available"
    return "model_unavailable"
