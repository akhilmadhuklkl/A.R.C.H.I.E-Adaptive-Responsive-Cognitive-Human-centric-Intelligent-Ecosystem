# Project Progress

## Current stage

**Phase 4 Core Backend is complete for the current local-only, no-personal-persistence boundary. All 26 Phase 4 tracker tasks are complete. P05-06 keeps v0.1 non-streaming until browser and latency evidence exist, P05-07 reports local metrics, P05-09 handles provider rate limits safely, P05-10 captures local response metadata, P05-11 versions the API-owned system prompt, P05-12 enforces message-role separation at the API boundary, P05-13 applies a conservative local context budget, and P05-14 defines cost visibility for the local-only route. Phase 5 remains in progress.**

The authenticated synthetic `offline_local` request also passed against the installed Qwen3 0.6B model, and a loopback-only runtime integration test passes. A physical network-off check remains blocked because Windows denied disabling the Wi-Fi adapter. No network-setting change was made.

## Completed

- Completed Phase 4 task P04-01 by adding the FastAPI entry point, a process health route, two API tests, and documented local startup in `services/api/src/archie_api` and `docs/LOCAL_DEVELOPMENT_SETUP.md`. Ruff, pytest, and Pyright pass. Live loopback verification was later completed successfully on an isolated temporary port.
- Completed Phase 4 task P04-02 by adding Pydantic Settings 2.16.4, loading process environment and the ignored API .env file, validating loopback hosts, port bounds, local web origins, environment, and log level, and documenting that origins are not yet CORS enforcement. The frozen lockfile is updated and validated; all 22 API tests, Ruff, and Pyright pass.
- Completed Phase 4 task P04-03 by keeping `/health` as process liveness and adding `/ready` with explicit API-process scope, valid configuration, and inference/database marked not configured. In-process route and OpenAPI tests pass. A live loopback smoke check passed on an isolated temporary port. `/health` returned `{"status":"ok"}` and `/ready` reported API-process readiness with inference and database not configured.
- Completed Phase 4 task P04-07 by adding the `/api/v1` route group and `GET /api/v1/status`, extracting shared system response schemas, preserving `/health` and `/ready`, and testing versioned status and OpenAPI registration. At P04-07 completion, all 24 API tests, Ruff, Pyright, and live smoke checks passed.
- Completed Phase 4 review task P04-C01 in docs/PHASE4_SCOPE_REVIEW.md, reconciling phase status and identifying which backend tasks can proceed versus which need owner decisions or later security/privacy gates. At review time P04-03 was ready; its live loopback smoke check has since passed and is recorded in the P04-03 evidence.
- Completed Phase 4 governance task P04-C02 by recording the owner-confirmed local-only, single-user v0.1 API boundary, temporary process-local session direction, and deferred remote sign-in/deployment decisions in `docs/DECISIONS.md`, `docs/AUTH_SESSION_FLOWS.md`, and `docs/AUTHORIZATION_MODEL.md`.
- Completed Phase 4 task P04-04 by defining an immutable, process-local `local-owner` principal without account data or persistence. Tests verify its stable identity and immutability. The principal does not authenticate requests, which still require the P04-05 application session.
- Completed Phase 4 task P04-05 with a thread-safe, process-local session store that issues unpredictable bearer tokens, stores only SHA-256 digests, supports idle and absolute expiry plus revocation, and loses all sessions on restart. Seven lifecycle tests pass. The 30-minute idle and 8-hour absolute timeouts are provisional review defaults.

- Completed P03-C08 by consolidating Phase 3 evidence, lessons, remaining follow-up gates, and a bounded transition recommendation in [PHASE3_COMPLETION_EVIDENCE.md](PHASE3_COMPLETION_EVIDENCE.md). All 26 Phase 3 initialization tasks are complete, with no product-readiness claim.

