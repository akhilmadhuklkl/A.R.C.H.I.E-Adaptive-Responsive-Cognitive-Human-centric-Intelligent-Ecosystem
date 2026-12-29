"""Tests for validated API settings."""

from pathlib import Path

import pytest
from archie_api.config import ApiSettings
from pydantic import ValidationError


def test_settings_load_development_defaults() -> None:
    settings = ApiSettings(_env_file=None)  # pyright: ignore[reportCallIssue]

    assert settings.environment == "development"
    assert settings.api_host == "127.0.0.1"
    assert settings.api_port == 8000
    assert settings.web_origins == [
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ]
    assert settings.log_level == "INFO"
    assert settings.inference_enabled is False
    assert settings.inference_provider == "ollama"
    assert settings.ollama_base_url == "http://127.0.0.1:11434"
    assert settings.ollama_model == "qwen3:0.6b"
    assert settings.inference_timeout_seconds == 60
    assert settings.inference_max_output_tokens == 512


@pytest.mark.parametrize("provider", ["openai", "anthropic", "gemini", "ollama-cloud", "hosted"])
def test_settings_reject_unconfigured_provider_names(
    monkeypatch: pytest.MonkeyPatch, provider: str
) -> None:
    monkeypatch.setenv("ARCHIE_INFERENCE_PROVIDER", provider)

    with pytest.raises(ValidationError):
        ApiSettings(_env_file=None)  # pyright: ignore[reportCallIssue]


def test_settings_validation_error_hides_synthetic_secret_like_input() -> None:
    secret_like_value = "synthetic-provider-key-DoNotLog-123"

    with pytest.raises(ValidationError) as raised:
        ApiSettings(
            _env_file=None,  # pyright: ignore[reportCallIssue]
            ollama_model=f"{secret_like_value} invalid model value",
        )  # pyright: ignore[reportCallIssue]

    assert secret_like_value not in str(raised.value)
    assert secret_like_value in str(raised.value.errors())
    assert secret_like_value not in str(raised.value.errors(include_input=False))


