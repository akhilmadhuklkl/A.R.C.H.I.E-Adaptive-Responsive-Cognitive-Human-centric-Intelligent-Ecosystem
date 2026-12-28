"""Explicit provider selection for the currently supported inference routes."""

from dataclasses import dataclass
from typing import Literal

from archie_api.config import ApiSettings
from archie_api.schemas.requests import RouteMode

ProviderId = Literal["ollama"]
ProviderRoute = Literal["local"]


@dataclass(frozen=True)
class ProviderSelection:
    """A selected configured provider and its processing location."""

    provider_id: ProviderId
    route: ProviderRoute


def select_provider(
    settings: ApiSettings, route_mode: RouteMode
) -> ProviderSelection | None:
    """Select only enabled local Ollama for explicitly local route modes.

    A missing selection means the caller must return its normal unavailable result.
    This function does not inspect network state, contact a provider, or fall back.
    """
    if not settings.inference_enabled or settings.inference_provider != "ollama":
        return None
    if route_mode not in {"offline_local", "online_local_preferred"}:
        return None
    return ProviderSelection(provider_id="ollama", route="local")
