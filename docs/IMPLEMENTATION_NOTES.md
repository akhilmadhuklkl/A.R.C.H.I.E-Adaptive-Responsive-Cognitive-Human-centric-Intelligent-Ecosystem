# Implementation Notes and References

## Status and scope

This document translates confirmed product and architecture decisions into implementation guidance for the first browser-based web client. It does not make a new provider, hosting, authentication, database, or model decision.

The initial product boundary is a text conversation using the active conversation context. The application has no persistent personal memory, service integrations, voice, external action tools, or agent orchestration in this scope. All six capability areas remain required in the overall product, and the owner requires online and offline operation. Full functionality parity has not yet been designed or demonstrated.

## Confirmed implementation baseline

- Build the first client as a browser-based web app with a distinctive, project-owned interface. Streamlit is excluded, and a native Windows client is not required for the initial release.
- Use Next.js App Router with React and TypeScript for the web client, and FastAPI with Python for the separate API boundary. Version pins and developer tooling are documented in [`STACK_DECISION.md`](STACK_DECISION.md) and [`DEPENDENCY_MANAGEMENT.md`](DEPENDENCY_MANAGEMENT.md).
- Keep the browser responsible for presentation, accessible interaction, and active-session UI. Keep trusted request validation, route enforcement, provider credentials, and future tool authorization inside the API or another explicitly reviewed trusted boundary.
- The API contract and normalized failures should follow [`API_CONVENTIONS.md`](API_CONVENTIONS.md). Do not add a second Next.js inference/API path that bypasses the FastAPI route, session, or approval policy.

## Implemented Phase 4 API foundation

