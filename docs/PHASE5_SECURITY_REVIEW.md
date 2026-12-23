# Phase 5 Assistant Intelligence Security and Trust Review

## Scope

This review covers the current local-only API, ephemeral conversation routes/store, opt-in Ollama adapter, SQLite connection foundation, empty Alembic baseline, and in-memory request limiter. It uses synthetic requests. It does not approve hosted inference, remote access, integrations, persistent personal-data storage, or real personal-content use.

## Trust boundaries and controls

| Boundary                           | Current control                                                                                                                                                                                    | Remaining risk or gate                                                                                                                                                                                                               |
| ---------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Browser to API                     | Loopback bind, exact configured origin checks, CORS allowlist, bearer-session authorization, 128 KiB API body cap.                                                                                 | Another local process under the same OS account can reach loopback. Origin is not OS identity. No browser client is present yet.                                                                                                     |
| API to local model                 | Inference disabled by default. Explicit `offline_local` route, loopback-only Ollama URL validation, bounded timeout/output, redirect refusal, no hosted fallback, no automatic retry.              | A synthetic local chat passed with non-loopback egress blocked for base Python, Ollama, and its model runner. Their update, telemetry, file-integrity, and host handling still need review before real content.                      |
| API conversation state             | Random conversation ID is bound to the authenticated session. Context remains process-local, expires, is cleared on logout/reset, and rejects concurrent turns/reset while inference is in flight. | A same-account local process can still reach loopback. No persistent storage exists. Browser cancellation is not implemented, and an in-flight model request can finish after session revocation even though its state is discarded. |
| API to database                    | SQLite URL is restricted to local SQLite. Engine connection is checked and disposed with application lifespan. Alembic baseline is empty.                                                          | No personal data is stored. Future schema changes require separate data purpose, retention, export/deletion, backup, and migration rollback review.                                                                                  |
| API request limiting               | Process-local sliding window, 120 requests per 60 seconds per client address, normalized 429 with `Retry-After`.                                                                                   | State resets on restart, is not shared across workers, and the client address is not authenticated identity. Revisit before multi-worker or remote exposure.                                                                         |
| API logs and errors                | Allowlisted operational fields, request ID, fixed error messages, no prompt, response, bearer token, headers, query, or client address in explicit API logs.                                       | Host and runtime diagnostics are outside this application logger. Review any new logging or provider library.                                                                                                                        |
| Dependencies and migration scripts | Locked SQLAlchemy, aiosqlite, and Alembic dependencies. Migration code is versioned and tested against temporary SQLite.                                                                           | Re-run dependency and migration review on upgrades. Do not autogenerate and apply migrations without review.                                                                                                                         |

## Threat assessment

- Invalid, oversized, unauthenticated, or disallowed-origin requests are rejected before protected work.
- Local inference failures are normalized. The adapter does not silently send prompts to a hosted provider.
- Conversation IDs do not grant access by themselves. Every conversation operation requires the bearer session that created it. A foreign or expired ID returns normalized 404.
- The API accepts only the current prompt from the caller and assembles prior user/assistant turns from session-owned memory. It trims whole older turns at its provisional character budget and marks the response as truncated.
- A malicious local process running as the same trusted OS user is outside the isolation provided by loopback and remains a local threat.
- SQLite is local and currently stores no personal content. The ignored database file must remain excluded from Git and CI artifacts.
- The in-memory limiter provides basic abuse control for the current single-process local service. It is not a distributed or remote perimeter control.
- Synthetic tests and loopback checks pass. A later process-scoped test confirmed WFP block filters for base Python, Ollama, and `llama-server.exe`, denied a synthetic external probe, and completed local loopback inference. Whole-machine network disconnection and the full capability parity matrix remain untested. Host/runtime and model-file handling review remain open. No release-readiness or real-user-data approval is made.

## Evidence

The 147-test API suite passes, including conversation isolation, reset, session revocation, context trimming, inference failure recovery, provider rate-limit mapping, bounded retry metadata, authorization, body limit, API rate limit, database lifecycle, empty migration, safe logging, local inference adapter tests, optional usage metric parsing, and structural prompt-role separation. These checks do not prove model resistance to prompt injection. Ruff, Pyright, formatting, and lockfile checks pass. See `PHASE5_PRIVACY_REVIEW.md` and `PHASE4_SECURITY_RECOVERY_REVIEW.md` for related evidence.

## Reopen this review before

1. Adding persistent personal data, conversation history, or account tokens.
2. Enabling hosted inference, external integrations, remote API access, or multiple workers.
3. Enabling real personal-content processing before local model/runtime and offline behavior reviews are complete.
4. Changing authorization, request-size, logging, rate-limit, or migration behavior.
