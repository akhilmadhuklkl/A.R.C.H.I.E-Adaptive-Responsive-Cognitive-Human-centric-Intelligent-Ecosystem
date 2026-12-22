# Phase 4 Core Backend Scope and Dependency Review

## Assessment

**P04-09 is the next ready implementation task.** The owner has confirmed local-only, single-user v0.1 access. P04-01, P04-02, P04-03, P04-07, P04-C01, P04-C02, P04-04, P04-05, P04-06, and P04-08 are complete. P04-08 attaches the validated request schema to a protected response route. P04-09 depends on P04-08 and is now ready. A cross-phase tracker audit found that every completed task dependency resolves to a completed predecessor. Legacy “Phase entry review” entries are now explicit: P02-01 depends on P01-C08, P03-01 depends on P02-C08, and P04-01 depends on P03-C08. P01-01 is the root task and has no predecessor. P04-08 was returned to In Progress for route integration and is now complete. P04-09 is ready. This review does not grant permission for provider use, personal data handling, account access, database storage, or remote deployment.

## Current evidence

| Area                           | Current result                                                                                                                                                                                                                               | Boundary or follow-up                                                                                                                                                    |
| ------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Repository and CI              | Main branch is synchronized with GitHub. Both workflows passed for the P04-C02 decision commit. P04-06 authorization and origin controls will be checked after push.                                                                         | Continue checking workflow results after each push.                                                                                                                      |
| P04-01 application entry point | FastAPI app and process-only `/health` route exist. Route and OpenAPI tests pass.                                                                                                                                                            | Live loopback verification passed on an isolated temporary port. `/health` returned `{"status":"ok"}` and `/ready` returned the expected API-process readiness response. |
| P04-02 configuration           | Pydantic Settings loads process variables and the ignored API `.env` file, validates non-secret development settings, and is pinned in the lockfile.                                                                                         | Validated `web_origins` are applied to CORS and exact browser-origin checks. No secrets, providers, or deployment settings are defined.                                  |
| Automated source checks        | 54 API tests, Ruff lint/format, Pyright, and lockfile validation pass locally. Live session/origin smoke checks pass. P04-08 route tests verify validation, authorization, redaction, and OpenAPI. GitHub checks will be checked after push. | The Starlette/httpx test-client deprecation warning is non-blocking and should be revisited during the next test dependency update.                                      |
| Local toolchain                | The project pins Node.js 26.15.1. Directly invoking that installed Node reports the expected version. The managed `pnpm` launcher still prints an engine warning reporting Node.js 24.22.3.                                                  | GitHub Actions uses the pinned setup and passes. Reconcile the local launcher before relying on local JavaScript build results.                                          |

## Task dependencies

| Work                              | Can proceed now? | Dependency or boundary                                                                                                                                                                                                                                                                                               |
| --------------------------------- | ---------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| P04-03 health and readiness       | Complete         | `/health` remains process liveness, `/ready` reports API-process readiness, and in-process route/OpenAPI tests pass. Live external loopback access was verified on an isolated temporary port.                                                                                                                       |
| P04-07 API versioning and routing | Complete         | `GET /api/v1/status` is registered through a versioned router and reports API-process readiness only. Tests cover response and OpenAPI path, and a live loopback request returned the expected response.                                                                                                             |
| P04-04 identity model             | Complete         | Model the single local owner without accounts, remote identity, or persistent personal records.                                                                                                                                                                                                                      |
| P04-05 session lifecycle          | Complete         | Process-local store issues random bearer tokens, stores only SHA-256 digests, and supports idle/absolute expiry and revocation. Timeout defaults remain provisional.                                                                                                                                                 |
| P04-06 authorization/origin       | Complete         | Session-bound routes require an active bearer session. Session and state-changing API requests require an exact configured browser origin. CORS allows configured origins, Authorization and Content-Type, and no credentials.                                                                                       |
| P04-08 request validation         | Complete         | `POST /api/v1/responses` requires an active bearer session and applies the Pydantic request schema. Tests cover accepted validation reaching the route boundary, rejected input, prompt-content redaction, and OpenAPI auth/schema metadata. Valid requests receive a clear 503 because inference is not configured. |
| P04-09 normalized error responses | Ready            | P04-08 is complete. Replace current FastAPI error details with documented safe error envelopes and appropriate status mappings, without leaking prompt content, credentials, or internal diagnostics.                                                                                                                |

| P04-10 redacted logging and P04-11 correlation IDs | Yes | Keep logs content-free and avoid credentials, prompts, response bodies, and full settings. |
| P04-14 repository/service boundaries | Yes | Keep the initial API as one service boundary and avoid speculative abstractions. |
| P04-17 remote authentication behavior | Defer remote auth | The owner selected a local-only v0.1 API with no remote sign-in. Revisit remote identity and access control before any remotely reachable deployment. |
| P04-12 database management and P04-13 migrations | Defer | No database is selected, and v0.1 excludes app-managed persistent personal memory. Agree on a concrete data need, retention boundary, and storage design first. |
| P04-15 exposed-endpoint rate limiting | Defer remote controls | The API is intentionally loopback-only. Select deployment and access controls before claiming protection for a remotely exposed service. |
| P04-16 timeout/retry defaults and P04-18 security/recovery review | Stage with route/runtime work | Generic boundaries can be documented now, while provider-specific behavior and complete runtime tests depend on later implementation. |
| P04-C03 privacy and P04-C04 security reviews | Reopen as data boundaries change | Revisit before real conversation content, credentials, persistence, providers, integrations, or remote exposure are introduced. |

## Follow-up classification

These items are recorded so they remain visible. They do not block local, synthetic-data backend foundation work.

- Add root README and `docs/**/*.md` formatting to automated CI after checking existing formatting differences in a focused task. Changed Markdown files are currently checked locally.
- Consider automated secret scanning and dependency-vulnerability review before adding sensitive configuration or treating CI as a release pipeline.
- Revisit the Starlette/httpx test-client warning before upgrading those dependencies.
- Live local HTTP smoke check completed successfully on an isolated temporary port. Both `/health` and `/ready` returned the expected responses.
- Reconcile the managed local `pnpm` launcher’s reported Node version before relying on local frontend build or type-check results. GitHub CI passes with the pinned project runtime.

## Related records

- [`PHASE_GATES.md`](PHASE_GATES.md)
- [`PHASE2_ACCEPTANCE_CRITERIA.md`](PHASE2_ACCEPTANCE_CRITERIA.md)
- [`PHASE3_COMPLETION_EVIDENCE.md`](PHASE3_COMPLETION_EVIDENCE.md)
- [`DECISIONS.md`](DECISIONS.md)
- [`PROGRESS.md`](PROGRESS.md)
