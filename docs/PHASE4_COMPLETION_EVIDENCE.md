# Phase 4 Checkpoint Evidence and Lessons

## Status

This is an interim checkpoint for the current local API foundation. **Phase 4 remains in progress.** The checkpoint records completed work and verified evidence without claiming that inference, persistence, remote access, or full online/offline parity is implemented.

## Completed foundation scope

- FastAPI application startup, loopback settings, health/readiness routes, and `/api/v1/status`.
- Process-local local-owner sessions with bearer-token digest storage, expiry, inspection, revocation, and origin checks.
- Protected response-request schema validation and a response application-service boundary that fails closed while inference is unconfigured.
- Normalized API errors and one request ID carried through relevant response headers, error envelopes, and content-free structured request logs.
- A 128 KiB `/api/v1/` request-body cap that checks declared sizes and counts streamed chunks before downstream parsing.
- Local API authentication, current-boundary privacy, security/threat, backend acceptance, implementation-note, and recovery reviews.

## Verification evidence

- The full API suite passed with **83 tests**, including session lifecycle, authorization, request-body limits, request IDs, errors, logging, route validation, and service-boundary behavior.
- Ruff lint and format checks passed, Pyright passed, and changed Markdown passed Prettier checks.
- The tracker workbook ZIP and visible Overview/Progress Report rollups were verified after updates.
- GitHub Actions `Web lint and build` and `Automated code checks` passed for the latest pushed P04-C07 checkpoint commit `e3d941a`.
- The local pnpm launcher still warns that it reports Node.js 24.22.3 while the project pins Node.js 26.15.1. The relevant GitHub workflows use the pinned project runtime and passed.

## Lessons and boundaries

- Keep route, schema, middleware, and application-service responsibilities explicit. Avoid adding database or model adapters to route handlers.
- Validate both declared and streamed request bodies. Test the exact allowed boundary as well as oversized input.
- Keep local browser-origin checks, authentication, and loopback binding as separate safeguards. They do not isolate same-account local processes.
- Keep logs and error responses allowlisted and content-free. Recheck host diagnostics and third-party runtime logging before inference is enabled.
- Treat an unavailable service as an honest failure. Do not claim assistant capability or online/offline parity while no inference runtime is configured.
- Reopen privacy and security reviews when real content, inference, persistent storage, integrations, remote access, or broader identity support changes the data boundary.

## Remaining Phase 4 gates

| Tasks                                                       | Dependency before implementation                                                                                     | Current status                        |
| ----------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------- | ------------------------------------- |
| P04-12 database connection management and P04-13 migrations | Select a concrete persistence need, database, and retention/deletion policy.                                         | Deferred.                             |
| P04-15 exposed-endpoint rate limiting                       | Select a remotely reachable deployment and its access-control boundary.                                              | Deferred while the API is local-only. |
| P04-16 timeout and retry defaults                           | Select an inference service so timeout, cancellation, and ambiguous-dispatch behavior can be implemented and tested. | Staged until runtime selection.       |

The current checkpoint does not approve paid provider use, real personal-content processing, database storage, account connections, remote deployment, or release readiness. Reopen the affected acceptance, privacy, security, and recovery checks when their prerequisites are selected.

## Related records

- [`PHASE4_SCOPE_REVIEW.md`](PHASE4_SCOPE_REVIEW.md)
- [`PHASE4_ACCEPTANCE_CRITERIA.md`](PHASE4_ACCEPTANCE_CRITERIA.md)
- [`PHASE4_SECURITY_RECOVERY_REVIEW.md`](PHASE4_SECURITY_RECOVERY_REVIEW.md)
- [`PHASE4_PRIVACY_REVIEW.md`](PHASE4_PRIVACY_REVIEW.md)
- [`PROGRESS.md`](PROGRESS.md)
