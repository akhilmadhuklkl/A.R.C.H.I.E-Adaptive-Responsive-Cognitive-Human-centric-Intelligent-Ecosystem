# Phase 8 failure and recovery behavior review

**Task:** P08-C07  
**Status:** Complete as a source, test, and documentation review  
**Scope:** Browser conversation flow, local API errors, in-memory session/conversation state, and the current local Ollama request path  
**Data used:** Repository source and synthetic tests only  
**Boundary:** This review does not add retries, idempotency, persistence, provider fallback, or personal-content support.

## Purpose and review method

This review follows one request from the browser through API validation, session authorization, conversation reservation, provider execution, response normalization, and browser recovery. It records what the source currently does, what synthetic tests cover, and what remains ambiguous or missing. Source review is not a live runtime or end-to-end production reliability test.

## Source and test map

- [`routes/conversations.py`](../services/api/src/archie_api/routes/conversations.py) reserves, abandons, and commits conversation turns and maps provider outcomes to HTTP states.
- [`routes/responses.py`](../services/api/src/archie_api/routes/responses.py), [`error_handling.py`](../services/api/src/archie_api/error_handling.py), and [`schemas/errors.py`](../services/api/src/archie_api/schemas/errors.py) define normalized response errors.
- [`routes/response_execution.py`](../services/api/src/archie_api/routes/response_execution.py), [`services/responses.py`](../services/api/src/archie_api/services/responses.py), and [`provider_health.py`](../services/api/src/archie_api/provider_health.py) implement cancellation, timeout, provider calls, and health checks.
- [`conversations.py`](../services/api/src/archie_api/conversations.py) and [`sessions.py`](../services/api/src/archie_api/sessions.py) hold ephemeral process-local state.
- [`conversation-panel.tsx`](../apps/web/app/conversation-panel.tsx) implements browser recovery and optimistic transcript behavior.
- Synthetic coverage is in [`test_conversations.py`](../services/api/tests/test_conversations.py), [`test_response_routes.py`](../services/api/tests/test_response_routes.py), [`test_response_execution.py`](../services/api/tests/test_response_execution.py), [`test_ollama_service.py`](../services/api/tests/test_ollama_service.py), and the browser cancellation scenario in [`responsive.spec.ts`](../apps/web/e2e/responsive.spec.ts).

## Current failure behavior

| Failure or state | Current API behavior | Current browser/recovery behavior | Evidence and limit |
| --- | --- | --- | --- |
| Invalid body, invalid schema, or oversized prompt/body | Returns a normalized 400 or 413 before provider execution. An oversized current prompt releases its conversation reservation. | Shows a safe error. The prompt composer is cleared when sending begins and is restored only for browser cancellation, so other validation failures can require retyping. | Source review of request middleware and route ordering. See `middleware.py`, request schemas, and `test_conversations.py`. |
| Missing or expired session | Protected route returns normalized 401 before inference. | Clears the bearer token, marks local conversation context expired, and requires a new conversation/session path. | Source and synthetic route/session tests. Browser state behavior is covered by the session and conversation UI flow. |
| Missing, expired, or process-lost conversation | Returns 404 before inference when the conversation is not in the active process-local store. Process restart loses the session and conversation stores. | A stale conversation ID can continue to receive 404 until the user resets it or starts a new conversation. Reset treats API 404 as already absent and clears local UI state. | Source review of `sessions.py`, `conversations.py`, and `routes/conversations.py`. State is intentionally in memory and is not recovered after restart. |
| Conversation already has a response in flight | Returns 409 before a second provider request is started. | The normal single-panel UI disables concurrent sends, though another tab/client could encounter this case. | Conversation reservation source and tests. |
| API request throttle | Returns normalized 429 with a bounded `Retry-After`; no provider request starts for this rejection. | No automatic timer or retry. The user can wait and submit a new request. | Middleware and API tests. The throttle is process-local, not a durable or distributed quota. |
| Provider rate limit | Returns normalized 429 and includes only a valid bounded numeric `Retry-After` value. | No automatic replay. A later user submission is a new request. | Provider and route tests. The value is guidance, not a capacity or billing promise. |
| Provider connection unavailable or service returns unavailable | Returns normalized 503. The conversation turn is abandoned and not appended to API context. | Displays a safe error with request metadata. The submitted user message remains in browser state, while the composer is not restored for this failure. | Source and synthetic service/route tests. Generic request errors may not prove whether any bytes reached a provider. |
| Provider error or malformed response | Returns normalized 502. The incomplete exchange is not committed to API conversation context. No provider/model fallback or automatic retry occurs. | Displays a safe error. The failed prompt remains visible in the browser transcript but is absent from server-owned conversation context. | Source and synthetic provider/route tests. There is no provider body or stack trace in the public error envelope. |
| Inference timeout | Returns normalized 504 and abandons the in-flight turn. The full API request has a timeout, but a timeout does not establish that Ollama stopped computation. | No automatic retry. The prompt may remain visible in the transcript while the composer is empty. A re-submission is a new provider attempt. | Timeout and delayed synthetic-server tests. Real device/model timeout behavior was not measured here. |
| Browser cancellation or disconnect | API cancels the local HTTP client task, abandons the in-flight turn, and returns 499 when the server can still finish the path. | Shows that no answer was saved, restores the prompt to the composer, and explains that local model work may continue. | Cancellation source and synthetic tests. Closing the upstream request does not guarantee provider computation stopped. |
| Unexpected API exception | Returns a normalized 500 with a request ID and fixed safe message. | Shows a safe general error. No automatic retry is initiated. | Error handler source and synthetic tests. The public envelope does not identify whether dispatch occurred. |
| Conversation state changes after provider success | If the returned response cannot be committed to the conversation store, the API returns 409. | The browser sees a request-state conflict and no assistant answer. | Source review of `complete_turn`. Unlike the in-flight 409, this conflict can occur after provider work has completed. The current error envelope does not identify the stage. |

