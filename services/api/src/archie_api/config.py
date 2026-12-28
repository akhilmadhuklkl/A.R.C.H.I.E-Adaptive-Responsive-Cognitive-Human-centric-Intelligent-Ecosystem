"""Validated, non-secret runtime settings for the local API."""

from functools import lru_cache
from ipaddress import ip_address
from pathlib import Path
from typing import Any, Literal, cast
from urllib.parse import urlsplit

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

_REPOSITORY_ROOT = Path(__file__).resolve().parents[4]
_LOCAL_ENV_FILE = _REPOSITORY_ROOT / "services" / "api" / ".env"
_LOCAL_HOSTS = {"localhost", "127.0.0.1", "::1"}


class ApiSettings(BaseSettings):
    """Settings loaded from process environment and the ignored API .env file."""

    model_config = SettingsConfigDict(
        env_prefix="ARCHIE_",
        env_file=_LOCAL_ENV_FILE,
        env_file_encoding="utf-8",
        env_ignore_empty=True,
        enable_decoding=False,
        hide_input_in_errors=True,
    )

    environment: Literal["development", "test"] = Field(
        default="development", validation_alias="ARCHIE_ENV"
    )
    api_host: str = "127.0.0.1"
    api_port: int = Field(default=8000, ge=1024, le=65535)
    web_origins: list[str] = Field(
        default_factory=lambda: [
            "http://localhost:3000",
            "http://127.0.0.1:3000",
        ]
    )
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"] = "INFO"
    inference_enabled: bool = False
    inference_provider: Literal["ollama"] = "ollama"
    ollama_base_url: str = "http://127.0.0.1:11434"
    ollama_model: str = "qwen3:0.6b"
    inference_timeout_seconds: float = Field(default=60, ge=1, le=300)
    inference_max_output_tokens: int = Field(default=512, ge=1, le=512)
    database_url: str = "sqlite+aiosqlite:///./data/local/archie.db"
    rate_limit_requests: int = Field(default=120, ge=1, le=10000)
    rate_limit_window_seconds: int = Field(default=60, ge=1, le=3600)

    @field_validator("api_host")
    @classmethod
    def validate_local_host(cls, value: str) -> str:
        """Restrict this development configuration to loopback addresses."""
        host = value.strip().lower()
        if host == "localhost":
            return host
        try:
            address = ip_address(host)
        except ValueError as error:
            raise ValueError("API host must be localhost or a loopback IP address") from error
        if not address.is_loopback:
            raise ValueError("API host must be localhost or a loopback IP address")
        return host

    @field_validator("web_origins", mode="before")
    @classmethod
    def split_web_origins(cls, value: Any) -> list[str]:
        """Read the documented comma-separated list from environment settings."""
        if isinstance(value, str):
            return [origin.strip() for origin in value.split(",") if origin.strip()]
        if isinstance(value, list):
            origins = cast(list[object], value)
            if all(isinstance(origin, str) for origin in origins):
                return cast(list[str], origins)
            raise ValueError("web origins must contain only strings")
        raise ValueError("web origins must be a comma-separated string or a list")

    @field_validator("web_origins")
    @classmethod
    def validate_web_origins(cls, values: list[str]) -> list[str]:
        """Allow only unique, local HTTP(S) origins without paths or credentials."""
        if not values:
            raise ValueError("at least one local web origin is required")

        normalized: list[str] = []
        for value in values:
            origin = value.strip()
            try:
                parsed = urlsplit(origin)
                port = parsed.port
            except ValueError as error:
                raise ValueError("web origins must use a valid local URL") from error
            if (
                parsed.scheme not in {"http", "https"}
                or parsed.hostname not in _LOCAL_HOSTS
                or (port is not None and not 1 <= port <= 65535)
                or parsed.username is not None
                or parsed.password is not None
                or parsed.path not in {"", "/"}
                or parsed.query
                or parsed.fragment
            ):
                raise ValueError("web origins must be local HTTP(S) origins without paths")
            normalized.append(f"{parsed.scheme}://{parsed.netloc.lower()}")

        if len(set(normalized)) != len(normalized):
            raise ValueError("web origins must not contain duplicates")
        return normalized

    @field_validator("ollama_base_url")
    @classmethod
    def validate_ollama_base_url(cls, value: str) -> str:
        """Restrict local inference to a plain HTTP loopback endpoint."""
        try:
            parsed = urlsplit(value.strip())
            port = parsed.port
        except ValueError as error:
            raise ValueError("Ollama URL must be a valid loopback URL") from error
        if (
            parsed.scheme != "http"
            or parsed.hostname not in _LOCAL_HOSTS
            or (port is not None and not 1 <= port <= 65535)
            or parsed.username is not None
            or parsed.password is not None
            or parsed.path not in {"", "/"}
            or parsed.query
            or parsed.fragment
        ):
            raise ValueError("Ollama URL must be a plain HTTP loopback origin")
        return f"http://{parsed.netloc.lower()}"

    @field_validator("ollama_model")
    @classmethod
    def validate_ollama_model(cls, value: str) -> str:
        """Accept a simple local Ollama model tag without URL/path syntax."""
        model = value.strip()
        if (
            not model
            or len(model) > 128
            or ":cloud" in model.casefold()
            or model.casefold().endswith("-cloud")
            or any(
                char not in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789._:-"
                for char in model
            )
        ):
            raise ValueError("Ollama model must be a local model tag, not a cloud model")
        return model

    @field_validator("database_url")
    @classmethod
    def validate_database_url(cls, value: str) -> str:
        """Keep the current database local and SQLite-backed."""
        url = value.strip()
        if not url.startswith("sqlite+aiosqlite:///"):
            raise ValueError("database URL must use local SQLite with aiosqlite")
        if url in {"sqlite+aiosqlite:///:memory:", "sqlite+aiosqlite://"}:
            return url
        path = url.removeprefix("sqlite+aiosqlite:///")
        if not path or path.startswith(("/", "\\")) or ":" in path:
            raise ValueError("database path must be relative to the application directory")
        return url


@lru_cache(maxsize=1)
def get_settings() -> ApiSettings:
    """Load and cache validated runtime settings."""
    return ApiSettings()
