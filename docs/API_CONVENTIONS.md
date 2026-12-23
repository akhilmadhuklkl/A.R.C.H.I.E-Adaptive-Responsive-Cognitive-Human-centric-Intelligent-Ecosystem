# API Conventions and Error Responses

## Status

Phase 2 contract draft for the browser client and FastAPI boundary. `/api/v1/status` reports API-process readiness only. `POST /api/v1/responses` validates and delegates response execution to `archie_api.services.responses`. The default disables inference. When explicitly enabled, one local Ollama model can be called using bounded, non-streaming requests. Hosted routes are refused, and no automatic retry occurs. Normalized errors and UUIDv4 request IDs remain shared across API routes. The API exposes no provider credential or hosted inference configuration.

## General conventions

- Use HTTPS for remote deployment. For a local service, bind to loopback and use an explicitly secured browser-to-local connection strategy.
- Use `/api/v1` as the proposed versioned prefix. Return JSON with UTF-8 content types.
- Use lower_snake_case JSON field names and ISO 8601 UTC timestamps.
- Generate opaque random request/session identifiers. Do not derive identifiers from user content.
- Enforce request body, prompt, turn-count, and output limits at the API boundary.
- Enforce a 128 KiB total body limit for `/api/v1/` requests. Reject oversized declared lengths before downstream work and count streamed chunks so omitting `Content-Length` cannot bypass the limit. Return normalized `413` without parsing or echoing an oversized body.
- Authenticate and authorize before inference. Validate `Origin`/CSRF controls for cookie-authenticated remote requests.
- Never return provider keys, stack traces, raw provider payloads, prompts from logs, or internal host paths.
- Keep API and provider details out of the UI contract. Use typed normalized errors.

## Implemented local API authentication behavior

The current API uses the local operating-system account as its trust boundary for a single owner. It does not provide remote sign-in or isolate another process running under the same trusted account. The development settings accept loopback API hosts only. Any remotely reachable deployment requires a separate identity, access-control, and threat-review decision.

| Method and path                   | Authentication and origin requirement                                                                                       | Result                                                                                                                                                                                                |
| --------------------------------- | --------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `GET /api/v1/status`              | No bearer session. Browser CORS still applies when an `Origin` is supplied.                                                 | API-process readiness only.                                                                                                                                                                           |
| `POST /api/v1/sessions`           | Exact configured local `Origin` required. This endpoint creates a session and does not require a pre-existing bearer token. | `201` with session metadata and a bearer token returned once.                                                                                                                                         |
| `GET /api/v1/sessions/current`    | Exact configured local `Origin` and active `Authorization: Bearer <token>` required.                                        | `200` with current session metadata. The bearer token is omitted.                                                                                                                                     |
| `DELETE /api/v1/sessions/current` | Exact configured local `Origin` and active bearer token required.                                                           | `204` after revoking the current session.                                                                                                                                                             |
| `POST /api/v1/responses`          | Exact configured local `Origin` and active bearer token required.                                                           | With inference disabled, returns normalized `503`. With opt-in local Ollama configured, returns a non-streaming response or normalized `502`, `503`, or `504`. No hosted fallback or automatic retry. |

The browser should keep the bearer token in memory. The API stores only its SHA-256 digest. Missing, unknown, expired, or revoked bearer credentials receive normalized `401` with `WWW-Authenticate: Bearer`. A protected request from an unconfigured origin is denied with normalized `403`. CORS allows configured origins only, permits `GET`, `POST`, and `DELETE`, allows `Authorization`, `Content-Type`, and `X-Request-ID`, exposes `X-Request-ID`, and disables credentials. Session expiry defaults remain provisional and process restart clears all sessions.

The web client may show normalized error code, HTTP status, operation label, and request ID as safe diagnostic details. It does not log or report prompt/response content, bearer tokens, raw response bodies, or unfiltered network exceptions. No remote client telemetry endpoint is configured.

## API interactions

