# Phase 8 provider adapter interface

**Task:** P08-03  
**Status:** Complete as a provider-neutral design contract  
**Implementation:** Not included in this task  
**Provider selection:** None

## Purpose and boundary

This contract defines how the FastAPI application can call a local or hosted inference adapter without exposing provider-specific request formats to the rest of A.R.C.H.I.E. It formalizes the draft in `INFERENCE_PROVIDER_ABSTRACTION.md` and uses the capability requirements in `PHASE8_PROVIDER_CAPABILITIES.md`.

The trusted application service chooses and authorizes exactly one route before calling an adapter. An adapter reports the route it serves and returns a result for one request. It does not select another adapter, change routes, execute tools, persist user history, or decide that a request is authorized. Provider terms, credentials, account access, and billing remain outside this design task.

## Contract types

The following Python-like definitions describe the interface. They are a design specification and are not application code.

```python
from dataclasses import dataclass
from decimal import Decimal
from enum import StrEnum
from typing import Protocol, Sequence

class Route(StrEnum):
    LOCAL = "local"
    HOSTED = "hosted"

class Role(StrEnum):
    SYSTEM = "system"
    USER = "user"
    ASSISTANT = "assistant"

@dataclass(frozen=True)
class Message:
    role: Role
    content: str

@dataclass(frozen=True)
class RequestLimits:
    timeout_ms: int
    max_output_tokens: int | None = None

@dataclass(frozen=True)
class GenerationRequest:
    request_id: str
    route: Route
    messages: Sequence[Message]
    limits: RequestLimits
    model_id: str | None = None
    response_schema: dict[str, object] | None = None

class CapabilityStatus(StrEnum):
    SUPPORTED = "supported"
    UNSUPPORTED = "unsupported"
    UNKNOWN = "unknown"

@dataclass(frozen=True)
class ModelCapabilities:
    model_id: str
    text_generation: CapabilityStatus
    max_input_tokens: int | None
    max_output_tokens: int | None
    configured_context_tokens: int | None
    configured_output_token_limit: int | None
    structured_output: CapabilityStatus
    streaming: CapabilityStatus
    cancellation: CapabilityStatus
    audio_input: CapabilityStatus
    audio_output: CapabilityStatus

@dataclass(frozen=True)
class AdapterDescriptor:
    adapter_id: str
    route: Route
    models: Sequence[ModelCapabilities]

class ReadinessState(StrEnum):
    READY = "ready"
    NOT_CONFIGURED = "not_configured"
    UNAVAILABLE = "unavailable"
    UNKNOWN = "unknown"

@dataclass(frozen=True)
class Readiness:
    state: ReadinessState
    adapter_id: str
    route: Route
    model_id: str | None
    safe_reason_code: str | None

class Outcome(StrEnum):
    COMPLETED = "completed"
    CANCELLED = "cancelled"
    FAILED = "failed"
    UNKNOWN = "unknown"

class ErrorCode(StrEnum):
    UNAVAILABLE = "unavailable"
    TIMEOUT = "timeout"
    RATE_LIMITED = "rate_limited"
    INVALID_REQUEST = "invalid_request"
    POLICY_DENIED = "policy_denied"
    AUTHENTICATION_FAILED = "authentication_failed"
    PROVIDER_ERROR = "provider_error"
    UNKNOWN_OUTCOME = "unknown_outcome"

@dataclass(frozen=True)
class NormalizedError:
    code: ErrorCode
    safe_message: str
    retryable_hint: bool

@dataclass(frozen=True)
class Usage:
    input_tokens: int | None = None
    output_tokens: int | None = None
    total_tokens: int | None = None
    cost_amount: Decimal | None = None
    cost_currency: str | None = None
    cost_basis: str | None = None  # provider_reported or estimate

@dataclass(frozen=True)
class GenerationResult:
    request_id: str
    route_used: Route
    adapter_id: str
    model_id: str | None
    outcome: Outcome
    text: str | None = None
    error: NormalizedError | None = None
    usage: Usage | None = None
    provider_request_id: str | None = None

class ProviderAdapter(Protocol):
    def describe(self) -> AdapterDescriptor: ...
    async def readiness(self) -> Readiness: ...
    async def generate(self, request: GenerationRequest) -> GenerationResult: ...
```

The implementation metadata and evidence states are recorded in [`PHASE8_MODEL_CAPABILITY_METADATA.md`](PHASE8_MODEL_CAPABILITY_METADATA.md). Unknown model limits stay unknown, while A.R.C.H.I.E.-configured request limits are labeled separately. `response_schema` is optional and must be checked against the model’s declared capabilities. Tool declarations and tool execution are intentionally outside this interface. Audio fields describe later evaluation needs and do not mean that audio is enabled in the current application.

