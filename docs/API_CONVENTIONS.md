# API Conventions and Error Responses

## Status

Phase 2 contract draft for the browser client and FastAPI boundary. `/api/v1/status` reports API-process readiness only. P04-08 attaches the reusable response-request schema to the protected `POST /api/v1/responses` route. P04-14 separates that route from response execution through `archie_api.services.responses`. The route owns HTTP validation and normalized error mapping, the schema owns input validation, and the service owns execution availability. Its default implementation fails closed with HTTP 503 because inference is not configured. It does not dispatch to a provider or produce an assistant response. P04-09 returns normalized JSON error envelopes for API errors, validation failures, origin rejections, CORS preflight denials, and unexpected exceptions. P04-11 assigns one UUIDv4 request ID to every `/api/v1` request and carries it through response headers, error bodies, and structured logs. A client-supplied `X-Request-ID` is preserved only when it is a canonical UUIDv4. Missing or invalid values are replaced with a generated UUIDv4. CORS permits the request header and exposes it to the browser. Other endpoint paths and transport remain proposals to validate when local-service discovery and hosting are selected. No provider-specific schema is exposed to the client.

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

| Method and path                   | Authentication and origin requirement                                                                                       | Result                                                                                                                                    |
| --------------------------------- | --------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- |
| `GET /api/v1/status`              | No bearer session. Browser CORS still applies when an `Origin` is supplied.                                                 | API-process readiness only.                                                                                                               |
| `POST /api/v1/sessions`           | Exact configured local `Origin` required. This endpoint creates a session and does not require a pre-existing bearer token. | `201` with session metadata and a bearer token returned once.                                                                             |
| `GET /api/v1/sessions/current`    | Exact configured local `Origin` and active `Authorization: Bearer <token>` required.                                        | `200` with current session metadata. The bearer token is omitted.                                                                         |
| `DELETE /api/v1/sessions/current` | Exact configured local `Origin` and active bearer token required.                                                           | `204` after revoking the current session.                                                                                                 |
| `POST /api/v1/responses`          | Exact configured local `Origin` and active bearer token required.                                                           | Validated request is delegated to the response service. Current unconfigured service returns normalized `503` without inference dispatch. |

The browser should keep the bearer token in memory. The API stores only its SHA-256 digest. Missing, unknown, expired, or revoked bearer credentials receive normalized `401` with `WWW-Authenticate: Bearer`. A protected request from an unconfigured origin is denied with normalized `403`. CORS allows configured origins only, permits `GET`, `POST`, and `DELETE`, allows `Authorization`, `Content-Type`, and `X-Request-ID`, exposes `X-Request-ID`, and disables credentials. Session expiry defaults remain provisional and process restart clears all sessions.

## Proposed endpoints

| Method and path                                          | Purpose                                     | Notes                                                                                                                                                                    |
| -------------------------------------------------------- | ------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `GET /api/v1/status`                                     | Return API-process readiness summary.       | Implemented. Does not report provider or database readiness and does not claim assistant capabilities are available. No prompts, secrets, or detailed environment paths. |
| `POST /api/v1/responses`                                 | Validate an authenticated response request. | Implemented. Validation and application errors use the normalized envelope. Valid requests receive a 503 because inference is not configured, with no dispatch.          |
| `POST /api/v1/conversations`                             | Start an ephemeral conversation session.    | Returns random conversation ID and expiry/state. No persistent record.                                                                                                   |
| `POST /api/v1/conversations/{conversation_id}/responses` | Submit a user turn and receive a response.  | Body includes prompt, explicit route mode, and response options. Server checks session ownership and route policy.                                                       |
| `DELETE /api/v1/conversations/{conversation_id}`         | Reset and invalidate active context.        | Idempotent from the client’s perspective; response confirms application state was cleared. Does not claim provider-side deletion.                                        |
| `POST /api/v1/requests/{request_id}/cancel`              | Request cancellation of an active response. | Returns accepted/unknown state. Does not claim provider work stopped unless verified.                                                                                    |

## Request shape (proposal)