- Established project identity and initial repository documentation scaffold.
- Drafted the product vision, problem hypothesis, initial user, and six candidate problem areas in `docs/PRD.md`.
- Captured six required capability workflows in `docs/USE_CASES.md`.
- Drafted a phased delivery sequence for all six required capability areas and a proposed v0.1 boundary in `docs/PRD.md` and `docs/ROADMAP.md`.
- Recorded a primary user profile and inclusive accessibility baseline in `docs/PRD.md` and `docs/USE_CASES.md`.
- Started the current tools and workflow map in `docs/INTEGRATIONS.md`, with confirmed context separated from integration candidates and unvalidated pain hypotheses.
- Drafted privacy and user-control expectations in `docs/PRD.md` and `docs/SECURITY.md`.
- Added a draft success-measurement framework for all six required capability areas in `docs/PRD.md`; numeric targets await first-release scope and baseline data.
- Recorded the owner's confirmed no-limit-set-for-now spending status and requirement for both online and offline operation in `docs/PRD.md`; offline behavior and a future spending limit remain to be defined.
- Owner confirmed desktop/web v0.1, the later mobile/watch/gadget direction, and Gmail, Google Calendar, WhatsApp, Instagram, and X as future service targets.
- Owner identified Spotify, Strava, Zomato, and BookMyShow as frequently used apps for later workflow discussions.
- Drafted the v0.1 software requirements, including functional checks and explicit exclusions, in `docs/SRS.md`.
- Drafted measurable v0.1 release checks, test evidence expectations, and proposed thresholds in `docs/ACCEPTANCE.md`; owner review remains open.
- Completed a draft v0.1 privacy impact review in `docs/SECURITY.md`, including active-session data flow, provider retention boundary, logging controls, and release gates.
- Reviewed open product decisions and documented their decision owners and closure points in `docs/DECISIONS.md`.
- Completed a draft v0.1 threat and trust-boundary review in `docs/SECURITY.md`; implementation testing remains a later release gate.
- Reviewed Phase 1 outputs and documented Phase 2 architecture entry/exit checks and dependencies in `docs/PHASE_GATES.md`.
- Added implementation constraints and official platform, accessibility, and security references in `docs/IMPLEMENTATION_NOTES.md`; no client or stack was selected.
- Documented v0.1 request failure, timeout, retry, cancellation, reset, and privacy-safe diagnostics in `docs/FAILURE_RECOVERY.md`.
- Recorded Phase 1 evidence and lessons in `docs/PHASE1_REVIEW.md`.
- Owner reviewed and confirmed the current PRD. Product direction and documented v0.1 boundary are the approved planning baseline; separate open decisions remain tracked.
- Owner confirmed the listed daily/frequently used app inventory. Individual task sequences and desired assistant actions remain for later workflow planning.
- Owner confirmed that A.R.C.H.I.E. must support online and offline operation and that no monthly spending limit is set for now.
- Began Phase 2 with a local, hosted, hybrid, and native-client architecture options assessment in `docs/ARCHITECTURE_OPTIONS.md`; no final design or paid provider was selected.
- Drafted a technology-neutral system context and trust-boundary model for online/offline paths in `docs/SYSTEM_CONTEXT.md`.
- Compared client and server responsibility boundaries for hosted, local, and hybrid options in `docs/CLIENT_SERVER_BOUNDARIES.md`; final selection remains open.

## In progress

- P05-08 cancellation handling remains open because there is no browser client and disconnect propagation to Ollama is not verified. P05-05 conversation orchestration, P05-07 local response metrics, P05-09 local failure/rate-limit handling, P05-10 response metadata, P05-11 system prompt ownership/versioning, P05-12 structural user-content separation, P05-13 conservative context budgeting, and P05-14 current-route cost visibility are complete for the current local boundary. P05-06's streaming decision remains deferred pending browser workflow and timing evidence. P05-03 hosted credentials and paid cost estimates remain gated on provider selection, pricing, data review, and owner approval. P05-13 uses a byte-based safety guard rather than exact tokenizer counts, which remain an evaluation follow-up.

## Next

- Phase 4 is 26/26 complete in the tracker. P04-12/P04-13 provide local SQLite connection and empty migration infrastructure without personal-data tables. P04-15 provides process-local rate limiting for the current API. Physical network-disabled verification remains open and blocks offline-parity claims. Windows denied disabling Wi-Fi. The loopback integration and live synthetic model request passed. Twenty of 26 Phase 5 tracker tasks are complete. P05-07 reports per-response local metrics, P05-09 returns safe provider rate-limit guidance, P05-10 captures response metadata, P05-11 versions the trusted system instruction, P05-12 structurally separates user content, P05-13 applies conservative local context budgeting, and P05-14 defines cost visibility for the local-only route. P05-08 cancellation remains open.

## Project decisions and history

- P04-12, P04-13, and P04-15 are implemented for the current boundary. P04-16 has a live synthetic request result. P05-01 records Qwen3 0.6B as an initial development/evaluation model and P05-02 reuses the tested Ollama adapter. Provider, spending, integration, offline-parity, and agent-permission decisions remain gates for the features they control.

