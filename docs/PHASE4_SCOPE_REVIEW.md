# Phase 4 Core Backend Scope and Dependency Review

## Assessment

**P04-14 and P04-16 are complete.** The API adapter is opt-in, loopback-only, bounded, and has no automatic retries or hosted fallback. A live authenticated synthetic API request passed. Network-disabled operation remains a separate offline-parity verification. Other Phase 4 foundation tasks and current-boundary reviews remain complete. Remote authentication, database work, personal data handling, account access, and deployment remain outside the confirmed scope.

## Current evidence

| Area                           | Current result                                                                                                                                                                                                                      | Boundary or follow-up                                                                                                                                                    |
| ------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Repository and CI              | Main branch is synchronized with GitHub. Both workflows passed for integration commit `da98caa`.                                                                                                                                    | Continue checking workflow results after each push.                                                                                                                      |
| P04-01 application entry point | FastAPI app and process-only `/health` route exist. Route and OpenAPI tests pass.                                                                                                                                                   | Live loopback verification passed on an isolated temporary port. `/health` returned `{"status":"ok"}` and `/ready` returned the expected API-process readiness response. |
| P04-02 configuration           | Pydantic Settings loads process variables and the ignored API `.env` file, validates non-secret development settings, and is pinned in the lockfile.                                                                                | Validated `web_origins` are applied to CORS and exact browser-origin checks. No secrets, providers, or deployment settings are defined.                                  |
| Automated source checks        | 111 API tests, Ruff lint/format, Pyright, `uv lock --check`, and changed-document formatting pass locally. Both GitHub workflows pass for `da98caa`. Live authenticated Qwen3 0.6B response returned HTTP 200 with synthetic input. | The test client uses Starlette-recommended httpx2. Network-disabled parity verification remains open.                                                                    |
| Local toolchain                | The project pins Node.js 26.15.1. Directly invoking that installed Node reports the expected version. The managed `pnpm` wrapper invokes a separate Node.js 24 runtime and prints an engine warning.                                | The pinned pnpm 11.25.0 CLI runs under Node.js 26.15.1 when invoked directly. GitHub Actions uses the pinned setup and passes.                                           |

## Task dependencies

| Work                                 | Can proceed now? | Dependency or boundary                                                                                                                                                                                                                                                                                  |
| ------------------------------------ | ---------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| P04-03 health and readiness          | Complete         | `/health` remains process liveness, `/ready` reports API-process readiness, and in-process route/OpenAPI tests pass. Live external loopback access was verified on an isolated temporary port.                                                                                                          |
| P04-07 API versioning and routing    | Complete         | `GET /api/v1/status` is registered through a versioned router and reports API-process readiness only. Tests cover response and OpenAPI path, and a live loopback request returned the expected response.                                                                                                |
| P04-04 identity model                | Complete         | Model the single local owner without accounts, remote identity, or persistent personal records.                                                                                                                                                                                                         |
| P04-05 session lifecycle             | Complete         | Process-local store issues random bearer tokens, stores only SHA-256 digests, and supports idle/absolute expiry and revocation. Timeout defaults remain provisional.                                                                                                                                    |
| P04-06 authorization/origin          | Complete         | Session-bound routes require an active bearer session. Session and state-changing API requests require an exact configured browser origin. CORS allows configured origins, Authorization and Content-Type, and no credentials.                                                                          |
| P04-08 request validation            | Complete         | `POST /api/v1/responses` requires an active bearer session and applies the Pydantic request schema. Tests cover accepted/rejected input, prompt-content redaction, and OpenAPI auth/schema metadata. Default inference remains disabled and returns 503.                                                |
| P04-09 normalized error responses    | Complete         | Validation, HTTP, origin, CORS preflight, and unexpected failures use a safe JSON envelope with code, message, retryability, and request ID in the body and response header. Authentication and retry headers are preserved. No prompt or exception details are returned.                               |
| P04-10 structured logging            | Complete         | Versioned API request logs use JSON and an allowlist for method, route template, status, duration, timestamp, level, and event. Raw paths, prompt/response content, tokens, headers, query strings, IPs, and arbitrary messages are excluded. Uvicorn access logs are disabled. Tests verify redaction. |
| P04-11 correlation IDs               | Complete         | A validated or generated UUIDv4 is shared in the response header, normalized error body, and structured log. Invalid client IDs are replaced. CORS allows and exposes the ID header.                                                                                                                    |
| P04-14 repository/service boundaries | Complete         | Added and tested the response service boundary with clear route, schema, and service ownership. P04-16 subsequently added a bounded local Ollama adapter behind that boundary.                                                                                                                          |