## Method behavior

### `describe`

Returns a static, non-secret description of the adapter’s route and model capabilities. It does not make a network request, load a model, expose credentials, or claim that the adapter is ready. Limits that cannot be known must be returned as unknown rather than guessed.

### `readiness`

Reports whether configuration and the selected route can serve requests. It does not send user content. Routine readiness checks must not silently activate a provider, select a different model, create provider state, or incur paid inference. If verifying a hosted service would make a network request or incur a charge, that probe requires a separately configured and explicitly authorized operational check. A readiness result is not an authorization decision.

### `generate`

Processes one normalized request using the route bound by the trusted caller. The adapter validates that the request route matches its own descriptor, translates messages and limits for its provider, and normalizes the result. The adapter does not retry, replay, or route the request elsewhere. Provider-specific configuration and credentials are supplied only through a later server-side configuration mechanism.

`request_id` is generated by the trusted service and is not derived from user text. Session identity and permission decisions are checked before adapter invocation and are not forwarded to a provider unless a separately reviewed need requires it. The system message is constructed by trusted server code and cannot be replaced by browser input.

## Result and failure rules

- `completed` requires a final result. The adapter must not label partial output as complete.
- `cancelled` means the adapter stopped returning output locally. Provider-side cancellation is reported as confirmed, unsupported, or unknown through safe metadata in a later implementation. A cancelled result does not claim that remote compute or billing stopped.
- `failed` includes a normalized error category and safe user-facing message. Raw provider responses, stack traces, credentials, and headers are excluded.
- `unknown` is used when dispatch or completion cannot be determined. It is not automatically retried because the provider may already have processed or billed the request.
- `retryable_hint` is advice for the trusted caller. It does not start a retry. Any retry is a new authorized attempt and must preserve the selected route.
- Usage and cost are returned only when available and properly labeled. An estimate must be identified as an estimate. Absence of usage data does not mean zero cost.
- `route_used` must match the authorized route. Any mismatch is an adapter contract failure and must fail closed.

## Optional extensions

Streaming and cancellation may be exposed as optional adapter methods only when `describe` advertises the capability. The current FastAPI response remains non-streaming under the existing project decision. A later streaming design must preserve one terminal outcome and identify incomplete output accurately. Cancellation remains best-effort unless provider documentation and tests establish stronger behavior.

Structured output may be requested only for a declared supported schema mode. The application validates the returned structure. A structured response or proposed tool call never grants permission or directly executes an action.

## Trusted-boundary responsibilities

| Layer | Responsibility |
| --- | --- |
| FastAPI application service | Authenticate and authorize the request, construct trusted system instructions, select one permitted route, enforce request limits, and decide whether a retry may be offered. |
| Adapter | Translate the normalized request, call only its declared provider route, report capability and result metadata, and normalize errors without leaking secrets. |
| Provider | Process request content under the exact reviewed product terms and settings. Provider claims do not replace A.R.C.H.I.E. authorization or lifecycle controls. |
| Browser client | Display the selected route and outcome. It does not hold provider credentials or make trusted permission decisions. |
| Tool executor | Remains a separate future component. It validates proposed tool calls, authorization, arguments, approvals, and execution results. |

No layer treats network access as permission to use a hosted route. Local failure cannot trigger a hosted call. Personal content remains blocked by the separate Phase 7 release gate.

## Contract tests for later implementation

A fake adapter should cover at least the following cases before a real adapter is enabled:

1. Descriptor and readiness expose no credentials or prompt content.
2. A route mismatch is rejected before provider dispatch.
3. Completed, timeout, unavailable, rate-limited, authentication failure, cancellation, malformed response, and unknown-outcome results normalize correctly.
4. Provider errors and logs contain no prompt, response, credential, raw header, or secret-bearing exception.
5. Unknown outcomes do not trigger an automatic retry or route change.
6. A declared unsupported structured-output, streaming, cancellation, or audio request fails clearly.
7. Usage fields distinguish provider-reported values, estimates, and unavailable values.
8. Any future tool proposal remains inert until a separate trusted permission and execution flow accepts it.

## P08-03 completion evidence

Defined the provider-neutral types, required adapter methods, readiness and generation behavior, route binding, normalized outcomes, optional capability extensions, trusted-layer responsibilities, and fake-adapter contract tests. The protocol remains a design artifact. No interface code, provider, model, account, credential, configuration, hosted request, paid service, tool execution, or personal-content processing was added. P08-04 is next for provider-specific configuration validation.
