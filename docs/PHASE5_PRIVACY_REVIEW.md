# Phase 5 Assistant Intelligence Privacy Review

## Scope and status

This review covers the current Phase 5 local inference groundwork and the Phase 4 database and rate-limit foundations. It uses synthetic prompts and does not authorize real personal-content processing. No hosted provider, integration, remote API, persistent conversation history, or personal-memory table is configured.

## Data inventory and handling

| Data                          | Current handling                                                                                                                                                                                                                        | Privacy boundary and open concern                                                                                                                                                                                                                                                             |
| ----------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Prompt and generated response | Authenticated response routes validate the current prompt and, when explicitly enabled, send it with bounded process-local conversation context to the configured local Ollama endpoint. The complete answer is returned to the caller. | Prompt, context, and response are transient in the API process. The endpoint is restricted to loopback by settings. Local Ollama logs, crash reports, and runtime behavior have not had a full privacy review.                                                                                |
| Active conversation turns     | Authenticated conversation routes retain up to 12 complete user/assistant exchanges in API process memory, bound to the creating application session. Inference context is capped at 16,384 content characters.                         | State expires after 30 minutes idle or at owner-session absolute expiry, is cleared on reset/logout, and disappears on restart. Oldest complete exchanges can be trimmed, with `context_truncated` returned. No conversation content is written to SQLite.                                    |
| Application session           | The bearer token is returned once. The API keeps only a token digest and session metadata in process memory.                                                                                                                            | No token or session record is written to SQLite. Sessions disappear on API restart.                                                                                                                                                                                                           |
| SQLite database               | SQLAlchemy and aiosqlite provide local connection lifecycle. Alembic has an empty initial migration that creates only `alembic_version`.                                                                                                | No conversation, prompt, response, account, or personal-data tables exist. The default local database file is ignored by Git. Future tables require an approved purpose, retention, export/deletion, backup, and protection plan.                                                             |
| Rate-limit state              | The API stores recent request timestamps in process memory, keyed by client address, for the configured window.                                                                                                                         | The configured default is 120 requests per 60 seconds. The client address is not added to structured logs. Current loopback use normally identifies the local address. State is lost on restart and is not shared across workers.                                                             |
| Operational logs and errors   | Logs contain allowlisted route, method, status, duration, timestamp, level, event, and request ID. Errors use fixed messages.                                                                                                           | Prompt and response content, bearer credentials, headers, query strings, and client addresses are excluded from the explicit API logger. Host-level logs and diagnostics remain outside this control.                                                                                         |
| Per-response model metrics    | Ollama may return input/output token counts and total model duration. The API returns these as optional metadata with the corresponding answer.                                                                                         | Metrics are not logged or persisted and contain no prompt/response text. They are local runtime-reported values, not billing estimates or browser-perceived latency.                                                                                                                          |
| Model files and configuration | Ollama and Qwen3 0.6B are local development/evaluation components. Inference is disabled by default and can be enabled in ignored local configuration.                                                                                  | Local digest, ACL, executable signature, cloud-off startup log, and small model license review passed. Backup/provenance and actual deletion remain unverified. Ollama update and removal behavior is documented, while runtime telemetry and personal-content protections still need review. |
| Repository and CI             | Source, dependency metadata, documentation, and synthetic tests are committed and processed by GitHub Actions.                                                                                                                          | Never place real prompts, credentials, local databases, model files, or private datasets in Git or CI output.                                                                                                                                                                                 |

## Assessment

- The current storage foundation does not create or use personal-data tables.
- The API can transmit a prompt to the explicitly configured local Ollama service when inference is enabled. No hosted route or silent fallback is available.
- Loopback binding limits network reachability, but does not isolate other processes running as the same operating-system account.
- A synthetic authenticated API request and loopback runtime test passed. A later process-scoped check blocked non-loopback IPv4/IPv6 for the Python base interpreter, Ollama, and its runner while a synthetic local response succeeded. Full-machine network disconnection and online/offline parity across all capabilities remain unverified.
- The current data boundary is suitable for synthetic development checks. Do not use real personal content until remaining model/runtime handling and pre-user-data security reviews are complete.
- P05-17's detailed local-model data map is in [`LOCAL_MODEL_DATA_HANDLING.md`](LOCAL_MODEL_DATA_HANDLING.md). It documents in-memory API conversation content, model files/runtime caches, application log boundaries, and operator responsibilities.
- P05-18's integration review is in [`P05_MODEL_INTEGRATION_REVIEW.md`](P05_MODEL_INTEGRATION_REVIEW.md). Its decision is NO-GO for real personal-content use until runtime cloud mode, model file handling, host/runtime diagnostics, and network-disabled operation are reviewed or verified.
- API configuration rejects explicit Ollama cloud model tags. This does not disable cloud features in an independently managed Ollama server. Before any personal-content test, disable Ollama cloud mode, restart and verify its log, and verify the selected model is present locally. The bounded synthetic offline route now passes, while product-wide parity remains open.

## Controls and evidence

- Bearer authorization and local-origin checks protect session-bound response requests.
- Request bodies are capped at 128 KiB. Provider selection is explicit, hosted routing is refused, and Ollama calls are bounded with no automatic retry.
- The configured Ollama model tag is validated against explicit cloud tags. `ARCHIE_INFERENCE_ENABLED` remains false by default. The application cannot independently verify the external runtime's cloud setting or host-level logging.
- Application sessions and limiter state remain in memory. No personal content is persisted.
- Conversation turns are process-local, session-bound, idle-expiring, and resettable. Trimming is explicit in the response. No browser client storage is implemented yet.
- Database baseline and migration tests confirm only the Alembic version table exists.
- The API suite has 155 passing tests after P05-17 configuration validation. Ruff, Pyright, and formatting checks pass.

## Required review triggers

1. Before real personal content, review model licensing, local runtime retention and telemetry, model file integrity, local access protections, and verified offline behavior.
2. Before adding any persistent data table, define purpose, data categories, retention, export/deletion, backup, encryption, and migration rollback behavior, then update the privacy review.
3. Before hosted inference, identify every field leaving the device, provider retention/training terms, region, deletion limits, credentials, costs, and explicit user route choice.
4. Before remote access or multiple API workers, reassess identity, origin/CSRF controls, distributed rate limiting, logging, monitoring, and incident response.
5. Before adding integrations, assess each provider’s scopes, transmitted data, retention, revocation, and read/write actions.

## Related records

- [`PHASE4_PRIVACY_REVIEW.md`](PHASE4_PRIVACY_REVIEW.md)
- [`PHASE4_SECURITY_RECOVERY_REVIEW.md`](PHASE4_SECURITY_RECOVERY_REVIEW.md)
- [`PHASE5_SCOPE_REVIEW.md`](PHASE5_SCOPE_REVIEW.md)
- [`LOCAL_INFERENCE_EVALUATION.md`](LOCAL_INFERENCE_EVALUATION.md)
- [`LOCAL_MODEL_DATA_HANDLING.md`](LOCAL_MODEL_DATA_HANDLING.md)
- [`DATA_LIFECYCLE.md`](DATA_LIFECYCLE.md)