| P04-10 redacted logging and P04-11 correlation IDs | Yes | Keep logs content-free and avoid credentials, prompts, response bodies, and full settings. |
| P04-14 repository/service boundaries | Complete | Added and tested the response service boundary with clear route, schema, and service ownership. P04-16 added the opt-in local Ollama adapter behind that boundary. |
| P04-18 security and recovery review | Complete | Reviewed local API controls and failure paths in `PHASE4_SECURITY_RECOVERY_REVIEW.md`, then updated the review for the local Ollama adapter. Network-disabled operation remains unverified. |
| P04-C03 privacy review | Complete | Inventoried current request, session, error, logging, and repository data handling in `PHASE4_PRIVACY_REVIEW.md`. Reopen when real content, inference, persistence, integrations, or remote access are introduced. |
| P04-C05 backend acceptance checks | Complete | Defined measurable local API checks and deferred runtime/deployment release criteria in `PHASE4_ACCEPTANCE_CRITERIA.md`. Live local inference passed. Network-disabled parity remains unverified. |
| P04-C04 backend security review | Complete | Reviewed threats to the current local API boundary in `PHASE4_SECURITY_RECOVERY_REVIEW.md`. Reopen for inference, persistence, real content, integrations, or remote exposure. |
| P04-C06 implementation notes and references | Complete | Updated API ownership, body-limit and middleware notes, and local setup instructions. Added official FastAPI and Starlette middleware/CORS references, checked 2026-12-22. |
| P04-C07 failure and recovery review | Complete | Added an API outcome and safe-recovery matrix to `PHASE4_SECURITY_RECOVERY_REVIEW.md`. Timeout and no-retry behavior are tested. Cancellation and partial streaming remain unimplemented. |
| P04-C08 checkpoint evidence | Complete | Recorded completed work, local and CI evidence, lessons, and remaining task gates in `PHASE4_COMPLETION_EVIDENCE.md`. Three tasks remain deferred beyond the current v0.1 boundary. |
| P04-17 API authentication behavior | Complete | Documented local bearer-session and exact-origin behavior against implemented routes and tests. Remote authentication remains deferred until remote access is selected. |
| P04-12 database management and P04-13 migrations | Defer | No database is selected, and v0.1 excludes app-managed persistent personal memory. Agree on a concrete data need, retention boundary, and storage design first. |
| P04-15 exposed-endpoint rate limiting | Defer remote controls | The API is intentionally loopback-only. Select deployment and access controls before claiming protection for a remotely exposed service. |
| P04-16 timeout/retry defaults | Complete | Ollama calls use bounded timeouts and output, map unavailable/timeout/failure outcomes, and never automatically retry. Synthetic failure tests and a live authenticated request passed. Network-disabled parity remains separate. |

## Follow-up classification

These items are recorded so they remain visible. They do not block local, synthetic-data backend foundation work.

- Add root README and `docs/**/*.md` formatting to automated CI after checking existing formatting differences in a focused task. Changed Markdown files are currently checked locally.
- Consider automated secret scanning and dependency-vulnerability review before adding sensitive configuration or treating CI as a release pipeline.
- The Starlette/httpx test-client warning was resolved by moving the test dependency to httpx2 and regenerating the locked dependency graph.
- Live local HTTP smoke check completed successfully on an isolated temporary port. Both `/health` and `/ready` returned the expected responses.
- Reconcile the managed local `pnpm` launcher’s reported Node version before relying on local frontend build or type-check results. GitHub CI passes with the pinned project runtime.

## Related records

- [`PHASE_GATES.md`](PHASE_GATES.md)
- [`PHASE2_ACCEPTANCE_CRITERIA.md`](PHASE2_ACCEPTANCE_CRITERIA.md)
- [`PHASE3_COMPLETION_EVIDENCE.md`](PHASE3_COMPLETION_EVIDENCE.md)
- [`DECISIONS.md`](DECISIONS.md)
- [`PROGRESS.md`](PROGRESS.md)
