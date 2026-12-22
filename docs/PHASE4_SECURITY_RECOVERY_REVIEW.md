# Phase 4 Backend Security and Recovery Review

## Review scope

This review covers the implemented local API foundation through P04-17. It uses synthetic test requests and the documented local-only, single-owner boundary. No inference runtime, database, remote deployment, real personal content, or external account is connected. Passing this review does not establish production or release readiness.

## Current controls and evidence

| Area                | Implemented control                                                                                                                                                                                                                                                                         | Evidence and remaining boundary                                                                                                                                                          |
| ------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Network exposure    | Development settings accept loopback hosts only, and the runner binds to the configured host.                                                                                                                                                                                               | `config.py`, `run.py`, and configuration tests cover supported values. The process is not isolated from another process under the same trusted operating-system account.                 |
| Browser origin      | Session endpoints and state-changing `/api/v1` requests require an exact configured local `Origin`. CORS allows configured origins only and does not allow credentials.                                                                                                                     | Authorization tests cover missing, disallowed, and allowed origins plus preflight. Origin checks are browser-path controls and are not proof of OS identity.                             |
| Session credentials | Bearer tokens are unpredictable, returned once at creation, kept in process memory, and stored server-side as SHA-256 digests. Expired and revoked credentials are rejected.                                                                                                                | Session tests cover creation, lookup, idle and absolute expiry, revocation, and restart loss. The 30-minute idle and 8-hour absolute defaults remain provisional.                        |
| API authorization   | Protected session and response routes require an active bearer session. The local owner principal does not authenticate a request by itself.                                                                                                                                                | Authorization and response-route tests cover missing, invalid, revoked, and active sessions. No remote identity or multi-user isolation is implemented.                                  |
| Input and dispatch  | `/api/v1/` request bodies are capped at 128 KiB before downstream parsing. Response requests also reject unknown fields, constrain prompt length and route mode, and pass validated data through an application-service boundary. The default service does not dispatch or persist content. | Request and response-route tests cover validation, body-size rejection, streamed chunks, schema metadata, and fail-closed `503` behavior.                                                |
| Errors and logging  | Normalized errors omit exception details and prompts. Structured request logs use an allowlist and include a request ID. Uvicorn access logging is disabled.                                                                                                                                | Error, logging, and request-ID tests verify redaction and ID consistency. This is not a guarantee that future runtime/provider libraries or host-level diagnostics will be content-free. |
| Retry and timeout   | The current response service returns immediately as unavailable. No inference retry, dispatch timeout, streaming, or cancellation is implemented.                                                                                                                                           | No runtime behavior is claimed. Define timeouts and ambiguous-dispatch recovery when a runtime is selected. Never retry a possibly dispatched request silently.                          |
| Data lifetime       | Sessions are process-local and lost on restart. No database or conversation persistence exists.                                                                                                                                                                                             | Session tests verify restart loss. Do not add persistence before the storage, retention, and privacy decisions are reviewed.                                                             |

## Failure-path assessment

- Invalid input is rejected at the API boundary with a normalized error and no prompt echoed in the response.
- Missing, unknown, expired, and revoked bearer credentials are rejected before protected route behavior.
- Disallowed browser origins and CORS preflights fail closed before API body processing. A non-browser local process can forge an `Origin` header, so loopback and trusted-OS-account assumptions remain important.
- Unexpected application exceptions return a generic `500` envelope with the request ID and no exception text. A stable, content-free diagnostic sink for investigating such failures is not yet defined.
- The current inference-unavailable result has no external dispatch ambiguity. Timeout, cancellation, partial-stream, and provider retry behavior remain unverified because inference is not implemented.

## Threat and trust-boundary assessment

| Threat source or event                            | Target and impact                                   | Current control                                                                                                  | Residual limitation                                                                                                                             |
| ------------------------------------------------- | --------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- |
| Hostile website submits browser requests          | Local session or response routes                    | Exact configured-origin checks, restricted CORS, and bearer sessions on protected routes.                        | Browser-origin checks do not constrain non-browser local processes. Reassess browser-to-loopback protections before shipping a browser client.  |
| Oversized declared or streamed request body       | API memory and request parsing                      | 128 KiB request-body cap rejects oversized declared lengths and counts streamed bytes before downstream parsing. | Concurrent requests can each consume up to the cap. Review concurrency/load limits before inference or remote exposure.                         |
| Missing, copied, expired, or revoked bearer token | Session-bound API operations                        | High-entropy tokens, SHA-256 digest storage, expiry, revocation, origin checks, and normalized 401 responses.    | Token lifecycle is process-local and does not isolate another trusted same-account process. Browser token storage has not yet been implemented. |
| Prompt or credential appears in errors or logs    | Local diagnostic channels                           | Fixed normalized errors and an allowlisted structured request logger. Uvicorn access logging is disabled.        | Future inference libraries, host diagnostics, and crash reporting require separate inspection.                                                  |
| Malformed or unsupported request fields           | API validation and downstream services              | Strict Pydantic schema, prompt field bounds, request-body cap, and validation before service dispatch.           | No inference adapter exists, so downstream model input/output handling is not tested.                                                           |
| Local runtime or hosted provider is unavailable   | Request lifecycle and possible duplicate processing | Current service fails closed before dispatch. Generic failure behavior is documented.                            | Runtime timeouts, cancellation, ambiguous dispatch, retries, and provider retention remain unverified until a runtime is selected.              |
| Remote network access is enabled unintentionally  | Session exposure and external attack surface        | Development settings validate loopback hosts and the runner binds to configured local host.                      | No remote authentication, deployment ingress, CSRF design, rate limiting, or remote threat review is approved.                                  |

This review covers the current implementation boundary. Reopen it when the API gains inference, persistent storage, real personal content, account integrations, broader host access, or remote deployment.

## Follow-up gates

1. Select a local inference runtime and verify bounded execution time, cancellation, partial-output handling, and explicit retry behavior with synthetic prompts.
2. Review provider error/logging behavior and data retention before any hosted route is enabled.
3. Reopen authentication, CSRF, rate limiting, and network threat review before remote exposure or multi-user access.
4. Review provisional session timeout values and run security/dependency scans before release hardening.

## Assessment

The tested local foundation fails closed for current protected routes and keeps request handling content out of its explicit structured logs. Total API request bodies are capped at 128 KiB. No inference or external action is available. Unverified future runtime/provider behavior remains a release gate. This review does not claim protection from other processes under the trusted operating-system account.

## Related evidence

- [`PHASE4_SCOPE_REVIEW.md`](PHASE4_SCOPE_REVIEW.md)
- [`PHASE3_SECURITY_REVIEW.md`](PHASE3_SECURITY_REVIEW.md)
- [`FAILURE_RECOVERY.md`](FAILURE_RECOVERY.md)
- [`SECURITY.md`](SECURITY.md)