- `services/api/src/archie_api/main.py` is the application composition point. It wires versioned routes, process-local sessions, the response service selected by inference settings, normalized error handling, and the request middleware stack.
- Versioned route handlers live in `services/api/src/archie_api/routes`. Pydantic request and response types live in `services/api/src/archie_api/schemas`. Application behavior belongs behind a service boundary in `services/api/src/archie_api/services` when a route has work to dispatch.
- The default response service intentionally returns unavailable because `ARCHIE_INFERENCE_ENABLED` defaults to false. When explicitly enabled in ignored local configuration, the current service supports one local Ollama request through the authenticated response route. It refuses hosted routing, does not fall back to a hosted provider, and does not automatically retry. Do not add provider SDK calls, database repositories, or remote access as incidental details of a route task.
- `/api/v1/` request bodies are capped at 128 KiB before downstream request parsing. The ASGI middleware checks declared lengths and counts streamed chunks, and the normalized `413` error carries the request ID. The prompt field also has a 16,384-character validation limit. Keep the two limits distinct.
- Conversation requests use a fixed 4,096-token Ollama context window, a 512-token output cap, and a conservative 3,072-byte UTF-8 input budget with room reserved for system instructions and message framing. Older complete turns are removed first. A current prompt that exceeds the available budget returns normalized HTTP 413. This byte-based bound is not exact Qwen3 tokenization and may discard extra history. Validate provider-reported prompt token counts with synthetic evaluation examples before changing these limits or claiming exact token budgeting.
- CORS permits configured local web origins, selected methods and headers, and exposes `X-Request-ID` without allowing credentials. Exact origin checks protect session and state-changing routes. They do not establish operating-system identity or isolate processes under the same account.
- Middleware that reads or wraps ASGI messages must preserve streamed-body semantics and request IDs. Test both over-limit streams and exact-limit replay. Follow the official [FastAPI middleware guidance](https://fastapi.tiangolo.com/advanced/middleware/) and [Starlette middleware guidance](https://www.starlette.io/middleware/) for the pinned versions.
- `uv run --locked pytest -W error::DeprecationWarning`, Ruff, Pyright, and focused Prettier checks validate the current foundation. The managed local `pnpm` launcher can report a Node engine mismatch, so record that warning and use CI results before making frontend tooling claims.

The current body cap, local-session behavior, service boundary, and release limitations are recorded in [`PHASE4_ACCEPTANCE_CRITERIA.md`](PHASE4_ACCEPTANCE_CRITERIA.md), [`PHASE4_SECURITY_RECOVERY_REVIEW.md`](PHASE4_SECURITY_RECOVERY_REVIEW.md), and [`PHASE4_PRIVACY_REVIEW.md`](PHASE4_PRIVACY_REVIEW.md).

## Phase 5 local inference foundation

- `ARCHIE_INFERENCE_ENABLED` is false by default. Enabling it selects `OllamaResponseService` at application startup. Readiness probes the configured loopback Ollama `/api/tags` endpoint with a short deadline and reports `available`, `model_unavailable`, or `unavailable`. This confirms a content-free service/model-list check, not model loading, generation success, or inference quality.
- The configured Ollama origin must be plain HTTP on `localhost`, `127.0.0.1`, or `::1`. The adapter posts to `/api/chat` with API-assembled prior user/assistant messages followed by the current user message, `stream=false`, thinking disabled, and the configured output-token cap. The default model is `qwen3:0.6b`, timeout is 60 seconds, and output cap is 512 tokens. These are development defaults, not production choices.
- A response request must have a valid bearer session and permitted local origin. Prompt content is limited to 16,384 characters, and all versioned API request bodies are limited to 128 KiB. The inference service makes one request, rejects redirects, and has no hosted fallback or automatic retry. HTTP/runtime failures are mapped to normalized API errors.
- The API conversation layer assembles bounded active-session history and passes it to the provider adapter as ordered user/assistant messages. The adapter does not persist prompts or responses or call tools. Conversation turns, sessions, and rate-limit state are process-local and disappear on restart. SQLite/Alembic remains without personal-content tables.
- The response contract may include optional local Ollama `input_tokens`, `output_tokens`, derived `total_tokens`, and `model_duration_ms` from provider-reported counts/duration. Missing or malformed provider values remain null. Metrics travel only with their response and are neither logged nor persisted. They do not measure browser time-to-first-token or estimate hosted billing.
- The API owns the versioned `0.1.0` system instruction in `archie_api.prompts`. It is sent as a distinct `system` message before API-owned prior turns and the current user message. The browser cannot submit or replace it. Increment the version and rerun instruction-following and boundary tests whenever its text changes. This is guidance to the model, not an enforcement boundary.
- User requests contain one prompt string only. Context messages are API-owned and validate to `user` or `assistant` roles, while the system role is constructed only by the service. Structural injection tests check that instruction-like prompt text remains user content. These tests do not establish reliable model resistance to prompt injection.
- P05-05 adds `POST /api/v1/conversations`, `POST /api/v1/conversations/{conversation_id}/responses`, and `DELETE /api/v1/conversations/{conversation_id}`. Each route requires the active bearer session and configured local origin. Conversation IDs are bound to the creating session. Logout clears that session's conversations, and reset is rejected while a response is in flight.
- P05-08 adds a browser Cancel response control. The web client aborts the response request, restores the unsent prompt to the composer, and reports that no answer was saved. The async API route watches for disconnect, abandons the incomplete conversation turn, and cancels the `httpx2` request to Ollama. A synthetic loopback HTTP test confirms the upstream socket closes. This does not verify whether Ollama stops model computation after disconnect, so the UI makes no such claim.
- Conversation context is limited to 12 completed exchanges in storage and 16,384 characters for prior context plus the current prompt. Oldest whole exchanges are trimmed first. The API returns a sticky `context_truncated` indicator. The character limit is a provisional resource guard, not model-token accounting. Context assembly and route tests must be repeated if limits or model/runtime change.
- Synthetic tests cover service configuration, route behavior, response validation, and a loopback Ollama-compatible HTTP exchange. A live synthetic request has also succeeded against Qwen3 0.6B. Physical network-disabled verification remains incomplete, so this evidence does not establish offline parity or justify using real personal content.
- Before real personal content or broader distribution, review the installed Ollama version, model license, runtime telemetry, model-file integrity and protection, resource limits, and deletion/update behavior. Reassess the trust boundary if the API becomes remote, multi-user, multi-worker, persistent, or gains tools.

Current Phase 5 security, privacy, and acceptance evidence is recorded in [`PHASE5_SECURITY_REVIEW.md`](PHASE5_SECURITY_REVIEW.md), [`PHASE5_PRIVACY_REVIEW.md`](PHASE5_PRIVACY_REVIEW.md), and [`PHASE5_ACCEPTANCE_CRITERIA.md`](PHASE5_ACCEPTANCE_CRITERIA.md).

## Client and rendering guidance

Next.js App Router layouts and pages are Server Components by default. Use Client Components only where interaction, browser APIs, or client state require them. Treat the server/client boundary as a security and data-flow boundary. Never import provider credentials or trusted policy into browser-delivered modules. Verify that generated client assets contain no secrets.

The selected first client is a browser app. PWA installability is optional future enhancement and remains undecided. A manifest or install prompt does not provide offline inference or prove feature parity.

## Offline, cache, and local-service guidance

- Separate offline UI availability from offline assistant capability. Cached HTML, JavaScript, CSS, icons, and other allow-listed static assets can make interface resources available offline, but model inference and each product capability need their own local design and tests.
- If a service worker is later introduced, allow-list static assets and version caches deliberately. Do not cache prompts, responses, provider credentials, session identifiers, or authenticated API responses. Test cache contents, update behavior, eviction, reset, and restart handling.
- Browser storage APIs are persistence surfaces even when used for convenience. Do not put conversation content in local storage, IndexedDB, Cache Storage, or service-worker queues unless a later reviewed design explicitly authorizes and specifies retention and deletion.
- Before exposing local inference through a loopback API, select and test host/origin validation, restrictive CORS, request authentication or equivalent protection, safe interface binding, and malicious-origin behavior. Loopback is not a security boundary by itself.
- Do not silently switch from local to hosted inference when the local route fails. Preserve the explicit route choice described in [`REQUEST_ROUTING.md`](REQUEST_ROUTING.md).

## API, session, and failure guidance

- Keep active context bounded to one authorized session and clear app-managed context on reset/end. Do not add a database or persistent conversation memory to the initial scope.
- Use request identifiers and operational status/timing metadata where useful. Do not include prompt, response, credentials, or unnecessary personal data in logs, traces, error pages, or analytics.
- Report timeouts, unavailable routes, cancellation, and partial streams as incomplete/failure states. Keep retries on the original route unless the owner explicitly chooses a different route.
- Follow [`CONVERSATION_CONTEXT.md`](CONVERSATION_CONTEXT.md), [`MEMORY_BOUNDARIES.md`](MEMORY_BOUNDARIES.md), [`FAILURE_RECOVERY.md`](FAILURE_RECOVERY.md), and [`CONFIGURATION_SECRETS.md`](CONFIGURATION_SECRETS.md) when implementing these boundaries.

## Accessibility and security references

- Use [WCAG 2.2](https://www.w3.org/TR/WCAG22/) as the current W3C accessibility reference for the interface and test plan. The project has not selected a formal conformance target. Verify keyboard operation, visible focus, semantics, zoom/reflow, contrast, error/status announcements, and reduced-motion behavior in the implemented flows.
- Review the [OWASP GenAI LLM Top 10 for 2026](https://genai.owasp.org/top-10-for-llm-applications-2026/) when adding model-backed behavior, and map applicable risks to [`PHASE2_SECURITY_REVIEW.md`](PHASE2_SECURITY_REVIEW.md) and the implementation threat review. This reference does not itself establish security.
- Use [OWASP ASVS 5.0](https://asvs.owasp.org/) as a candidate web/API verification checklist when source and deployment architecture exist. Select applicable requirements instead of claiming blanket compliance.
- Consult the [Next.js App Router documentation](https://nextjs.org/docs/app), especially [Server and Client Components](https://nextjs.org/docs/app/getting-started/server-and-client-components), and the [FastAPI tutorial](https://fastapi.tiangolo.com/tutorial/) for framework conventions. Recheck framework guidance against the pinned project version at implementation time.
- Consult the official [FastAPI middleware guide](https://fastapi.tiangolo.com/advanced/middleware/), [FastAPI CORS guide](https://fastapi.tiangolo.com/tutorial/cors/), and [Starlette ASGI middleware guide](https://www.starlette.io/middleware/) when changing request-body handling, middleware order, CORS, or response headers. Middleware order is observable behavior and requires integration tests.
- Follow Ollama's [chat API contract](https://docs.ollama.com/api/chat) when changing local request fields, streaming, thinking, or response parsing. Verify any model-specific options against the selected model's supported capabilities.
- For future PWA work, consult MDN on [installability](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Guides/Making_PWAs_installable), [offline operation](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Guides/Offline_and_background_operation), and [caching](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Guides/Caching). Browser and platform support varies, and caching must be reviewed against the no-persistent-conversation boundary.

## Decisions still required before affected work

| Decision                                                                                               | Needed before                                                   |
| ------------------------------------------------------------------------------------------------------ | --------------------------------------------------------------- |
| Representative conversation workflow and supported browser/OS matrix                                   | Final interface behavior and compatibility/release acceptance   |
| Local inference runtime/model, hardware suitability, model license, and offline capability per feature | Local inference implementation or any full offline-parity claim |
| Hosted provider, data handling, retention, and cost                                                    | Sending real personal context to a hosted route                 |
| Authentication and deployment topology                                                                 | Any remote or public application deployment                     |
| Formal accessibility conformance target and specific owner needs                                       | Final accessibility acceptance plan                             |
| Service workflows, account scope, and read/write permissions                                           | Each concrete third-party integration                           |
| Agent roles, delegation, confirmation, and action limits                                               | Agent orchestration or consequential tools                      |

No monthly spending limit is set for now. This is not authorization for paid providers or infrastructure. Keep paid usage disabled until the owner reviews a concrete cost and data-handling proposal.

## Reference review

Official FastAPI advanced middleware and Ollama chat API documentation were rechecked on 2026-12-22. Other framework, browser-platform, accessibility, and security references above were last checked on 2026-12-22. Recheck versioned framework and security guidance when the corresponding implementation work starts. The links provide design input, not proof of compatibility or compliance.