```json
{
  "prompt": "string",
  "route_mode": "offline_local",
  "stream": true,
  "client_request_id": "opaque-random-id"
}
```

The client sends the current prompt. The server retrieves prior turns only from the active ephemeral context associated with the authenticated session, if that architecture is selected. If context is client-held, the body includes only the validated current-session turns needed for the answer. That placement remains an architecture choice. The route mode is required and must never default to hosted based on connectivity. P04-08 implements this shape as a reusable Pydantic request schema and attaches it to `POST /api/v1/responses`. This route authenticates and validates the request but does not dispatch inference. It returns HTTP 503 until an inference route is implemented. P04-09 applies the normalized error envelope to failures, while the proposed success response remains unimplemented. The initial request schema accepts only `offline_local`, `online_local_preferred`, or `online_hosted_selected`, requires an explicit boolean `stream` value, rejects unknown fields and whitespace-only prompts, and provisionally limits prompts to 16,384 characters. The prompt ceiling is an implementation guard pending model-context and hardware validation. No inference route is dispatched by this schema.

## Non-streaming response shape (proposal)

```json
{
  "request_id": "opaque-random-id",
  "conversation_id": "opaque-random-id",
  "route_used": "offline_local",
  "status": "completed",
  "response": "string",
  "usage": null
}
```

`usage` is optional and must be `null` when accurate usage is unavailable. It must not imply a billing guarantee. This is a proposed success shape and is not returned by the current validation-only route.

## Streaming events (proposal)

If server-sent events are selected, emit a small documented event set: `request_started`, `response_delta`, `completed`, `cancelled`, and `error`. Every event contains a request ID and status metadata; only response deltas contain response text. End the stream after one terminal event. Partial output followed by an error must remain marked incomplete. The client must be able to stop rendering immediately after cancel/reset.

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

| HTTP | Code                      | Meaning/recovery                                                                                   |
| ---- | ------------------------- | -------------------------------------------------------------------------------------------------- |
| 400  | `invalid_request`         | Missing or invalid fields. Client may correct the request.                                         |
| 422  | `invalid_request`         | Compatibility mapping for validation failures that originate outside request parsing.              |
| 401  | `authentication_required` | Missing/expired authentication for a deployment that requires it.                                  |
| 403  | `permission_denied`       | Session lacks permission for route/capability. Do not retry unchanged.                             |
| 404  | `not_found`               | The requested resource was not found. Verify the path or start a new conversation when applicable. |
| 405  | `method_not_allowed`      | The requested HTTP method is not supported for this path.                                          |
| 409  | `request_state_conflict`  | Request already terminal or conflicting state. Fetch/reconcile state before retry.                 |
| 413  | `request_too_large`       | Context exceeds configured limits. Reduce prompt or begin a new conversation.                      |
| 415  | `unsupported_media_type`  | Send a supported request content type.                                                             |
| 429  | `rate_limited`            | Request limit reached. Return `Retry-After` when safe.                                             |
| 503  | `route_unavailable`       | Selected local/hosted route is not ready. Do not switch route silently.                            |
| 504  | `inference_timeout`       | Request timed out. Outcome may be unknown if dispatch occurred; reconcile before retrying.         |
| 500  | `internal_error`          | Unexpected failure. Return a generic message and request ID only.                                  |

## Security and privacy requirements

- Validate all IDs against the authenticated session and conversation ownership.
- Do not trust client-supplied route, capability, or session fields without server-side policy checks.
- CORS must allow only the configured web origin. Local API CORS/Origin behavior requires malicious-origin testing.
- Do not put tokens, prompts, or response content in URLs.
- Do not log request bodies. Log only the validated request ID, method, matched route template, timing, and status.
- API cancellation, reset, and retry must match `FAILURE_RECOVERY.md` and `REQUEST_ROUTING.md`.

## Open choices

- Whether conversation turns live transiently on the client or in an ephemeral API process.
- Whether to use SSE, fetch streaming, or non-streaming responses for v0.1.
- Session cookie/auth mechanism and local API discovery.
- Exact request/context limits after model/runtime selection and hardware tests.
- Whether client-supplied or server-generated idempotency keys are needed for inference retries.
