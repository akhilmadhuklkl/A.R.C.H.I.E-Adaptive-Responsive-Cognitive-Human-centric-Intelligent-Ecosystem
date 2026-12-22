# Phase 4 Core Backend Scope and Dependency Review

## Assessment

**Phase 4 may continue with P04-08.** Phase 3 initialization is complete, and P04-01, P04-02, P04-03, and P04-07 are implemented and recorded in the tracker. No Phase 4 task is marked blocked. This review confirms task-specific gates and does not grant permission for provider use, personal data handling, account access, database storage, or remote deployment.

## Current evidence

| Area                           | Current result                                                                                                                                                                              | Boundary or follow-up                                                                                                                                                    |
| ------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Repository and CI              | Main branch is synchronized with GitHub. Both workflows passed for the P04-03 implementation commit. The current P04-07 change will be checked after push.                                  | Continue checking workflow results after each push.                                                                                                                      |
| P04-01 application entry point | FastAPI app and process-only `/health` route exist. Route and OpenAPI tests pass.                                                                                                           | Live loopback verification passed on an isolated temporary port. `/health` returned `{"status":"ok"}` and `/ready` returned the expected API-process readiness response. |
| P04-02 configuration           | Pydantic Settings loads process variables and the ignored API `.env` file, validates non-secret development settings, and is pinned in the lockfile.                                        | Validated `web_origins` are not yet applied as CORS policy. No secrets, providers, or deployment settings are defined.                                                   |
| Automated source checks        | 24 API tests, Ruff lint/format, Pyright, and lockfile validation pass locally. GitHub checks pass.                                                                                          | The Starlette/httpx test-client deprecation warning is non-blocking and should be revisited during the next test dependency update.                                      |
| Local toolchain                | The project pins Node.js 26.15.1. Directly invoking that installed Node reports the expected version. The managed `pnpm` launcher still prints an engine warning reporting Node.js 24.22.3. | GitHub Actions uses the pinned setup and passes. Reconcile the local launcher before relying on local JavaScript build results.                                          |

## Task dependencies

| Work                                                                                       | Can proceed now?                            | Dependency or boundary                                                                                                                                                                                   |
| ------------------------------------------------------------------------------------------ | ------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| P04-03 health and readiness                                                                | Complete                                    | `/health` remains process liveness, `/ready` reports API-process readiness, and in-process route/OpenAPI tests pass. Live external loopback access was verified on an isolated temporary port.           |
| P04-07 API versioning and routing                                                          | Complete                                    | `GET /api/v1/status` is registered through a versioned router and reports API-process readiness only. Tests cover response and OpenAPI path, and a live loopback request returned the expected response. |
| P04-07 API versioning and routing                                                          | Yes                                         | Use the existing API conventions. Do not introduce inference or hosted routing.                                                                                                                          |
| P04-08 request validation and P04-09 error responses                                       | Yes                                         | Implement against the existing provider-neutral API contract with synthetic inputs.                                                                                                                      |
| P04-10 redacted logging and P04-11 correlation IDs                                         | Yes                                         | Keep logs content-free and avoid credentials, prompts, response bodies, and full settings.                                                                                                               |
| P04-14 repository/service boundaries                                                       | Yes                                         | Keep the initial API as one service boundary and avoid speculative abstractions.                                                                                                                         |
| P04-04 identity, P04-05 sessions, P04-06 authorization, and P04-17 authentication behavior | Needs owner decisions before implementation | No identity, local/remote sign-in, session, or deployment topology is selected. Decide the relevant local and remote behavior before persisting identity or allowing remote access.                      |
| P04-12 database management and P04-13 migrations                                           | Defer                                       | No database is selected, and v0.1 excludes app-managed persistent personal memory. Agree on a concrete data need, retention boundary, and storage design first.                                          |
| P04-15 exposed-endpoint rate limiting                                                      | Defer remote controls                       | The API is intentionally loopback-only. Select deployment and access controls before claiming protection for a remotely exposed service.                                                                 |
| P04-16 timeout/retry defaults and P04-18 security/recovery review                          | Stage with route/runtime work               | Generic boundaries can be documented now, while provider-specific behavior and complete runtime tests depend on later implementation.                                                                    |
| P04-C03 privacy and P04-C04 security reviews                                               | Reopen as data boundaries change            | Revisit before real conversation content, credentials, persistence, providers, integrations, or remote exposure are introduced.                                                                          |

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
