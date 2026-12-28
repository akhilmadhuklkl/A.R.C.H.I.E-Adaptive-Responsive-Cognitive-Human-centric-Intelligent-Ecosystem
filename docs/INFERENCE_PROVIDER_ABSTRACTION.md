# Inference Provider Abstraction

## Status

Phase 2 interface design updated with the Phase 4 implementation boundary. The project has an opt-in loopback Ollama adapter using Qwen3 0.6B as the initial development/evaluation model. This is not a production model approval. No hosted provider or deployment is selected. “Provider” here means any local or hosted inference implementation behind the internal contract.

The browser/API wire contract and normalized errors are specified in [`API_CONVENTIONS.md`](API_CONVENTIONS.md).

The Phase 8 provider-neutral contract, including method behavior and trust boundaries, is specified in [`PHASE8_PROVIDER_ADAPTER_INTERFACE.md`](PHASE8_PROVIDER_ADAPTER_INTERFACE.md).

## Goals

- Keep application and future orchestration code independent of provider-specific SDKs and response formats.
- Support explicit local and hosted inference routes without assuming either is always available.
- Preserve online/offline feature parity as a requirement and make unsupported routes visible.
- Normalize errors, streaming, cancellation, and usage metadata.
- Keep credentials and provider settings outside browser-delivered code.

## Proposed request contract

| Field          | Purpose                                                             | Constraint                                                               |
| -------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------------ |
| `request_id`   | Correlate lifecycle and content-free diagnostics.                   | Random identifier, not derived from prompt text.                         |
| `session_id`   | Bind request to authenticated/authorized application session.       | Never grants extra permissions by itself.                                |
| `messages`     | Current prompt and minimum active context needed for response.      | Ephemeral; excluded from routine logs.                                   |
| `route`        | Explicit `local` or `hosted` route selected by user/product policy. | Never silently change route.                                             |
| `capabilities` | Requested response capabilities such as streaming or cancellation.  | Adapter declares support; caller handles unsupported capability clearly. |
| `limits`       | Input/output token or resource/time bounds where supported.         | Must not be interpreted as a billing guarantee.                          |

## Proposed response contract

- `request_id` and `route_used` so the UI can show where processing occurred.
- Response content or structured stream chunks with a clear terminal `completed`, `cancelled`, or `failed` state.
- Normalized error category such as `unavailable`, `timeout`, `rate_limited`, `invalid_request`, `policy_denied`, or `provider_error`.
- Optional usage/cost metadata only when the adapter can report it accurately.
- No raw credentials, provider stack traces, or provider-specific secret-bearing payloads.

## Adapter interface responsibilities

1. Validate the provider configuration and report readiness without exposing credentials.
2. Declare supported route, streaming, cancellation, and context limits.
3. Accept normalized messages and request controls, then translate to the provider-specific API.
4. Normalize response chunks, terminal states, errors, and usage data.
5. Stop local output immediately on cancellation. Report separately if provider-side cancellation is unsupported or uncertain.
6. Never persist conversation history as personal memory. Do not enable provider state storage unless a later decision explicitly allows it.
7. Prevent a local failure from falling back to hosted inference without an explicit policy and visible owner approval.

## Route behavior

Detailed mode policy, fallback matrix, and verification cases are in [`REQUEST_ROUTING.md`](REQUEST_ROUTING.md).

- **Local adapter:** Executes on the owner’s device or approved local process and is the only allowed inference route when offline. Readiness includes model/runtime availability and resource checks.
- **Hosted adapter:** Used only while online and after provider data handling, account configuration, credentials, and cost are reviewed. It is not the offline fallback.
- **No route available:** Return a normalized `unavailable` result. Preserve retry/reset options and explain the limitation.
- **Route change:** Display the proposed route before the request if data would cross the device boundary. Do not automatically transmit content online after local error.

## Test requirements

- Adapter contract tests run against a fake provider so application logic can be tested without accounts or charges.
- Each real adapter must pass compatible response, streaming, timeout, cancellation, error-normalization, and secret-redaction tests.
- Verify offline requests never contact a hosted endpoint.
- Verify provider switching cannot duplicate or silently reroute a request.
- Check that provider-specific request/response objects do not leak into the UI or business modules.

## Open decisions

- Which local runtime and model can satisfy device, offline, latency, and quality needs?
- Which hosted provider, if any, meets privacy and spending requirements?
- Which API schema/version and streaming transport should the FastAPI layer expose?
- How does the web client discover and authenticate to the local inference service?
- What context-window and local model download/update behavior is acceptable?

## Recommended evaluation candidate

Ollama is the recommended first local runtime to evaluate on the Windows development computer. This is not a production selection. See [`INFERENCE_RUNTIME_RECOMMENDATION.md`](INFERENCE_RUNTIME_RECOMMENDATION.md) for evaluation and security requirements.
