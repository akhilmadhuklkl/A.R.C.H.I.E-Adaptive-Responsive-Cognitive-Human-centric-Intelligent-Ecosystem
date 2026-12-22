"""Application boundary and local Ollama response service."""

import json
from collections.abc import Sequence
from typing import NoReturn, Protocol, cast
from urllib.error import HTTPError, URLError
from urllib.request import HTTPRedirectHandler, Request, build_opener

from archie_api.config import ApiSettings
from archie_api.schemas.conversations import ConversationContextMessage
from archie_api.schemas.requests import ResponseRequest
from archie_api.schemas.responses import AssistantResponse


class ResponseService(Protocol):
    """Own response execution without exposing runtime details to routes."""

    def create_response(
        self,
        request: ResponseRequest,
        context: Sequence[ConversationContextMessage] = (),
    ) -> AssistantResponse:
        """Execute a validated request or report a safe service failure."""
        ...


class InferenceUnavailableError(Exception):
    """Raised when the configured inference service cannot currently be reached."""


class InferenceNotSupportedError(InferenceUnavailableError):
    """Raised when a service interface does not implement response execution."""


class InferenceTimeoutError(Exception):
    """Raised when local inference exceeds the configured time limit."""


class InferenceExecutionError(Exception):
    """Raised when the selected inference service returns an unusable result."""


def _unavailable() -> NoReturn:
    raise InferenceUnavailableError


class _NoRedirectHandler(HTTPRedirectHandler):
    """Prevent local inference from forwarding prompt content through redirects."""

    def redirect_request(self, *args: object, **kwargs: object) -> None:
        del args, kwargs
        return None


class UnconfiguredResponseService:
    """Explicit placeholder until local inference is enabled in settings."""

    def create_response(
        self,
        request: ResponseRequest,
        context: Sequence[ConversationContextMessage] = (),
    ) -> AssistantResponse:
        """Decline execution without storing or forwarding the request content."""
        del request
        del context
        _unavailable()


class OllamaResponseService:
    """Call one explicitly selected local model with bounded, non-streaming output."""

    def __init__(self, settings: ApiSettings) -> None:
        self._settings = settings

    def create_response(
        self,
        request: ResponseRequest,
        context: Sequence[ConversationContextMessage] = (),
    ) -> AssistantResponse:
        """Generate a local response without hosted fallback or automatic retry."""
        if not self._settings.inference_enabled:
            _unavailable()
        if request.route_mode == "online_hosted_selected":
            return _unavailable()
        payload = {
            "model": self._settings.ollama_model,
            "messages": [
                *({"role": message.role, "content": message.content} for message in context),
                {"role": "user", "content": request.prompt},
            ],
            "stream": False,
            "think": False,
            "options": {"num_predict": self._settings.inference_max_output_tokens},
        }
        outgoing = Request(
            f"{self._settings.ollama_base_url}/api/chat",
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json", "Accept": "application/json"},
            method="POST",
        )

        try:
            with build_opener(_NoRedirectHandler).open(
                outgoing,
                timeout=self._settings.inference_timeout_seconds,
            ) as response:
                result = cast(object, json.loads(response.read()))
        except TimeoutError as error:
            raise InferenceTimeoutError from error
        except HTTPError as error:
            if error.code in {429, 503}:
                raise InferenceUnavailableError from error
            raise InferenceExecutionError from error
        except URLError as error:
            if isinstance(error.reason, TimeoutError):
                raise InferenceTimeoutError from error
            raise InferenceUnavailableError from error
        except (OSError, json.JSONDecodeError) as error:
            raise InferenceExecutionError from error

        if not isinstance(result, dict):
            raise InferenceExecutionError
        parsed_result = cast(dict[str, object], result)
        message = parsed_result.get("message")
        if not isinstance(message, dict):
            raise InferenceExecutionError
        parsed_message = cast(dict[str, object], message)
        content = parsed_message.get("content")
        if not isinstance(content, str) or not content.strip():
            raise InferenceExecutionError

        return AssistantResponse(content=content, model=self._settings.ollama_model)