- Owner confirmed browser-based web as the first client, later platforms after it, and online/offline feature parity; native Windows is not needed for the initial client.
- Owner confirmed a browser-first web UI with a distinctive, creative design and explicitly excluded Streamlit. Current frontend/backend options are being compared in `docs/FRAMEWORK_OPTIONS.md`.
- Selected Next.js with React/TypeScript and FastAPI/Python as the Phase 2 stack baseline in `docs/STACK_DECISION.md`; hosting and local inference design remain open.
- Defined proposed responsibilities for the browser client, API, local/hosted inference adapters, future agent orchestrator, and tool adapters in `docs/MODULE_RESPONSIBILITIES.md`; no runtime or deployment was selected.
- Drafted authentication and separate application/conversation session flows for local/offline and remote/online modes in `docs/AUTH_SESSION_FLOWS.md`; deployment-specific controls remain open.
- Defined deny-by-default authorization, permission lifecycle, online/offline route rules, and future agent delegation limits in `docs/AUTHORIZATION_MODEL.md`.
- Defined a provider-neutral local/hosted inference contract in `docs/INFERENCE_PROVIDER_ABSTRACTION.md`; no model provider or local runtime was selected.
- Recommended Ollama as the first local inference runtime to evaluate, pending hardware, quality, licensing, privacy, and offline tests. No model or hosted provider selected.
- Defined explicit online/offline route modes and fallback rules in `docs/REQUEST_ROUTING.md`; local/hosted providers and model capability remain to be validated.
- Documented the future tool execution lifecycle, confirmation binding, agent delegation safeguards, and online/offline failure behavior in `docs/TOOL_EXECUTION_APPROVAL.md`; no tools are enabled in v0.1.
- Defined active conversation context assembly, reset, route isolation, overflow, and session-separation behavior in `docs/CONVERSATION_CONTEXT.md`.
- Defined v0.1 non-persistent memory boundaries, diagnostic data limits, reset semantics, and gates for any future personal memory in `docs/MEMORY_BOUNDARIES.md`.
- Drafted a storage-neutral logical data model for ephemeral v0.1 sessions/requests and gated future memory, integrations, actions, agents, and device sync in `docs/LOGICAL_DATA_MODEL.md`.
- Drafted versioned API conventions, success/error envelopes, route metadata, and failure status mapping in `docs/API_CONVENTIONS.md`; exact streaming/auth details remain open.
- Mapped generic future integration data flows, service categories, permissions, write confirmations, and offline/cache boundaries in `docs/INTEGRATION_DATA_FLOWS.md`; no service connections are authorized.
- Defined a no-user-data-sync v0.1 policy and later settings/memory synchronization options in `docs/DEVICE_SYNCHRONIZATION.md`.
- Defined public/server/local configuration boundaries and credential handling rules in `docs/CONFIGURATION_SECRETS.md`; no secrets or providers configured.
- Created logical component and request/data-flow diagrams in `docs/ARCHITECTURE_DIAGRAMS.md`, including future agent/tool boundaries and offline routing constraints.
- Consolidated architecture selections, deferred/rejected alternatives, and remaining decisions in `docs/ARCHITECTURE_DECISION_RECORD.md`.
- Reviewed Phase 2 scope and dependencies against confirmed owner requirements in `docs/PHASE2_SCOPE_REVIEW.md`; offline feature parity remains a requirement to validate, not a completed implementation.
- Classified Phase 2 dependencies as non-blocking for continued architecture planning versus blocking finalization/implementation in `docs/PHASE2_SCOPE_REVIEW.md`.
- Completed the Phase 2 architecture privacy review in `docs/PHASE2_PRIVACY_REVIEW.md`; implementation and provider-specific privacy gates remain open.
- Completed the Phase 2 architecture security review in `docs/PHASE2_SECURITY_REVIEW.md`; local endpoint, routing, session, rendering, logging, and dependency controls remain implementation gates.
- Defined measurable Phase 2 architecture acceptance criteria in `docs/PHASE2_ACCEPTANCE_CRITERIA.md`, including online/offline parity, routing, privacy, security, accessibility, reliability, and evidence requirements; implementation results and numeric targets remain open.
- Reviewed Phase 2 failure and recovery behavior in `docs/PHASE2_FAILURE_RECOVERY_REVIEW.md`, including ambiguous dispatch, cancellation/reset races, partial streams, local-runtime failures, retries, and future action timeouts; implementation verification remains open.
- Consolidated Phase 2 completion evidence, lessons, and implementation/release follow-up gates in `docs/PHASE2_COMPLETION_EVIDENCE.md`; architecture documentation completion does not claim a built or release-ready product.
- Confirmed the public repository identity, name, default branch, and current status; updated `README.md` and recorded the Phase 3 project-initialization status in `docs/DECISIONS.md`.
- Added the owner-confirmed MIT License in `LICENSE`, linked it from the README, and recorded the selection and third-party license boundary in `docs/DECISIONS.md`.
- Formalized the Phase 3 application and developer-tool stack in `docs/STACK_DECISION.md`; exact dependency pins remain for `P03-12`, and hosting, inference provider/model, database, authentication, and agent framework remain open.
- Defined the Phase 3 monorepo layout in `docs/REPOSITORY_STRUCTURE.md`, with separate browser/API ownership, test locations, and reserved later-phase boundaries; implementation directories will be created with their scaffold tasks.
- Added `CONTRIBUTING.md` and root `AGENTS.md` with contribution guidance, scope and privacy boundaries, validation expectations, and project-record update requirements.
- Recorded branch, commit, staging, and push conventions in `docs/BRANCH_AND_COMMIT_CONVENTIONS.md`, including the owner-authorized direct-to-main task workflow and pull requests for external contributions.
- Added secret-free web and API environment templates under `apps/web/.env.example` and `services/api/.env.example`, with handling guidance in `docs/ENVIRONMENT_CONFIGURATION.md`; runtime consumption and validation await the app scaffold.
- Reviewed `.gitignore` against the web/API stack and repository structure. Added patterns for provider credential files, framework/Python tool caches, local model directories, and corrected the environment-example tree diagram.
- Set up and verified Node.js 26.15.1, Python 3.15.3, uv 0.14.0, and pnpm 11.25.0 for local development. The pnpm baseline was adjusted from v12 because its native executable is denied by the managed execution policy; v11.25.0 passed under Node 26. Details are in `docs/LOCAL_DEVELOPMENT_SETUP.md` and `docs/DECISIONS.md`.
- Added project formatting and lint configuration for EditorConfig, Prettier, Next.js ESLint flat config, and Ruff in `.editorconfig`, `.prettierrc.json`, `.prettierignore`, `apps/web/eslint.config.mjs`, and `ruff.toml`; dependencies are now locked, while source-level checks await the app/API scaffold.
- Added strict TypeScript and Python type-check configuration in `apps/web/tsconfig.json` and `pyrightconfig.json`, with execution guidance in `docs/TYPE_CHECK_CONFIGURATION.md`; actual source checks await the scaffold. Pyright replaced mypy after Windows Application Control blocked mypy's compiled extension.
- Added frontend and API dependency manifests and generated frozen pnpm/uv lockfiles. Dependency selection and reproducible install commands are documented in `docs/DEPENDENCY_MANAGEMENT.md`; lockfiles validate, while a full clean install/build remains for scaffold verification.
- Added `.github/pull_request_template.md` with sections for change summary, related work, validation, privacy/security impact, and reviewer notes.
- Added GitHub bug and feature request issue forms under `.github/ISSUE_TEMPLATE`, with prompts for reproduction or acceptance examples and reminders to omit sensitive information.
- Added `.github/workflows/web-ci.yml` to install frozen pnpm dependencies and lint the web app on pushes and pull requests. The Next.js build runs once the planned app scaffold exists and is explicitly deferred before that point.
- Added `.github/workflows/automated-checks.yml` for scoped formatting, Ruff, TypeScript/Pyright, and unit-test checks. Source-dependent steps are gated until their corresponding scaffold or test files exist.
- Rewrote `docs/LOCAL_DEVELOPMENT_SETUP.md` to reflect the present manifests, pinned Windows toolchain, frozen install commands, available and deferred checks, environment-file boundaries, and troubleshooting. Linked the setup guide from the README. Prettier and the current empty-source Ruff checks pass; application scaffold checks remain deferred.
- Verified a shallow clean clone of public `main` in a disposable Linux Node 26.15.1 container. Pinned pnpm, uv, and Python versions were installed, both frozen dependency installs completed, and the CI-scoped Prettier, web ESLint, Ruff lint, and Ruff format checks passed. The Pages-source and empty-API notices remain expected until scaffolds are added. Evidence and the tested commit are recorded in `docs/LOCAL_DEVELOPMENT_SETUP.md`.
- Reviewed Phase 3 predecessor evidence and classified open decisions by the work they block in `docs/PHASE3_SCOPE_REVIEW.md`; updated `docs/PHASE_GATES.md` with the Phase 3 entry result. Repository initialization and the next governance task may proceed, while provider, spending, deployment, local inference, feature parity, integration, and agent gates remain open for their applicable work.
- Updated `docs/DECISIONS.md` for P03-C02. Browser-first direction, the initial stack baseline, and the owner-confirmed MIT license are recorded as closed decisions; unresolved workflow/environment, provider/data, deployment/access, spending/operating-limit, integration, and agent-permission choices retain owners and closure points.
- Completed the Phase 3 initialization privacy review in `docs/PHASE3_PRIVACY_REVIEW.md` and linked it from `docs/SECURITY.md`. Current impact is limited to public project metadata and dependency/build traffic; no personal conversation data is collected. Existing public-repository, read-only CI, secret-ignore, and issue-reporting controls are documented with reopening triggers for future data flows.
- Completed the Phase 3 repository and developer-pipeline threat review in `docs/PHASE3_SECURITY_REVIEW.md`, linked from `docs/SECURITY.md`, and recorded current controls and follow-up gaps. Read-only CI and pinned dependencies support continued setup; automated secret/dependency scanning remains a documented follow-up and application threats remain implementation gates.
- Repaired the project tracker summaries after finding that `Overview` and `Progress Report` held hard-coded values. Both now calculate task totals and statuses from phase-sheet status cells, count legacy `Done` and current `Complete` labels, and recalculate automatically. The current rollup is maintained in the workbook and verified after each task update.
- Defined measurable Phase 3 project-initialization acceptance checks in `docs/PHASE3_ACCEPTANCE_CRITERIA.md`, separating verified repository/setup gates from source-dependent work and product-release gates. Document formatting/link checks pass locally; automated root-doc formatting and secret/dependency scanning remain explicit follow-ups.
- Updated `docs/IMPLEMENTATION_NOTES.md` for P03-C06 to match the confirmed browser-first Next.js/FastAPI baseline, clarify server/client and offline/cache boundaries, and record current official framework, PWA, WCAG, and OWASP references checked on 2026-12-22. Open decisions and their closure points remain explicit.
- Completed the Phase 3 failure/recovery review in `docs/PHASE3_FAILURE_RECOVERY_REVIEW.md` and linked it from `docs/FAILURE_RECOVERY.md`. It covers pinned-tool and locked-install failures, CI skips/failures, GitHub connectivity, documentation, workbook integrity, and privacy-safe recovery evidence; application runtime recovery remains for implementation.

