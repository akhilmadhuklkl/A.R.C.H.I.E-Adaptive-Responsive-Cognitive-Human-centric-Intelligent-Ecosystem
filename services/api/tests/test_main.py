"""Tests for the API application foundation."""

from archie_api.main import create_app
from fastapi.testclient import TestClient


def test_health_route_returns_ok() -> None:
    client = TestClient(create_app())  # pyright: ignore[reportUnknownMemberType]

    response = client.get("/health")  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]

    assert response.status_code == 200  # pyright: ignore[reportUnknownMemberType]
    assert response.json() == {"status": "ok"}  # pyright: ignore[reportUnknownMemberType]


def test_health_route_is_documented_in_openapi() -> None:
    client = TestClient(create_app())  # pyright: ignore[reportUnknownMemberType]

    response = client.get("/openapi.json")  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]

    assert response.status_code == 200  # pyright: ignore[reportUnknownMemberType]
    assert "/health" in response.json()["paths"]  # pyright: ignore[reportUnknownMemberType]
