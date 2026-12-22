# Phase 4 Backend Privacy Review

## Scope

This review covers the current Phase 4 local API foundation, including process-local owner sessions, protected request validation, normalized errors, structured request logging, correlation IDs, and the unconfigured response service. It uses synthetic test data. No model, hosted provider, database, remote deployment, external account, or real conversation workflow is connected.

This review is valid for the current data boundary. Reopen it before introducing real conversation use, inference, persistent storage, provider transmission, integrations, remote access, or new diagnostics.

## Data inventory and handling

| Data                                | Current handling                                                                                                                                                                                                                                    | Privacy boundary                                                                                                                                                                                                      |
| ----------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Prompt and response request fields  | A request can be submitted to `POST /api/v1/responses`, within the 128 KiB total `/api/v1/` request-body cap, validated in process, and passed transiently to the application service. The current service discards it while returning unavailable. | No inference call, response generation, database write, or application-managed conversation history exists. Future runtime behavior remains a release gate.                                                           |
| Session bearer token                | Returned once by session creation. It is required for protected routes.                                                                                                                                                                             | The client-side storage design is documented as memory-only. The server retains only a SHA-256 digest. The current repository does not yet contain the browser client.                                                |
| Session metadata                    | Session ID, owner subject, issue time, last activity, and expiry are held in process memory.                                                                                                                                                        | No session database exists. Restart removes active sessions. Timeout values are provisional.                                                                                                                          |
| Request ID and operational metadata | UUIDv4 request ID, method, route template, status, duration, timestamp, level, and fixed event are logged for versioned API requests.                                                                                                               | The explicit logger excludes prompt/response bodies, bearer credentials, headers, query strings, raw unmatched paths, and client IP addresses. Host-level process diagnostics remain outside this application logger. |
| Errors                              | Fixed normalized messages and safe status codes are returned with the request ID.                                                                                                                                                                   | Prompt values and raw exception messages are not returned. A future provider adapter must map provider errors without exposing payloads or private content.                                                           |
| Origin and request headers          | The API checks configured local origins and CORS policy.                                                                                                                                                                                            | These values are used for access policy and are not included in the structured request log. Origin is not proof of operating-system identity.                                                                         |
| Repository and CI data              | Public source, documentation, synthetic tests, and dependency/build metadata are stored or processed by GitHub and CI.                                                                                                                              | Do not put personal conversation content, credentials, tokens, or private datasets in the repository, issues, or CI output.                                                                                           |

## Current assessment

- The current server has no application-managed persistent personal memory or conversation store.
- A prompt submitted to the API is still present transiently in the request process. The current unconfigured service does not forward or retain it after the call.
- The service is intended to bind only to a loopback host. Local HTTP traffic and another process under the same operating-system account are not isolated by the application.
- Structured logs are allowlisted, and normalized errors are content-free by design. This does not establish privacy properties for future runtime libraries, operating-system crash reports, browser tooling, or infrastructure diagnostics.
- No external provider or account receives request content because no provider or integration is configured.
- No release or online/offline privacy-parity claim is made. The browser client, inference route, runtime, and provider data handling have not been reviewed here.

## Controls and verification evidence

Authorization, session, response-route, error, request-ID, and safe-logging tests cover the implemented local boundary. The full API suite has 83 passing tests. The implementation evidence and review limitations are also recorded in [`PHASE4_SECURITY_RECOVERY_REVIEW.md`](PHASE4_SECURITY_RECOVERY_REVIEW.md).

## Required review triggers

1. Before enabling inference, confirm prompt handling, memory lifetime, error redaction, and logging behavior with synthetic content, preserving the total request-body limit.
2. Before selecting a hosted provider, document what request fields leave the device, provider retention/training terms, region, deletion limits, credentials, cost visibility, and explicit user route choice.
3. Before selecting a local runtime, review model downloads, licensing, local files, telemetry, hardware diagnostics, and deletion/update behavior.
4. Before adding persistence, define data categories, purpose, retention, export/deletion, encryption, backup, and recovery behavior.
5. Before remote deployment or account integrations, repeat the privacy and security review for identity, access, transport, consent, service scopes, and operational logs.

## Decision

The current synthetic-data, local-only API foundation has no known application-managed conversation persistence or configured external disclosure path. Its limited request and session data flows are documented. This is a scoped design and implementation review, not approval to process real conversation data, enable a model, select a provider, persist personal data, or expose the API remotely.