- Completed Phase 4 task P04-06 with bearer-session enforcement on session routes and exact configured-origin checks for session and state-changing API requests. CORS is restricted to configured local web origins and does not allow credentials. Tests cover creation, inspection, revocation, invalid tokens, disallowed origins, and preflight. All 50 API tests, Ruff, formatting, and Pyright pass. The local boundary assumes the owner OS account is trusted and does not isolate same-account processes.

- Completed Phase 4 task P04-08 by attaching the provider-neutral `ResponseRequest` schema to the bearer-protected `POST /api/v1/responses` route. Tests verify authentication, request validation, prompt-content redaction in validation errors, and the OpenAPI request-body/security contract. Valid requests receive HTTP 503 with a clear message because inference dispatch has not been implemented. No provider or model is selected, and no request is sent to inference. All 54 API tests, Ruff, and Pyright pass.

- Completed Phase 4 task P04-09 with a shared JSON error envelope for request validation, HTTP exceptions, origin rejection, denied CORS preflights, and unexpected failures. Errors use safe status-specific codes and fixed messages, carry a generated request ID in the body and `X-Request-ID` response header, preserve headers such as `WWW-Authenticate` and `Retry-After`, and never return prompts, raw exception details, or stack traces. All 70 API tests, Ruff, and Pyright pass.

