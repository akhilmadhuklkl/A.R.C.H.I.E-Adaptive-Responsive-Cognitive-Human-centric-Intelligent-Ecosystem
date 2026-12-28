"""Tests for the API application foundation."""

import pytest
from archie_api import main as api_main
from archie_api.config import ApiSettings
from archie_api.main import create_app
from fastapi.testclient import TestClient


def test_health_route_returns_ok() -> None:
    client = TestClient(create_app())  # pyright: ignore[reportUnknownMemberType]

    response = client.get("/health")  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]

    assert response.status_code == 200  # pyright: ignore[reportUnknownMemberType]
    assert response.json() == {"status": "ok"}  # pyright: ignore[reportUnknownMemberType]


def test_readiness_route_reports_api_process_only() -> None:
    client = TestClient(create_app())  # pyright: ignore[reportUnknownMemberType]

    response = client.get("/ready")  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]

    assert response.status_code == 200  # pyright: ignore[reportUnknownMemberType]
    expected = {
        "status": "ready",
        "scope": "api_process",
        "checks": {
            "configuration": "valid",
            "inference": "not_configured",
            "database": "available",
        },
    }
    assert response.json() == expected  # pyright: ignore[reportUnknownMemberType]


def test_health_route_is_documented_in_openapi() -> None:
    client = TestClient(create_app())  # pyright: ignore[reportUnknownMemberType]

    response = client.get("/openapi.json")  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]

    assert response.status_code == 200  # pyright: ignore[reportUnknownMemberType]
    assert "/health" in response.json()["paths"]  # pyright: ignore[reportUnknownMemberType]
    assert "/ready" in response.json()["paths"]  # pyright: ignore[reportUnknownMemberType]
    assert "/api/v1/status" in response.json()["paths"]  # pyright: ignore[reportUnknownMemberType]


def test_versioned_status_reports_api_process_readiness() -> None:
    client = TestClient(create_app())  # pyright: ignore[reportUnknownMemberType]

    response = client.get("/api/v1/status")  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]

    assert response.status_code == 200  # pyright: ignore[reportUnknownMemberType]
    expected = {
        "api_version": "v1",
        "readiness": {
            "status": "ready",
            "scope": "api_process",
            "checks": {
                "configuration": "valid",
                "inference": "not_configured",
                "database": "available",
            },
        },
    }
    assert response.json() == expected  # pyright: ignore[reportUnknownMemberType]


def test_app_uses_injected_settings() -> None:
    settings = ApiSettings(_env_file=None)  # pyright: ignore[reportCallIssue]

    app = create_app(settings)

    assert app.state.settings is settings


def test_enabling_inference_reports_local_provider_health(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    settings = ApiSettings(inference_enabled=True, _env_file=None)  # pyright: ignore[reportCallIssue]

    async def healthy(_settings: ApiSettings) -> str:
        return "available"

    monkeypatch.setattr(api_main, "check_ollama_health", healthy)
    client = TestClient(create_app(settings))  # pyright: ignore[reportUnknownMemberType]

    response = client.get("/ready")  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]

    assert response.json()["checks"]["inference"] == "available"


def test_versioned_api_rate_limit_returns_normalized_429() -> None:
    settings = ApiSettings(
        rate_limit_requests=1,
        rate_limit_window_seconds=60,
        _env_file=None,  # pyright: ignore[reportCallIssue]
    )
    client = TestClient(create_app(settings))  # pyright: ignore[reportUnknownMemberType]

    first = client.get("/api/v1/status")  # pyright: ignore[reportUnknownMemberType]
    second = client.get("/api/v1/status")  # pyright: ignore[reportUnknownMemberType]

    assert first.status_code == 200
    assert second.status_code == 429
    assert 1 <= int(second.headers["retry-after"]) <= 60
    assert second.json()["error"]["code"] == "rate_limited"
    assert second.json()["error"]["retryable"] is True
