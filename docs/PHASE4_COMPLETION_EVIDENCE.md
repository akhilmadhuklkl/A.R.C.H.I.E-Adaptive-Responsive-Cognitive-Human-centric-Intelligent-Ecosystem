# Phase 4 Checkpoint Evidence and Lessons

## Status

This is the Phase 4 completion record for the current local-only/no-personal-persistence boundary. All 26 tracker tasks are complete. P04-12 provides the SQLite connection foundation, P04-13 provides an empty Alembic migration baseline, and P04-15 rate-limits current versioned API routes. No conversation or personal-data tables are defined. Network-disabled operation, cancellation, persistent memory, remote access, and full online/offline parity remain separate open capabilities or verification items.

## Completed foundation scope

- FastAPI application startup, loopback settings, health/readiness routes, and `/api/v1/status`.
- Process-local local-owner sessions with bearer-token digest storage, expiry, inspection, revocation, and origin checks.
- Protected response-request validation and a configurable local Ollama adapter. Inference remains disabled by default. The adapter provides bounded non-streaming calls, explicit hosted-route refusal, safe error mapping, and no automatic retry.
- Normalized API errors and one request ID carried through relevant response headers, error envelopes, and content-free structured request logs.
- A 128 KiB `/api/v1/` request-body cap that checks declared sizes and counts streamed chunks before downstream parsing.
- Local SQLite engine lifecycle and Alembic migration management. The baseline migration creates no personal-data tables.
- A process-local sliding-window request limit on versioned API routes with normalized 429 responses and `Retry-After` headers.
- Local API authentication, current-boundary privacy, security/threat, backend acceptance, implementation-note, and recovery reviews.

## Verification evidence

- The full API suite passes with **116 tests**, including database lifecycle, empty migration, rate-limit, and loopback HTTP integration tests.
- Ruff lint/format, Pyright, warnings-as-errors pytest, and `uv lock --check` pass. A live authenticated API request returned HTTP 200 using Qwen3 0.6B and synthetic input. The model was stopped after verification.
- An authenticated synthetic request through `offline_local` returned HTTP 200 from the installed Qwen3 0.6B model. The physical network-off test remains open because Windows denied disabling the Wi-Fi adapter with “Access is denied,” and the adapter was confirmed still up.
- Ruff lint and format checks passed, Pyright passed, and changed Markdown passed Prettier checks.
- The tracker workbook ZIP and visible Overview/Progress Report rollups were verified after updates.
- GitHub Actions `Web lint and build` and `Automated code checks` passed for integration commit `da98caa`.
- Node.js 26.15.1 is installed and available. The managed `pnpm` wrapper invokes a separate Node.js 24 runtime and prints an engine warning. The pinned pnpm 11.25.0 CLI runs cleanly when invoked with the Node.js 26.15.1 binary. GitHub workflows also use the pinned runtime.

## Lessons and boundaries

- Keep route, schema, middleware, and application-service responsibilities explicit. Avoid adding database or model adapters to route handlers.
- Validate both declared and streamed request bodies. Test the exact allowed boundary as well as oversized input.
- Keep local browser-origin checks, authentication, and loopback binding as separate safeguards. They do not isolate same-account local processes.
- Keep logs and error responses allowlisted and content-free. Recheck host diagnostics and third-party runtime logging before real personal content is used.
- Treat an unavailable service as an honest failure. Do not claim full assistant capability or online/offline parity while network-disabled and broader capability checks remain pending.
- Reopen privacy and security reviews when real content, inference, persistent storage, integrations, remote access, or broader identity support changes the data boundary.

## Remaining Phase 4 gates

| Tasks                                                       | Dependency before implementation                                                                                                               | Current status                                                                                                                                           |
| ----------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- |
| P04-12 database connection management and P04-13 migrations | Current v0.1 excludes app-managed persistent personal memory. Reopen only after a persistence need and retention/deletion policy are approved. | Deferred beyond current v0.1 scope.                                                                                                                      |
| P04-15 exposed-endpoint rate limiting                       | Current API is loopback-only. Reopen before any remote exposure.                                                                               | Deferred beyond current local-only scope.                                                                                                                |
| P04-16 timeout and retry defaults                           | Implement and test bounded dispatch behavior and failure mapping against selected local runtime.                                               | Complete. Synthetic failure tests and an authenticated live Qwen3 0.6B API request passed. Network-disabled verification remains a broader parity check. |

All Phase 4 tracker tasks are complete within the current local-only/no-personal-persistence boundary. This does not approve real personal-content processing, account connections, remote deployment, paid provider use, or release readiness. The local route and synthetic loopback tests pass. Physical network-disabled verification remains open because Windows denied disabling the Wi-Fi adapter. Preliminary Ollama/Qwen3 local evidence is in `LOCAL_INFERENCE_EVALUATION.md`. Reopen privacy, security, acceptance, and recovery checks before adding real personal data or changing the data/deployment boundary.

## Related records

- [`PHASE4_SCOPE_REVIEW.md`](PHASE4_SCOPE_REVIEW.md)
- [`PHASE4_ACCEPTANCE_CRITERIA.md`](PHASE4_ACCEPTANCE_CRITERIA.md)
- [`PHASE4_SECURITY_RECOVERY_REVIEW.md`](PHASE4_SECURITY_RECOVERY_REVIEW.md)
- [`PHASE4_PRIVACY_REVIEW.md`](PHASE4_PRIVACY_REVIEW.md)
- [`PROGRESS.md`](PROGRESS.md)