- Resolved the Starlette test-client deprecation follow-up by replacing the test-only `httpx` dependency with Starlette-recommended `httpx2`, updating test response imports, and regenerating `uv.lock`. The test suite now runs without the previous deprecation warning. Pyright, Ruff, and all 70 API tests pass.

- Completed Phase 4 task P04-10 with an allowlisted JSON logger and API request middleware. Each versioned API request logs its method, matched route template, status code, duration, timestamp, log level, and fixed event name. User-controlled method values are reduced to `OTHER`, unmatched paths are logged as `/unmatched`, and prompt/response bodies, tokens, authorization headers, query strings, client IPs, and arbitrary log messages are excluded. Uvicorn access logging is disabled to prevent duplicate unstructured request logs. Tests verify field allowlisting and a live request log has no prompt or bearer token. All 72 API tests, Ruff, and Pyright passed. P04-11 now attaches a shared request ID to each API request, error, and structured log.

- Completed Phase 4 task P04-11 with request-wide UUIDv4 identifiers. The API preserves a canonical client-supplied UUIDv4 or generates a replacement when the header is missing or invalid. The same ID is returned in `X-Request-ID`, included in normalized error bodies, and written to structured request logs. CORS permits and exposes the header. Tests cover generated/preserved/replaced values, error-body/header equality, CORS behavior, and matching log metadata. All 76 API tests, Ruff, and Pyright pass.

