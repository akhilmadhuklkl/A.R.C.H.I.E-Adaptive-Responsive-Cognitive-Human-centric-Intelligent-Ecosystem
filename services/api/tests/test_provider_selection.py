"""Tests for explicit local-only provider selection."""

import pytest
from archie_api.config import ApiSettings
from archie_api.provider_selection import select_provider
from archie_api.schemas.requests import RouteMode


@pytest.mark.parametrize("route_mode", ["offline_local", "online_local_preferred"])
def test_explicit_local_modes_select_ollama(route_mode: RouteMode) -> None:
    settings = ApiSettings(inference_enabled=True, _env_file=None)  # pyright: ignore[reportCallIssue]

    selection = select_provider(settings, route_mode)

    assert selection is not None
    assert selection.provider_id == "ollama"
    assert selection.route == "local"


def test_hosted_selected_mode_has_no_provider_selection() -> None:
    settings = ApiSettings(inference_enabled=True, _env_file=None)  # pyright: ignore[reportCallIssue]

    assert select_provider(settings, "online_hosted_selected") is None


def test_disabled_inference_has_no_provider_selection() -> None:
    settings = ApiSettings(inference_enabled=False, _env_file=None)  # pyright: ignore[reportCallIssue]

    assert select_provider(settings, "offline_local") is None