| Interaction or path                                      | Purpose                                     | Notes                                                                                                                                                                    |
| -------------------------------------------------------- | ------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `GET /api/v1/status`                                     | Return API-process readiness summary.       | Implemented. Does not report provider or database readiness and does not claim assistant capabilities are available. No prompts, secrets, or detailed environment paths. |
| `POST /api/v1/responses`                                 | Return an authenticated local response.     | Implemented for opt-in non-streaming Ollama requests. Disabled/hosted selection returns `503`, local failure `502`, and timeout `504`.                                   |
| `POST /api/v1/conversations`                             | Start an ephemeral conversation session.    | Implemented. Returns `ConversationCreatedResponse` with random conversation ID and expiry. No persistent record.                                                         |
| `POST /api/v1/conversations/{conversation_id}/responses` | Submit a user turn and receive a response.  | Implemented. Body uses `ConversationResponseRequest`. Server checks session ownership and route policy. Returns `ConversationTurnResponse` after a complete response.    |
| `DELETE /api/v1/conversations/{conversation_id}`         | Reset and invalidate active context.        | Implemented. Returns `200` with `ConversationResetResponse` after application state is cleared. Does not claim provider-side deletion.                                   |
| Browser abort of an active response request              | Stop waiting for the current non-streaming response. | Implemented through request disconnect. The API abandons the incomplete turn and cancels its asynchronous upstream HTTP request. No dedicated cancel endpoint exists, and provider computation stopping is not confirmed. |

## Active conversation request shape

```json
{
  "prompt": "string",
  "route_mode": "offline_local",
  "stream": false,
  "client_request_id": "opaque-random-id"
}
```

The client sends only the current prompt and route options. It cannot submit a system instruction, role-labelled history, or provider messages. The API retrieves earlier turns from active process-local context associated with the authenticated session. The route mode is required and never defaults to hosted based on connectivity. The current request accepts `offline_local` and `online_local_preferred` through the local Ollama adapter when explicitly enabled. `online_hosted_selected` is refused with `503`. Streaming is currently unsupported and the request must set `stream` to `false`. Prompts are capped at 16,384 characters. The adapter has a configured timeout and output-token cap and does not retry after dispatch.

P05-04 defined schemas in `archie_api.schemas.conversations`, and P05-05 implements the conversation endpoints and process-local store. `ConversationResponseRequest` carries only the new prompt and route options. Client-supplied historical role/message arrays are rejected. The API assembles earlier turns from the conversation bound to the authenticated application session. Each conversation expires after 30 minutes of inactivity or at the owner session's absolute expiry. It retains at most 12 complete turns and trims oldest turns to keep prior context plus the current prompt within 16,384 content characters. `context_truncated` remains true after trimming so the client can explain that older details may be unavailable. Logout clears conversations for that session. State is lost on API restart. These limits are provisional and do not provide token-aware context management.

## Non-streaming conversation response shape

```json
{
  "conversation_id": "opaque-random-id",
  "request_id": "uuid-v4",
  "expires_at": "2026-12-22T12:30:00Z",
  "content": "string",
  "model": "qwen3:0.6b",
  "metadata": {
    "requested_route_mode": "offline_local",
    "system_prompt_version": "0.1.0",
    "finish_reason": "stop"
  },
  "metrics": {
    "input_tokens": 23,
    "output_tokens": 7,
    "total_tokens": 30,
    "model_duration_ms": 1250.0
  },
  "context_truncated": false
}
```

`metadata` and `metrics` are nullable. Metadata identifies the validated requested route mode, API-owned system-prompt version, and, when Ollama returns a safe completion reason, its finish reason. The response model name uses the runtime-reported name when valid and otherwise the configured model name. Metrics contain only provider-reported local token counts and model duration. Missing or malformed Ollama values remain null. `model_duration_ms` is Ollama's `total_duration` converted from nanoseconds. It does not represent browser time-to-first-token or the full API request duration. These fields are returned with that response and are not stored in SQLite or logged. This shape matches the implemented `ConversationTurnResponse` and `AssistantResponse`.

