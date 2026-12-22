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
- GitHub Actions `Web lint and build` and `Automated code checks` passed for checkpoint commit `78b0d40`.
- Node.js 26.15.1 is installed and available. The managed `pnpm` wrapper invokes a separate Node.js 24 runtime and prints an engine warning. The pinned pnpm 11.25.0 CLI runs cleanly when invoked with the Node.js 26.15.1 binary. GitHub workflows also use the pinned runtime.

## Lessons and boundaries

- Keep route, schema, middleware, and application-service responsibilities explicit. Avoid adding database or model adapters to route handlers.
- Validate both declared and streamed request bodies. Test the exact allowed boundary as well as oversized input.
- Keep local browser-origin checks, authentication, and loopback binding as separate safeguards. They do not isolate same-account local processes.
- Keep logs and error responses allowlisted and content-free. Recheck host diagnostics and third-party runtime logging before inference is enabled.
- Treat an unavailable service as an honest failure. Do not claim assistant capability or online/offline parity while no inference runtime is configured.
- Reopen privacy and security reviews when real content, inference, persistent storage, integrations, remote access, or broader identity support changes the data boundary.

## Remaining Phase 4 gates

| Tasks                                                       | Dependency before implementation                                                                                                                           | Current status                            |
| ----------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------- |
| P04-12 database connection management and P04-13 migrations | Current v0.1 excludes app-managed persistent personal memory. Reopen only after a persistence need and retention/deletion policy are approved.             | Deferred beyond current v0.1 scope.       |
| P04-15 exposed-endpoint rate limiting                       | Current API is loopback-only. Reopen before any remote exposure.                                                                                           | Deferred beyond current local-only scope. |
| P04-16 timeout and retry defaults                           | Approve an inference runtime and evaluate a local model so bounded execution, cancellation, and ambiguous-dispatch behavior can be implemented and tested. | Remaining runtime implementation gate.    |

The current checkpoint does not approve paid provider use, real personal-content processing, database storage, account connections, remote deployment, or release readiness. Phase 4 work on the current local-only/no-persistence boundary is not blocked by P04-12, P04-13, or P04-15. P04-16 remains open for implementing and verifying safe timeout/retry behavior around an approved runtime. Preliminary Ollama/Qwen3 local smoke results are in `LOCAL_INFERENCE_EVALUATION.md`. The model is not integrated into the API, and network-disabled/offline verification remains pending. Repository-wide documentation formatting and automated secret/dependency scanning remain release-pipeline follow-ups. Reopen the affected acceptance, privacy, security, and recovery checks when inference or any excluded data/deployment boundary is selected.

## Related records

- [`PHASE4_SCOPE_REVIEW.md`](PHASE4_SCOPE_REVIEW.md)
- [`PHASE4_ACCEPTANCE_CRITERIA.md`](PHASE4_ACCEPTANCE_CRITERIA.md)
- [`PHASE4_SECURITY_RECOVERY_REVIEW.md`](PHASE4_SECURITY_RECOVERY_REVIEW.md)
- [`PHASE4_PRIVACY_REVIEW.md`](PHASE4_PRIVACY_REVIEW.md)
- [`PROGRESS.md`](PROGRESS.md)