## Recovery guarantees that are present

- Provider failures do not cause automatic retries, route changes, or model switches.
- A failed or cancelled conversation turn is abandoned and is not appended as a complete exchange to server-owned context.
- A successful assistant turn is added to API-owned conversation state only after the response is complete and can be committed.
- The browser gets bounded error codes, fixed messages, and request identifiers for normalized API errors. Raw provider response bodies and exception text are not copied to the public error envelope.
- Rate-limit guidance is bounded. It does not trigger a background replay.
- Session and conversation data are process-local and bounded. Restart or expiry requires a fresh session/conversation instead of claiming recovery of old server context.

These controls reduce duplicate work from automatic application behavior. They do not guarantee exactly-once inference or guarantee that a timed-out/cancelled provider stopped processing.

## Gaps and follow-up decisions

| ID | Observed gap | Consequence | Recommended follow-up |
| --- | --- | --- | --- |
| FR-01 | `client_request_id` is accepted in the request schema, but the current route does not use it as a deduplication key. The browser generates a new ID for each submission. | A manual retry or a repeated submission can dispatch the same prompt again. There is no exactly-once guarantee after timeout, disconnect, or uncertain response delivery. | Before adding a retry button or any consequential action, decide whether to implement request-scoped idempotency, define its lifetime and storage boundary, and test duplicate submissions. Until then, keep retries user-initiated and clearly label them as new attempts. |
| FR-02 | On many HTTP/provider errors, the browser clears the composer but leaves the optimistic user message in its local transcript. The server correctly does not append that failed turn to conversation context. | The visible transcript and server context can differ, and the user may need to retype the prompt. Retyping can create another inference attempt. | Improve the UI in a later implementation task to preserve the draft and label the failed turn as incomplete, with an explicit user-controlled retry/new-attempt choice. Do not silently replay. |
| FR-03 | 409 is used both for a pre-dispatch busy conversation and for a post-provider response that could not be committed. | The client cannot tell whether provider work occurred from the status and normalized code alone. | Add a safe, stable failure-stage or outcome-uncertain distinction before relying on automatic or one-click retry. Keep both paths fail-closed meanwhile. |
| FR-04 | A 404 from a stale conversation ID is not automatically converted into a new conversation by the browser. | After API process restart or conversation expiry, repeated sends against the stale ID may keep failing until the user resets or starts a new conversation. | Add a clear recoverable prompt to create a new conversation, without pretending prior server context was recovered. |
| FR-05 | The generic `retryable` error field is true for the bounded 429 case and false for other normalized errors. It does not encode dispatch stage or completion certainty. | Consumers must not interpret `retryable: false` as proof that no inference ran, or a future `true` as permission for transparent replay. | Define field semantics and error-stage metadata before using it for automated recovery. Keep retries explicit and provider-agnostic rules conservative. |

## Safe recovery sequence for the current build

1. For a 400 or 413, correct the request or shorten the prompt. No provider retry is needed for a validation rejection.
2. For a 401, create a fresh session and conversation. Do not assume the old process-local context is recoverable.
3. For a 404, reset the stale local conversation or start a new one. Prior context may have expired or disappeared on process restart.
4. For a 409, first determine whether the request was rejected as already in flight. The current public response does not reliably distinguish that case from a post-provider commit conflict, so do not automate a retry.
5. For a 429, respect a valid `Retry-After` and let the user initiate a new attempt.
6. For 502, 503, 504, a disconnect, or an unexpected 500, show the request ID when available and avoid automatic replay or fallback. The user may initiate a new request after reviewing that it can cause additional local model work.
7. Re-check readiness after a service or process restart. A healthy status is a momentary check and does not promise that the next inference will complete.

## Verification and release boundary

The focused API suite for this review passed 81 synthetic tests across `test_conversations.py`, `test_response_routes.py`, `test_response_execution.py`, `test_ollama_service.py`, `test_error_handling.py`, and `test_sessions.py`. The focused browser cancellation scenario passed once with the configured installed-Chrome project. The Chromium project could not launch because its bundled browser executable is absent in this environment, so the installed-Chrome project was used. The full browser matrix was not run. These results do not establish exactly-once dispatch, current runtime behavior, real hardware recovery, or provider-side cancellation.

The identified UI recovery inconsistencies and lack of idempotency remain implementation follow-ups. They do not block recording P08-C07 or proceeding to the next Phase 8 governance record, P08-C08. They do block claims of exactly-once inference, transparent automatic retry safety, and production-grade recovery. They remain relevant to any personal-content or consequential-action release review. Phase 7 personal-content use remains NO-GO.

## P08-C07 completion evidence

Reviewed current source and synthetic-test coverage for request validation, session and conversation expiry, rate limits, provider failure, malformed responses, timeout, cancellation, unexpected errors, and response-commit conflict. Recorded current recovery behavior, no-retry guarantees, and five concrete implementation gaps. No code, provider, model, account, credential, host/runtime setting, or data changed. The focused API suite passed 81 synthetic tests, and the focused browser cancellation scenario passed once in installed Chrome. P08-C08 completed phase evidence and lessons. The planned Phase 8 task list is complete, and Phase 9 is next in sequence. Product-release gates remain open.
