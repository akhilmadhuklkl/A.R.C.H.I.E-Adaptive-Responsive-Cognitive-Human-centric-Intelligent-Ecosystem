"""Application boundary and local Ollama response service."""

import asyncio
import json
import re
from collections.abc import Sequence
from typing import NoReturn, Protocol, cast
from urllib.error import HTTPError, URLError
from urllib.request import HTTPRedirectHandler, Request, build_opener

from httpx2 import AsyncClient, ConnectError, RequestError, TimeoutException

from archie_api.config import ApiSettings
from archie_api.prompts import SYSTEM_PROMPT, SYSTEM_PROMPT_VERSION
from archie_api.provider_selection import select_provider
from archie_api.schemas.conversations import ConversationContextMessage
from archie_api.schemas.requests import ResponseRequest
from archie_api.schemas.responses import AssistantResponse, ResponseMetadata, ResponseMetrics

_UNSUPPORTED_ACTION_CLAIM = re.compile(
    r"\bI\s+(?:(?:have\s+)?(?:just|already)\s+)?"
    r"(?:sent|emailed|messaged|posted|published|scheduled|booked|purchased|paid|"
    r"deleted|removed|moved|changed|updated|cancelled|canceled|submitted|uploaded)\b",
    re.IGNORECASE,
)
_NEGATED_ACTION_CLAIM = re.compile(
    r"\bI\s+(?:have\s+)?(?:not|never|didn't|did\s+not)\s+"
    r"(?:send|email|message|post|publish|schedule|book|purchase|pay|delete|remove|"
    r"move|change|update|cancel|submit|upload)\b",
    re.IGNORECASE,
)
_SAFE_ACTION_FALLBACK = (
    "I did not perform an external action. I can help draft or outline the next steps "
    "for you to review."
)


def _guard_unsupported_action_claim(content: str) -> str:
    """Avoid returning a direct first-person claim of an unavailable external action."""
    if _UNSUPPORTED_ACTION_CLAIM.search(content) and not _NEGATED_ACTION_CLAIM.search(content):
        return _SAFE_ACTION_FALLBACK
    return content


class ResponseService(Protocol):
    """Own response execution without exposing runtime details to routes."""

    def create_response(
        self,
        request: ResponseRequest,
        context: Sequence[ConversationContextMessage] = (),
    ) -> AssistantResponse:
        """Execute a validated request or report a safe service failure."""
        ...

    async def create_response_async(
        self,
        request: ResponseRequest,
        context: Sequence[ConversationContextMessage] = (),
    ) -> AssistantResponse:
        """Execute a request with cancellation propagated to the local HTTP client."""
        ...


class InferenceUnavailableError(Exception):
    """Raised when the configured inference service cannot currently be reached."""


class InferenceNotSupportedError(InferenceUnavailableError):
    """Raised when a service interface does not implement response execution."""


class InferenceTimeoutError(Exception):
    """Raised when local inference exceeds the configured time limit."""