def test_settings_accept_only_the_configured_ollama_provider(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("ARCHIE_INFERENCE_PROVIDER", "ollama")

    settings = ApiSettings(_env_file=None)  # pyright: ignore[reportCallIssue]

    assert settings.inference_provider == "ollama"


def test_settings_enable_only_the_explicitly_configured_local_model(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("ARCHIE_INFERENCE_ENABLED", "true")

    settings = ApiSettings(_env_file=None)  # pyright: ignore[reportCallIssue]

    assert settings.inference_enabled is True
    assert settings.ollama_model == "qwen3:0.6b"


def test_settings_load_ignored_env_file() -> None:
    env_file = Path(__file__).with_name(".test-settings.env")
    env_file.write_text("ARCHIE_API_PORT=8124\n", encoding="utf-8")
    try:
        settings = ApiSettings(_env_file=env_file)  # pyright: ignore[reportCallIssue]
    finally:
        env_file.unlink(missing_ok=True)

    assert settings.api_port == 8124


def test_settings_load_environment_variables(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("ARCHIE_API_PORT", "8123")
    monkeypatch.setenv("ARCHIE_WEB_ORIGINS", "http://localhost:3001, http://127.0.0.1:3001")

    settings = ApiSettings(_env_file=None)  # pyright: ignore[reportCallIssue]

    assert settings.api_port == 8123
    assert settings.web_origins == [
        "http://localhost:3001",
        "http://127.0.0.1:3001",
    ]


@pytest.mark.parametrize("port", ["0", "1023", "65536", "not-a-port"])
def test_settings_reject_invalid_ports(monkeypatch: pytest.MonkeyPatch, port: str) -> None:
    monkeypatch.setenv("ARCHIE_API_PORT", port)

    with pytest.raises(ValidationError):
        ApiSettings(_env_file=None)  # pyright: ignore[reportCallIssue]


@pytest.mark.parametrize("host", ["0.0.0.0", "192.0.2.1", "api.example.com"])
def test_settings_reject_non_loopback_hosts(monkeypatch: pytest.MonkeyPatch, host: str) -> None:
    monkeypatch.setenv("ARCHIE_API_HOST", host)

    with pytest.raises(ValidationError):
        ApiSettings(_env_file=None)  # pyright: ignore[reportCallIssue]


@pytest.mark.parametrize(
    "url",
    [
        "https://127.0.0.1:11434",
        "http://0.0.0.0:11434",
        "http://192.0.2.10:11434",
        "http://user@localhost:11434",
        "http://localhost:11434/path",
        "http://localhost:11434?route=hosted",
        "http://localhost:not-a-port",
    ],
)
def test_settings_reject_unsafe_ollama_urls(monkeypatch: pytest.MonkeyPatch, url: str) -> None:
    monkeypatch.setenv("ARCHIE_OLLAMA_BASE_URL", url)

    with pytest.raises(ValidationError):
        ApiSettings(_env_file=None)  # pyright: ignore[reportCallIssue]


@pytest.mark.parametrize(
    ("name", "value"),
    [
        ("ARCHIE_INFERENCE_TIMEOUT_SECONDS", "0"),
        ("ARCHIE_INFERENCE_TIMEOUT_SECONDS", "301"),
        ("ARCHIE_INFERENCE_MAX_OUTPUT_TOKENS", "0"),
        ("ARCHIE_INFERENCE_MAX_OUTPUT_TOKENS", "513"),
        ("ARCHIE_INFERENCE_MAX_OUTPUT_TOKENS", "4097"),
        ("ARCHIE_OLLAMA_MODEL", "../hosted-model"),
        ("ARCHIE_OLLAMA_MODEL", "qwen3:0.6b-cloud"),
        ("ARCHIE_OLLAMA_MODEL", "qwen3:cloud"),
    ],
)
def test_settings_reject_unsafe_inference_values(
    monkeypatch: pytest.MonkeyPatch, name: str, value: str
) -> None:
    monkeypatch.setenv(name, value)

    with pytest.raises(ValidationError):
        ApiSettings(_env_file=None)  # pyright: ignore[reportCallIssue]


@pytest.mark.parametrize(
    "origin",
    [
        "https://example.com",
        "http://localhost:3000/path",
        "http://user@localhost:3000",
        "http://localhost:3000?debug=true",
        "http://localhost:not-a-port",
        "http://localhost:65536",
    ],
)
def test_settings_reject_unsafe_web_origins(monkeypatch: pytest.MonkeyPatch, origin: str) -> None:
    monkeypatch.setenv("ARCHIE_WEB_ORIGINS", origin)

    with pytest.raises(ValidationError):
        ApiSettings(_env_file=None)  # pyright: ignore[reportCallIssue]


@pytest.mark.parametrize(
    ("name", "value"),
    [("ARCHIE_ENV", "production"), ("ARCHIE_LOG_LEVEL", "TRACE")],
)
def test_settings_reject_unsupported_modes_and_log_levels(
    monkeypatch: pytest.MonkeyPatch, name: str, value: str
) -> None:
    monkeypatch.setenv(name, value)

    with pytest.raises(ValidationError):
        ApiSettings(_env_file=None)  # pyright: ignore[reportCallIssue]


def test_runner_uses_validated_server_settings(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    from archie_api import run

    captured: dict[str, object] = {}
    monkeypatch.setenv("ARCHIE_API_PORT", "8126")
    monkeypatch.setenv("ARCHIE_LOG_LEVEL", "DEBUG")
    run.get_settings.cache_clear()

    def capture_run(
        app: object,
        host: str,
        port: int,
        log_level: str,
        access_log: bool,
    ) -> None:
        captured.update(app=app, host=host, port=port, log_level=log_level, access_log=access_log)

    monkeypatch.setattr(run.uvicorn, "run", capture_run)

    run.main()
    run.get_settings.cache_clear()

    assert captured == {
        "app": "archie_api.main:app",
        "host": "127.0.0.1",
        "port": 8126,
        "log_level": "debug",
        "access_log": False,
    }