- Completed P04-14 by adding the response application-service boundary. `POST /api/v1/responses` passes only a validated `ResponseRequest` to the service, and maps its explicit unavailable signal to the existing normalized HTTP 503 response. The default service does not store or forward prompt content. Tests verify delegation and fail-closed behavior.

- Completed P04-17 by documenting the implemented local API authentication contract for status, session creation, session inspection/revocation, and protected response requests. The docs specify exact configured-origin checks, bearer token handling, normalized 401/403 behavior, CORS restrictions, provisional session expiry, and the remote-authentication gate. Existing authorization, session lifecycle, and response-route tests provide implementation evidence.

- Completed P04-18 with a bounded review of current local API security and recovery paths in `docs/PHASE4_SECURITY_RECOVERY_REVIEW.md`. It records implemented controls and test evidence, confirms that inference and external actions remain unavailable, and identifies the missing total request-body limit plus runtime/provider checks as release gates.

- Completed P04-C03 with a privacy review of the current local-only API data boundary in `docs/PHASE4_PRIVACY_REVIEW.md`. It inventories transient request content, in-memory sessions, request metadata, errors, logs, and repository/CI data. It confirms no configured external disclosure path or app-managed conversation persistence and records required reassessment triggers before inference, persistence, integrations, real personal content, or remote access.

- Resolved the P04-08 request-size security follow-up by adding a 128 KiB total body cap to `/api/v1/` requests. The middleware rejects oversized declared lengths before downstream work, counts streamed chunks, and returns the normalized 413 envelope with the shared request ID. Five tests cover oversized integration requests, disallowed origins, chunked overflow, exact-limit replay, and middleware installation. The body-size release gate is closed for the current API boundary.

- Completed P04-C05 by defining measurable acceptance criteria for local API health, configuration, sessions, authorization, the 128 KiB body cap, validation, errors, logging, fail-closed inference behavior, and automated checks. The criteria separate currently evidenced foundation behavior from runtime, database, remote deployment, and online/offline release gates.

- Completed P04-C04 by reviewing threat sources and trust boundaries for the current local API in `docs/PHASE4_SECURITY_RECOVERY_REVIEW.md`. The review covers hostile browser origins, oversized bodies, bearer tokens, request validation, diagnostics, inference failure, and unintended remote access. It records current controls and limitations and requires reassessment when the data or deployment boundary changes.

- Completed P04-C06 by reconciling implementation notes and local setup guidance with the current FastAPI source. The docs now identify route, schema, service, middleware, CORS, session, request-ID, logging, and 128 KiB body-limit ownership. Official FastAPI middleware/CORS and Starlette ASGI middleware references were checked on 2026-12-22. The prior clean-clone evidence remains tied to its historical commit.

- Completed P04-C07 by adding a current API outcome and safe-recovery matrix to `docs/PHASE4_SECURITY_RECOVERY_REVIEW.md`. It covers invalid requests, authentication, origin denial, oversized bodies, unconfigured inference, unexpected errors, and the not-yet-active rate-limit mapping. Runtime timeouts, cancellation, ambiguous provider dispatch, and partial streams remain explicitly unverified.

- Completed P04-C08 with the Phase 4 completion record in `docs/PHASE4_COMPLETION_EVIDENCE.md`. All 26 tracker tasks are complete for the current local-only/no-personal-persistence boundary. Offline parity and broader release readiness remain unverified.
