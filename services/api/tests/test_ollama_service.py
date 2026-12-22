"""Tests for the explicitly configured loopback Ollama response service."""

import json
from typing import cast
from urllib.error import URLError
from urllib.request import Request

import pytest
from archie_api.config import ApiSettings
from archie_api.schemas.requests import ResponseRequest
from archie_api.services import responses as response_service
from archie_api.services.responses import (
    InferenceTimeoutError,
    InferenceUnavailableError,
    OllamaResponseService,
    UnconfiguredResponseService,
)


def _request(route_mode: str = "offline_local") -> ResponseRequest:
    return ResponseRequest(
        prompt="synthetic prompt only",
        route_mode=route_mode,  # type: ignore[arg-type]
        stream=False,
    )


class _FakeHttpResponse:
    def __init__(self, payload: bytes) -> None:
        self._payload = payload

    def __enter__(self) -> _FakeHttpResponse:
        return self

    def __exit__(self, *_args: object) -> None:
        return None

    def read(self) -> bytes:
        return self._payload


class _FakeOpener:
    def __init__(self, payload: bytes | Exception) -> None:
        self.payload = payload
        self.request: Request | None = None
        self.timeout: float | None = None
        self.calls = 0

    def open(self, request: Request, timeout: float) -> _FakeHttpResponse:
        self.request = request
        self.timeout = timeout
        self.calls += 1
        if isinstance(self.payload, Exception):
            raise self.payload
        return _FakeHttpResponse(self.payload)


def _install_opener(monkeypatch: pytest.MonkeyPatch, opener: _FakeOpener) -> None:
    def build_opener(*_handlers: object) -> _FakeOpener:
        return opener

    monkeypatch.setattr(response_service, "build_opener", build_opener)


def test_ollama_service_sends_one_bounded_local_non_streaming_request(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    opener = _FakeOpener(b'{"message":{"content":"Synthetic answer."}}')
    _install_opener(monkeypatch, opener)
    settings = ApiSettings(inference_enabled=True, _env_file=None)  # pyright: ignore[reportCallIssue]

    result = OllamaResponseService(settings).create_response(_request())

    assert result.content == "Synthetic answer."
    assert result.model == "qwen3:0.6b"
    assert opener.calls == 1
    assert opener.timeout == 60
    outgoing = opener.request
    assert outgoing is not None
    assert outgoing.get_full_url() == "http://127.0.0.1:11434/api/chat"
    payload = json.loads(cast(bytes, outgoing.data))
    assert payload == {
        "model": "qwen3:0.6b",
        "messages": [{"role": "user", "content": "synthetic prompt only"}],
        "stream": False,
        "think": False,
        "options": {"num_predict": 512},
    }


def test_ollama_service_never_falls_back_for_hosted_route(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    opener = _FakeOpener(b'{"message":{"content":"unexpected"}}')
    _install_opener(monkeypatch, opener)
    settings = ApiSettings(inference_enabled=True, _env_file=None)  # pyright: ignore[reportCallIssue]

    with pytest.raises(InferenceUnavailableError):
        OllamaResponseService(settings).create_response(_request("online_hosted_selected"))

    assert opener.calls == 0


def test_disabled_local_inference_fails_closed_without_http_call(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    opener = _FakeOpener(b'{"message":{"content":"unexpected"}}')
    _install_opener(monkeypatch, opener)
    settings = ApiSettings(inference_enabled=False, _env_file=None)  # pyright: ignore[reportCallIssue]

    with pytest.raises(InferenceUnavailableError):
        OllamaResponseService(settings).create_response(_request())

    assert opener.calls == 0


@pytest.mark.parametrize("error", [TimeoutError(), URLError(TimeoutError())])
def test_ollama_service_maps_timeout_without_retry(
    monkeypatch: pytest.MonkeyPatch, error: Exception
) -> None:
    opener = _FakeOpener(error)
    _install_opener(monkeypatch, opener)
    settings = ApiSettings(inference_enabled=True, _env_file=None)  # pyright: ignore[reportCallIssue]

    with pytest.raises(InferenceTimeoutError):
        OllamaResponseService(settings).create_response(_request())

    assert opener.calls == 1


def test_ollama_service_maps_connection_failure_to_unavailable(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    opener = _FakeOpener(URLError("local service unavailable"))
    _install_opener(monkeypatch, opener)
    settings = ApiSettings(inference_enabled=True, _env_file=None)  # pyright: ignore[reportCallIssue]

    with pytest.raises(InferenceUnavailableError):
        OllamaResponseService(settings).create_response(_request())


@pytest.mark.parametrize("payload", [b"not-json", b"{}", b'{"message":{"content":"  "}}'])
def test_ollama_service_rejects_unusable_responses(
    monkeypatch: pytest.MonkeyPatch, payload: bytes
) -> None:
    opener = _FakeOpener(payload)
    _install_opener(monkeypatch, opener)
    settings = ApiSettings(inference_enabled=True, _env_file=None)  # pyright: ignore[reportCallIssue]

    with pytest.raises(response_service.InferenceExecutionError):
        OllamaResponseService(settings).create_response(_request())


def test_unconfigured_service_still_fails_closed() -> None:
    with pytest.raises(InferenceUnavailableError):
        UnconfiguredResponseService().create_response(_request())