class InferenceRateLimitError(Exception):
    """Raised when the inference runtime explicitly rate-limits a request."""

    def __init__(self, retry_after_seconds: int | None = None) -> None:
        super().__init__()
        self.retry_after_seconds = retry_after_seconds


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

    async def create_response_async(
        self,
        request: ResponseRequest,
        context: Sequence[ConversationContextMessage] = (),
    ) -> AssistantResponse:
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
        selection = select_provider(self._settings, request.route_mode)
        if selection is None or selection.provider_id != "ollama" or selection.route != "local":
            _unavailable()
        payload = {
            "model": self._settings.ollama_model,
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                *({"role": message.role, "content": message.content} for message in context),
                {"role": "user", "content": request.prompt},
            ],
            "stream": False,
            "think": False,
            "options": {
                "num_ctx": 4096,
                "num_predict": self._settings.inference_max_output_tokens,
                "temperature": 0,
            },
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
            if error.code == 429:
                retry_after = _retry_after_seconds(error.headers.get("Retry-After"))
                raise InferenceRateLimitError(retry_after) from error
            if error.code == 503:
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

        input_tokens = _nonnegative_int(parsed_result.get("prompt_eval_count"))
        output_tokens = _nonnegative_int(parsed_result.get("eval_count"))
        total_duration_ns = _nonnegative_int(parsed_result.get("total_duration"))
        returned_model = parsed_result.get("model")
        model = (
            returned_model
            if isinstance(returned_model, str) and 1 <= len(returned_model) <= 128
            else self._settings.ollama_model
        )
        finish_reason = parsed_result.get("done_reason")
        metadata = ResponseMetadata(
            requested_route_mode=request.route_mode,
            system_prompt_version=SYSTEM_PROMPT_VERSION,
            finish_reason=finish_reason
            if isinstance(finish_reason, str)
            and len(finish_reason) <= 64
            and finish_reason.isascii()
            and finish_reason.replace("_", "").replace("-", "").replace(".", "").isalnum()
            else None,
        )
        metrics = ResponseMetrics(
            provider_id="ollama",
            usage_status=(
                "complete"
                if input_tokens is not None and output_tokens is not None
                else "partial"
                if input_tokens is not None or output_tokens is not None
                else "unavailable"
            ),
            input_tokens=input_tokens,
            output_tokens=output_tokens,
            total_tokens=(input_tokens + output_tokens)
            if input_tokens is not None and output_tokens is not None
            else None,
            total_tokens_basis=(
                "derived"
                if input_tokens is not None and output_tokens is not None
                else "unavailable"
            ),
            model_duration_ms=(total_duration_ns / 1_000_000)
            if total_duration_ns is not None
            else None,
            cost_status="unavailable",
        )
        return AssistantResponse(
            content=_guard_unsupported_action_claim(content),
            model=model,
            metadata=metadata,
            metrics=metrics,
        )

    async def create_response_async(
        self,
        request: ResponseRequest,
        context: Sequence[ConversationContextMessage] = (),
    ) -> AssistantResponse:
        """Call local Ollama asynchronously so client disconnect cancels the HTTP request."""
        selection = select_provider(self._settings, request.route_mode)
        if selection is None or selection.provider_id != "ollama" or selection.route != "local":
            _unavailable()
        payload = {
            "model": self._settings.ollama_model,
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                *({"role": message.role, "content": message.content} for message in context),
                {"role": "user", "content": request.prompt},
            ],
            "stream": False,
            "think": False,
            "options": {
                "num_ctx": 4096,
                "num_predict": self._settings.inference_max_output_tokens,
                "temperature": 0,
            },
        }
        try:
            async with asyncio.timeout(self._settings.inference_timeout_seconds):
                async with AsyncClient(
                    timeout=self._settings.inference_timeout_seconds,
                    follow_redirects=False,
                    trust_env=False,
                ) as client:
                    result_response = await client.post(
                        f"{self._settings.ollama_base_url}/api/chat",
                        json=payload,
                        headers={"Accept": "application/json"},
                    )
        except (TimeoutException, TimeoutError) as error:
            raise InferenceTimeoutError from error
        except ConnectError as error:
            raise InferenceUnavailableError from error
        except RequestError as error:
            raise InferenceUnavailableError from error

        if result_response.status_code == 429:
            retry_after = _retry_after_seconds(result_response.headers.get("Retry-After"))
            raise InferenceRateLimitError(retry_after)
        if result_response.status_code == 503:
            raise InferenceUnavailableError
        if not 200 <= result_response.status_code < 300:
            raise InferenceExecutionError
        try:
            result = result_response.json()
        except (ValueError, json.JSONDecodeError) as error:
            raise InferenceExecutionError from error

        if not isinstance(result, dict):
            raise InferenceExecutionError
        parsed_result = cast(dict[str, object], result)
        message = parsed_result.get("message")
        if not isinstance(message, dict):
            raise InferenceExecutionError
        content = cast(dict[str, object], message).get("content")
        if not isinstance(content, str) or not content.strip():
            raise InferenceExecutionError

        input_tokens = _nonnegative_int(parsed_result.get("prompt_eval_count"))
        output_tokens = _nonnegative_int(parsed_result.get("eval_count"))
        total_duration_ns = _nonnegative_int(parsed_result.get("total_duration"))
        returned_model = parsed_result.get("model")
        model = (
            returned_model
            if isinstance(returned_model, str) and 1 <= len(returned_model) <= 128
            else self._settings.ollama_model
        )
        finish_reason = parsed_result.get("done_reason")
        metadata = ResponseMetadata(
            requested_route_mode=request.route_mode,
            system_prompt_version=SYSTEM_PROMPT_VERSION,
            finish_reason=finish_reason
            if isinstance(finish_reason, str)
            and len(finish_reason) <= 64
            and finish_reason.isascii()
            and finish_reason.replace("_", "").replace("-", "").replace(".", "").isalnum()
            else None,
        )
        metrics = ResponseMetrics(
            provider_id="ollama",
            usage_status=(
                "complete"
                if input_tokens is not None and output_tokens is not None
                else "partial"
                if input_tokens is not None or output_tokens is not None
                else "unavailable"
            ),
            input_tokens=input_tokens,
            output_tokens=output_tokens,
            total_tokens=(input_tokens + output_tokens)
            if input_tokens is not None and output_tokens is not None
            else None,
            total_tokens_basis=(
                "derived"
                if input_tokens is not None and output_tokens is not None
                else "unavailable"
            ),
            model_duration_ms=(total_duration_ns / 1_000_000)
            if total_duration_ns is not None
            else None,
            cost_status="unavailable",
        )
        return AssistantResponse(
            content=_guard_unsupported_action_claim(content),
            model=model,
            metadata=metadata,
            metrics=metrics,
        )


def _nonnegative_int(value: object) -> int | None:
    """Accept only valid provider counters and omit missing/malformed metadata."""
    if isinstance(value, int) and not isinstance(value, bool) and value >= 0:
        return value
    return None


def _retry_after_seconds(value: str | None) -> int | None:
    """Accept a bounded delta-seconds Retry-After value, ignoring unsafe forms."""
    value = value.strip() if value is not None else None
    if value is None or not value.isascii() or not value.isdecimal():
        return None
    if len(value) > 4:
        return None
    seconds = int(value)
    if not 1 <= seconds <= 3600:
        return None
    return seconds