## System prompt ownership and versioning

The system instruction is owned by the API in `archie_api.prompts`. Version `0.1.0` is sent as a separate first `system` message on each local model request. API-assembled prior conversation turns and the current user prompt follow as separate messages with only `user` or `assistant` roles. The browser request schema does not accept a system prompt or role-labelled message list. Changes to the instruction require an explicit version update and regression review. The active version is returned in response metadata so test and evaluation results can be tied to the policy used. Role separation and tests reduce accidental trust confusion, but do not make the prompt a security boundary or guarantee model compliance.

## Streaming events (deferred proposal)

Streaming is deferred for v0.1. Revisit the transport after the browser interaction exists and local first-visible-response latency is measured. If server-sent events are selected then, emit a small documented event set: `request_started`, `response_delta`, `completed`, `cancelled`, and `error`. Every event contains a request ID and status metadata; only response deltas contain response text. End the stream after one terminal event. Partial output followed by an error must remain marked incomplete. The client must be able to stop rendering immediately after cancel/reset. These event names are a proposal, not an implemented contract.

## Error envelope

```json
{
  "error": {
    "code": "route_unavailable",
    "message": "The selected inference route is not available.",
    "retryable": false,
    "request_id": "opaque-random-id"
  }
}
```

Keep messages user-safe and actionable. Do not return prompt content, credentials, internal stack traces, or raw provider diagnostics.

## Error code and HTTP mapping

| HTTP | Code                      | Meaning/recovery                                                                                                                          |
| ---- | ------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- |
| 400  | `invalid_request`         | Missing or invalid fields. Client may correct the request.                                                                                |
| 422  | `invalid_request`         | Compatibility mapping for validation failures that originate outside request parsing.                                                     |
| 401  | `authentication_required` | Missing/expired authentication for a deployment that requires it.                                                                         |
| 403  | `permission_denied`       | Session lacks permission for route/capability. Do not retry unchanged.                                                                    |
| 404  | `not_found`               | The requested resource was not found. Verify the path or start a new conversation when applicable.                                        |
| 405  | `method_not_allowed`      | The requested HTTP method is not supported for this path.                                                                                 |
| 409  | `request_state_conflict`  | Request already terminal or conflicting state. Fetch/reconcile state before retry.                                                        |
| 413  | `request_too_large`       | Context exceeds configured limits. Reduce prompt or begin a new conversation.                                                             |
| 415  | `unsupported_media_type`  | Send a supported request content type.                                                                                                    |
| 429  | `rate_limited`            | The API or selected inference runtime is rate-limited. Return a validated `Retry-After` delta when available. Do not retry automatically. |
| 503  | `route_unavailable`       | Selected local/hosted route is not ready. Do not switch route silently.                                                                   |
| 504  | `inference_timeout`       | Request timed out. Outcome may be unknown if dispatch occurred; reconcile before retrying.                                                |
| 500  | `internal_error`          | Unexpected failure. Return a generic message and request ID only.                                                                         |

## Security and privacy requirements

- Validate all IDs against the authenticated session and conversation ownership.
- Do not trust client-supplied route, capability, or session fields without server-side policy checks.
- CORS must allow only the configured web origin. Local API CORS/Origin behavior requires malicious-origin testing.
- Do not put tokens, prompts, or response content in URLs.
- Do not log request bodies. Log only the validated request ID, method, matched route template, timing, and status.
- API cancellation, reset, and retry must match `FAILURE_RECOVERY.md` and `REQUEST_ROUTING.md`.

## Open choices

- Token-aware context limits and model-specific overflow behavior after hardware and model evaluation.
- Whether measured browser latency warrants revisiting the deferred v0.1 streaming decision, and which transport to use if so.
- Session cookie/auth mechanism and local API discovery.
- Confirm provisional character and turn limits against selected model/runtime and hardware tests.
- Whether client-supplied or server-generated idempotency keys are needed for inference retries.
