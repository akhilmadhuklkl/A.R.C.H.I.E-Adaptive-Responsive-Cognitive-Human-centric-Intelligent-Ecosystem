# Architecture and Product Decisions

Record decisions here with context, options considered, outcome, and date. Use an individual dated record for significant decisions.

## 2026-12-20 — Project identity

- **Status:** Accepted
- **Decision:** The project name is A.R.C.H.I.E., expanded as “Adaptive Responsive Cognitive Human-centric Intelligent Ecosystem.”
- **Context:** The project owner is building a personal AI assistant inspired by fictional assistants J.A.R.V.I.S. and F.R.I.D.A.Y.

## Open decisions and owners

The product direction and v0.1 boundary have owner confirmation. The items below remain open and are intentionally not treated as blockers to continued product planning. The project owner decides product preferences. Technical feasibility and current provider or platform terms must be researched when a concrete option is proposed.

| Decision                                               | Current state                                                                                                                                                                                                   | Decision owner                                                                 | Close when                                                                                                                                                           |
| ------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Representative v0.1 workflow and supported environment | Browser-based web client is confirmed. Native Windows is not needed for the initial client. The concrete conversation workflow, browser/OS support matrix, and specific accessibility needs remain open.        | Project owner for workflow and needs, with implementation compatibility review | Before detailed interface behavior and release compatibility criteria are finalized.                                                                                 |
| Model provider and data handling                       | No hosted provider is selected. Ollama is only a local-runtime candidate for evaluation. Active conversation text may be processed by a selected provider.                                                      | Project owner after privacy, capability, terms, cost, and hardware review      | Before configuring a hosted provider or sending real personal context; choose and validate a local runtime/model before offline inference implementation.            |
| Deployment and access control                          | No deployment topology or authentication choice is selected.                                                                                                                                                    | Project owner after threat and operational review                              | Before any remotely accessible deployment.                                                                                                                           |
| Spending and operating limits                          | No monthly spending limit is set for now. This is not authorization for paid use. Offline feature boundaries and response-time/availability targets also remain open. Draft checks are in `docs/ACCEPTANCE.md`. | Project owner, informed by implementation baseline and cost review             | Discuss a spending limit before enabling paid services; define offline scope before inference implementation; set numeric quality targets before release acceptance. |
| Later service workflows and permissions                | Gmail, Google Calendar, WhatsApp, Instagram, X, Spotify, Strava, Zomato, and BookMyShow are recorded as future targets. No workflow, account scope, or write action is selected.                                | Project owner, with API/privacy/security feasibility review                    | Before planning or implementing each specific integration.                                                                                                           |
| Multi-agent roles and delegated permissions            | Future orchestration is an architectural direction. Roles, runtime/framework, delegation, evaluations, and permitted actions are not selected.                                                                  | Project owner with security and implementation review                          | Before agent orchestration or consequential tool execution is implemented.                                                                                           |

### Closed decisions

- **Repository license:** MIT was selected by the owner and added to `LICENSE`. Third-party packages, models, and assets retain their own license terms.
- **Initial client direction and framework baseline:** Browser-first web, no native Windows app requirement for the first client, Next.js/React/TypeScript, and FastAPI/Python are recorded in the dated decisions below. Provider, hosting, authentication, database, and offline parity remain separate decisions.

## 2026-12-20 — Open decisions review

- **Status:** Planning review recorded
- **Decision:** Keep unresolved product, privacy, deployment, quality, compatibility, integration, and licensing choices visible with an owner and a point in the project when each must be decided.
- **Boundary:** This record does not choose a workflow, provider, architecture, license, or permission scope on the owner's behalf.

## 2026-12-20 — PRD owner review

- **Status:** Reviewed and confirmed by owner
- **Decision:** The project owner reviewed and confirmed the current Product Requirements Document (`docs/PRD.md`). Retain the documented product direction, required capability areas, proposed delivery sequence, v0.1 boundary, and recorded assumptions as the approved planning baseline.
- **Boundary:** This confirmation does not close separately listed decisions about a specific v0.1 workflow, client type, provider, budget, operating limits, supported environment, or later service workflows. Future changes to the PRD should be recorded as a new dated decision or revision.

## 2026-12-20 — Daily tool inventory confirmation

- **Status:** Confirmed by owner for planning
- **Decision:** Treat Gmail, Google Calendar, WhatsApp, Instagram, X (Twitter), Spotify, Strava, Zomato, and BookMyShow as part of the owner's current daily or frequently used tool inventory.
- **Boundary:** This confirms the tool inventory only. It does not grant account access or choose specific workflows, permissions, write actions, or release timing. Those details may be discussed in the relevant later increment.

## 2026-12-20 — Online/offline requirement and spending status

- **Status:** Confirmed by owner for product planning
- **Decision:** A.R.C.H.I.E. must support both online and offline operation. No monthly spending limit is set for now, and the owner will discuss one later.
- **Boundary:** Offline feature scope and local data/model behavior remain to be designed and validated. No limit set does not mean unlimited or pre-approved spending. Discuss a limit before enabling paid providers or infrastructure.

## 2026-12-20 — Required product capability scope

- **Status:** Accepted
- **Decision:** All six areas are mandatory parts of A.R.C.H.I.E.’s overall product scope: everyday questions and context, productivity, voice across supported devices, safe automation and approved tools, email and messaging assistance, and software development and GitHub workflows.
- **Context:** The owner selected “All the Above” and clarified that each area is required.
- **Follow-up:** Plan a delivery sequence across phases. A phased first release may start with a subset, while the overall product commitment continues to include all six areas.

## 2026-12-20 — Confirmed delivery sequence

- **Status:** Accepted by owner
- **Decision:** Start with v0.1 desktop or web conversation using active-conversation context, then stage development and GitHub help, productivity, email and messaging, safe automation, and voice across selected devices. Continue from desktop/web to mobile, Galaxy Watch 7, and other compatible gadgets.
- **Reason:** This sequence starts with a useful assistant interaction and adds integrations after their permission, privacy, and failure behavior can be reviewed. Automation depends on stable individual tool workflows. Voice and wearable support depend on platform validation.
- **Owner confirmation:** The owner confirmed this direction on 2026-12-20. All six capability areas remain required in the overall product scope.

## 2026-12-20 — Future service targets

- **Status:** Accepted as future targets
- **Decision:** Record Gmail, Google Calendar, WhatsApp, Instagram, and X (Twitter) as services the owner uses. Also record Spotify, Strava, Zomato, and BookMyShow as frequently used apps for later workflow discussions. Other social media services can be added later.
- **Boundary:** Specific workflows, API feasibility, permissions, and write actions remain to be defined. These services are outside the v0.1 scope and may be added to planning at any stage.

## 2026-12-20 — Browser-first client and online/offline feature parity

- **Status:** Confirmed by owner for product direction
- **Decision:** Build the first client as a browser-based web app. Consider mobile, tablet, watch, and other platforms later. The owner requires all assistant functionality to work both online and offline. A native Windows app is not needed for the initial client.
- **Boundary:** Feature parity is a requirement, not yet a validated implementation design. Local models, local data needs, device resource limits, and the behavior of live third-party services without connectivity must be designed and tested. No external account integration or paid service is selected by this decision.

## 2026-12-20 — Web UI and framework constraints

- **Status:** Confirmed by owner for planning
- **Decision:** Build the first client as a browser-based web app with a distinctive, creative UI. Do not use Streamlit.
- **Boundary:** Frontend and backend frameworks remain unselected pending an options comparison that includes the offline feature-parity requirement, accessibility, maintenance, security, and cost. Recheck stable versions when implementation begins.

## 2026-12-20 — Initial web/backend framework selection

- **Status:** Selected for Phase 2 architecture baseline
- **Decision:** Use Next.js with React and TypeScript for the browser-based web app, and FastAPI with Python for the backend API/local orchestration. Streamlit is excluded.
- **Reason:** Current stable release activity and ecosystem adoption, custom UI flexibility, and a separate Python API that can be evaluated for local inference support.
- **Boundary:** This does not select hosting, a model provider, a local inference engine, or paid infrastructure. Full offline feature parity still requires separate design and verification. Recheck stable versions and security advisories before implementation.

## 2026-12-20 — Local inference runtime candidate

- **Status:** Recommended for evaluation, not selected for production
- **Recommendation:** Evaluate Ollama as the first local inference runtime candidate on the Windows development computer, behind the FastAPI boundary.
- **Reason:** Documented Windows local operation and API access align with the browser/FastAPI design and online/offline requirement.
- **Boundary:** No model or hosted provider selected. Verify machine resources, offline behavior, local endpoint security, model licensing, privacy, quality, and latency. Paid hosted API use requires a separate cost decision.

Architecture choices, alternatives, consequences, and open items are consolidated in [`ARCHITECTURE_DECISION_RECORD.md`](ARCHITECTURE_DECISION_RECORD.md).

## Repository metadata confirmation

- **Status:** Confirmed from the connected public GitHub repository
- **Project name:** A.R.C.H.I.E.
- **Expanded name:** Adaptive Responsive Cognitive Human-centric Intelligent Ecosystem
- **Repository name:** `A.R.C.H.I.E-Adaptive-Responsive-Cognitive-Human-centric-Intelligent-Ecosystem`
- **Visibility and default branch:** Public, `main`
- **License:** MIT, confirmed by the project owner and added in `LICENSE`.
- **Project status:** Historical status at repository confirmation. The current status is Phase 4 Core Backend, with P04-01 and P04-02 complete and P04-03 next. See `README.md` and `docs/PROGRESS.md`.
- **Boundary:** This confirms repository identity and current project metadata. It does not select a license, provider, spending limit, deployment topology, or production readiness status.

## 2026-12-20 — MIT license selected

- **Status:** Confirmed by owner
- **Decision:** License the A.R.C.H.I.E. repository under the MIT License.
- **Reason:** The owner selected a free, permissive license suitable for allowing broad use, modification, and redistribution while requiring preservation of the copyright and license notice.
- **Evidence:** Root `LICENSE` file and README license link.
- **Boundary:** Third-party code, packages, models, and assets remain subject to their own license and terms. This project license does not grant rights to those materials.

## 2026-12-20 — Initial application stack selected

- **Status:** Selected for project initialization
- **Decision:** Use Next.js App Router, React, and TypeScript for the browser client; FastAPI and Python for the API; Node.js 26 LTS and pnpm 11.25.0 for frontend tooling; Python 3.15 with uv for backend tooling. Use Tailwind CSS 4 with project-owned UI components.
- **Quality tools:** ESLint, TypeScript strict checks, Vitest/React Testing Library, and Playwright for frontend checks; Ruff, pytest, and Pyright for backend checks.
- **Boundary:** Exact dependency versions and lockfiles were resolved in `P03-12`. Hosting, database, authentication, local inference runtime/model, hosted provider, and agent framework remain unselected. The stack does not prove offline parity.
- **Evidence:** `docs/STACK_DECISION.md`.

## 2026-12-20 — Initial repository structure defined

- **Status:** Selected for Phase 3 initialization
- **Decision:** Use one monorepo with `apps/web` for Next.js, `services/api` for FastAPI, `tests/e2e` for browser flows, and root `docs`, `outputs`, and tooling locations. Keep the backend as one service boundary rather than introducing microservices.
- **Reason:** Matches the selected stack and keeps client, API trust boundary, tests, and project records easy to locate.
- **Boundary:** Mobile/wearable clients, integrations, and agent-orchestration services are deferred to their planned phase. The directory layout alone does not authorize new data storage or external actions.
- **Evidence:** `docs/REPOSITORY_STRUCTURE.md`.

## 2026-12-20 — pnpm version adjusted for workstation compatibility

- **Status:** Selected for project initialization
- **Decision:** Use pnpm 11.25.0 with the selected Node.js 26.15.1 runtime.
- **Reason:** The pnpm 12.30.1 native executable was denied by the managed execution policy. The pnpm 11.25.0 JavaScript package was successfully verified under Node.js 26.15.1, and the official pnpm compatibility table lists pnpm 11 as supported on Node.js 26.
- **Boundary:** No execution-policy bypass was attempted. pnpm 11.25.0 is pinned in the project manifest. Revisit only if an approved environment supports pnpm 12 or the stack changes.
- **Evidence:** `docs/LOCAL_DEVELOPMENT_SETUP.md` and [pnpm compatibility documentation](https://pnpm.io/installation).

## 2026-12-21 — Dependency manifests and lockfiles configured

- **Status:** Selected for Phase 3 project initialization
- **Decision:** Pin the pnpm workspace and its direct JavaScript dependencies, and use the root Python `pyproject.toml` and `uv.lock` for API/runtime and development dependencies. Use strict TypeScript and Pyright for Python type checks.
- **Reason:** Frozen lockfile checks passed for both package managers. Pyright 1.1.414 launches on the managed Windows workstation. Windows Application Control blocked native extensions from the mypy 2.5.0 wheel and its dependencies, including after trying the supported interpreted source installation path, so Pyright avoids that workstation-specific native dependency.
- **Boundary:** API and web source trees are still pending, so complete application builds and source checks remain future scaffold validation. No inference provider, database, integration, authentication, hosting, or paid service was selected.
- **Evidence:** `docs/DEPENDENCY_MANAGEMENT.md`, `docs/TYPE_CHECK_CONFIGURATION.md`, `pnpm-lock.yaml`, and `uv.lock`.

## 2026-12-22 — Phase 3 decisions and open questions reviewed

- **Status:** Project-initialization governance review recorded
- **Decision:** Keep the confirmed browser-first client, selected initial stack, and MIT license out of the unresolved-decision list. Retain workflow/environment, provider/data handling, deployment/access control, spending and operating limits, service workflows, and future agent roles as open decisions with named owners and closure points.
- **Reason:** Phase 3 scope review and clean-clone evidence show that repository initialization may continue. They do not establish implementation behavior or close product, provider, deployment, cost, or permission choices.
- **Boundary:** This governance review does not grant account access, paid use, provider data transfer, remote deployment, or agent/tool permissions.
- **Evidence:** `docs/PHASE3_SCOPE_REVIEW.md` and `docs/PHASE_GATES.md`.

## 2026-12-22 — Local-only v0.1 access boundary

- **Status:** Confirmed by owner
- **Decision:** The first browser-based v0.1 uses a single-user API reachable only on the local device, with temporary in-memory application sessions and no remote API access. Remote sign-in and remote deployment are deferred for a later decision.
- **Context:** The owner selected the local-only, single-user option to unblock identity, session, authorization, and request-validation implementation.
- **Boundary:** This decision does not select an inference provider or remove the product requirement for online and offline operation. Online inference, if later approved, may be called by the local API under the separate provider, privacy, and cost gates. Remote access remains disabled until its identity, deployment, threat, and privacy decisions are reviewed.
- **Implementation notes:** Browser-origin protections remain required for the local API. Session expiration values are implementation defaults and must be reviewed before release.

## 2026-12-22 — Phase 4 local-only and persistence scope clarification

- **Status:** Scope clarification based on existing owner-confirmed v0.1 boundary
- **Decision:** Keep the current Phase 4 API loopback-only and do not add app-managed persistent personal memory or a database in the current v0.1 scope. P04-12 and P04-13 are deferred beyond this scope. P04-15 remote rate limiting is deferred until remote exposure is explicitly selected.
- **Reason:** The existing v0.1 boundary is active-conversation context, no persistent personal memory, and local-only single-user API access. Adding storage or remote access would expand the data and threat boundary.
- **Owner preference:** Test a smaller model first and consider larger models later.
- **Evaluation preference:** Start with the smallest practical local model and compare larger models later. The preliminary Ollama smoke test found Qwen3 0.6B to be the recommended first evaluation baseline, with Qwen3 1.7B as a later comparison. No hosted provider, paid use, production model, or connection to the A.R.C.H.I.E. API is approved by this evaluation. See `LOCAL_INFERENCE_EVALUATION.md`.

## 2026-12-22 — Phase 4 local database and rate-limit foundation

- **Status:** Implemented within the existing local-only/no-personal-persistence boundary.
- **Decision:** Use SQLite through SQLAlchemy and aiosqlite for local connection lifecycle support. Use Alembic for schema versioning. The initial migration is intentionally empty, and no conversation or personal-data tables are defined. Apply a process-local sliding-window limit to versioned API routes at 120 requests per 60 seconds per client address.
- **Reason:** This closes the Phase 4 infrastructure tasks while preserving the existing exclusion of persistent personal memory and remote access.
- **Boundary:** The limiter is not shared across multiple workers and resets on API restart. Reassess it before remote exposure, multi-worker operation, or persistent personal data is added.
- **Evidence:** `PHASE4_COMPLETION_EVIDENCE.md`, `PHASE4_ACCEPTANCE_CRITERIA.md`, and API tests.

## 2026-12-22 — Phase 4 completion checkpoint

- **Status:** All 26 Phase 4 tracker tasks complete for the current local-only/no-personal-persistence boundary.
- **Open verification:** Physical network-disabled behavior remains unverified because Windows denied disabling the Wi-Fi adapter. The local inference request and loopback integration test pass. Do not claim full online/offline parity until the offline capability matrix is tested.
- **Evidence:** `PHASE4_COMPLETION_EVIDENCE.md` and `PHASE4_SCOPE_REVIEW.md`.

## 2026-12-22 — Phase 5 decisions and open questions review

- **Status:** P05-C02 review recorded.
- **Confirmed baseline:** Keep Qwen3 0.6B through Ollama as the initial local development and evaluation path. This does not select a production model or hosted provider. The API remains loopback-only, local-first, single-user, and without persistent personal memory.
- **Current evidence:** An authenticated synthetic API request succeeded through `offline_local`, and a loopback-only runtime integration test passed. The physical network-disabled check remains open because Windows denied disabling the Wi-Fi adapter. Full online/offline feature parity is not yet verified.
- **Open decisions:** Define the representative browser chat workflow, conversation context and reset behavior, whether streaming is needed, supported browser/OS targets, and quality measures before implementing those features. Token-usage reporting and cancellation also need requirements. Keep hosting, hosted-provider credentials, paid use, integrations, persistent memory, and agent/tool execution behind their existing privacy, cost, security, and permission reviews.
- **Next review points:** Close workflow, context, and acceptance choices before P05-04 through P05-06. Revisit model/provider selection and cost before hosted use. Complete offline capability testing before claiming parity or using real personal content.
- **Evidence:** `PHASE5_SCOPE_REVIEW.md`, `LOCAL_INFERENCE_EVALUATION.md`, and the current API tests.

## 2026-12-22 — P05-06 streaming decision

- **Status:** Decision recorded; streaming implementation deferred.
- **Decision:** Keep the v0.1 API non-streaming for now. Reconsider incremental response delivery after the browser conversation UI exists and first-visible-response latency has been measured on the supported local setup.
- **Reason:** The current implementation has no browser chat client, so transport and perceived responsiveness cannot be evaluated end to end. Cancellation and partial-output recovery also lack an implementation and verification path. Streaming adds partial-response states that must be handled accurately and accessibly.
- **Revisit when:** The browser UI baseline is in place, measured local response timing indicates that waiting for a complete response is a material usability problem, and request cancellation plus incomplete-output handling can be tested together. Keep a single terminal result, never present partial output as a completed answer, and do not claim provider work or billing stops when the client disconnects unless verified.
- **Boundary:** This decision does not implement streaming, cancellation, or the browser UI, and does not close their release acceptance checks. The API remains `stream=false`.
- **Evidence:** `PHASE5_SCOPE_REVIEW.md`, `PHASE5_FAILURE_RECOVERY_REVIEW.md`, `ACCEPTANCE.md`, and `API_CONVENTIONS.md`.

## 2026-12-22 — P05-11 system prompt ownership and versioning

- **Status** Implemented for the current local API boundary.
- **Decision** The API owns a source-controlled system instruction at version `0.1.0`. It is sent in a separate `system` message before conversation history and the current user message. The browser cannot provide or replace this instruction.
- **Reason** A stable owner-controlled instruction gives the local model a consistent identity and response baseline while keeping client content separate from API policy. The current text reflects documented v0.1 expectations for clarity, uncertainty, factual restraint, and the absence of external actions.
- **Boundary** Prompt instructions are not an enforcement or security boundary, and do not guarantee model compliance. Changes require a version update and regression review. The active version is returned with response metadata. No prompt text or conversation content is logged or persisted.
- **Evidence** `services/api/src/archie_api/prompts.py`, `API_CONVENTIONS.md`, and the API tests.

## 2026-12-29 — P08-C03 privacy impact review

- **Status:** Source-and-document review complete.
- **Decision:** Keep the current development path limited to synthetic data. Personal-content use remains NO-GO under the Phase 7 release gate.
- **Evidence:** `PHASE8_PRIVACY_IMPACT_REVIEW.md` maps browser, API, local-provider, model-file, and logging flows and records application-level retention and deletion boundaries.
- **Open privacy conditions:** Verify Ollama cloud-disabled state on the actual host, close Phase 7 host protection and backup/recovery gaps, and review operational logging before considering real personal content. No live host or provider check was performed for this task.
- **Next:** P08-C04 security threat review.

## 2026-12-29 — P08-C04 security threat review

- **Status:** Source-and-document threat review complete.
- **Decision:** Continue with synthetic-data provider work and keep personal-content, hosted, and external-action capabilities behind their existing gates.
- **Evidence:** PHASE8_SECURITY_THREAT_REVIEW.md records assets, trust boundaries, current controls, residual risks, and proposed synthetic security scenarios. No live penetration test or host/provider verification was performed.
- **Next:** P08-C05 measurable acceptance checks.

## 2026-12-29 — P08-C05 measurable acceptance criteria

- **Status:** Acceptance criteria documented for the current local provider and future gated capabilities.
- **Decision:** Reuse the owner-approved quality thresholds for the 12-case synthetic screen. Keep latency and availability pass targets open until the project owner chooses them.
- **Evidence:** PHASE8_ACCEPTANCE_CRITERIA.md separates measurable criteria from PASS, PARTIAL, NOT RUN, and OWNER DECISION evidence states.
- **Boundary:** This task defines how to evaluate implementation and provider behavior. It does not claim live security, runtime, device, provider, or offline-parity checks passed. Personal-content use remains NO-GO.
- **Next:** P08-C06 implementation notes and references.

## 2026-12-29 — P08-C06 implementation notes and references

- **Status:** Complete as documentation and reference review.
- **Decision:** Maintain an implementation-to-evidence cross-reference and consult current official provider/platform documentation when relevant behavior changes.
- **Evidence:** `PHASE8_IMPLEMENTATION_NOTES_AND_REFERENCES.md` links source areas and internal records to the Ollama API, FastAPI, Pydantic, Python async, browser CORS, and OWASP API security references.
- **Boundary:** Current Ollama cloud behavior through a local signed-in server means loopback settings and model-tag validation alone do not establish local-only runtime behavior. Fresh runtime/route verification remains required. No live test or runtime setting change occurred. Personal-content use remains NO-GO.
- **Next:** P08-C07 subsequently completed the failure and recovery review. P08-C08 completion evidence and lessons is next.

## 2026-12-29 — P08-C07 failure and recovery review

- **Status:** Complete as a source, test, and documentation review.
- **Decision:** Keep automatic retries and provider fallback disabled. Treat uncertain completion conservatively and require user-initiated new attempts.
- **Evidence:** `PHASE8_FAILURE_AND_RECOVERY_REVIEW.md` documents current error paths and test scope, and identifies prompt-recovery, request-idempotency, ambiguous 409, stale-conversation, and retryable-field gaps. The focused API suite passed 81 synthetic tests, and the focused browser cancellation scenario passed once in installed Chrome.
- **Boundary:** No code was changed. The bundled Chromium executable was unavailable, so the focused browser test used installed Chrome and the full browser matrix was not run. These gaps block exactly-once, transparent automatic retry, and production-grade recovery claims, but they do not block the next governance record. Personal-content use remains NO-GO.
- **Next:** P08-C08 completed phase evidence and lessons. The Phase 8 planned task list is complete, and Phase 9 is next in sequence.

## 2026-12-29 — P08-C08 completion evidence and lessons

- **Status:** Complete as the final planned Phase 8 tracker task.
- **Decision:** Record all 26 planned Phase 8 tasks complete and keep phase sequence readiness separate from product-release readiness. No separate Phase 8 exit approval task is in the tracker.
- **Evidence:** `PHASE8_COMPLETION_EVIDENCE_AND_LESSONS.md` consolidates implementation and governance outputs, synthetic/source evidence, and follow-up owners. The tracker shows 26/26 Phase 8 tasks complete.
- **Boundary:** Current runtime/cloud state, full offline parity, live security, owner performance targets, recovery follow-ups, and Phase 7 personal-content safeguards remain open. Hosted, paid, account, personal-content, and tool-execution use are not authorized.
- **Next:** Phase 9 is next in sequence. It remains unstarted until the owner asks to begin work. Product-release gates remain open.

## 2026-12-29 — P09-01 productivity priorities

- **Status:** Complete as an owner-approved planning decision.
- **Decision:** Prioritize tasks and reminders first, daily planning second, and read-only calendar support third.
- **Boundary:** This does not select a service, API, storage target, account, or permission scope, and does not authorize personal-content processing or external writes.
- **Next:** P09-02 selects the first calendar or task integration target.

## 2026-12-29 — P09-02 first integration target

- **Status:** Complete as an owner-approved scope decision.
- **Decision:** Start with A.R.C.H.I.E.-managed local tasks and reminders. Defer Google or other external account connections.
- **Evidence:** `PHASE9_INTEGRATION_TARGET.md` records the decision and the reviewed Google Tasks API scope and due-date limitations.
- **Boundary:** No account, live service, personal task data, notification, offline behavior, sync, or persistence behavior was tested or enabled. Existing personal-content release restrictions remain in force.
- **Next:** P09-03 reviews future-service APIs and permission scopes without connecting an account.

## 2026-12-29 — P09-03 API and permission scope review

- **Status:** Complete as an official-documentation review.
- **Evidence:** `PHASE9_API_AND_PERMISSION_SCOPE_REVIEW.md` maps the current local target and candidate future Google Calendar and Google Tasks scopes.
- **Boundary:** No exact OAuth scope set is selected for implementation. No account, credential, token, live API, or personal data was used.
- **Next:** P09-04 designs connection and revocation behavior for a future approved service.

## 2026-12-29 — P09-04 OAuth connection and revocation design

- **Status:** Complete as a provider-neutral design.
- **Evidence:** `PHASE9_OAUTH_CONNECTION_AND_REVOCATION_DESIGN.md` records the proposed code-with-PKCE flow, consent, token handling prerequisites, disconnect behavior, and failure cases.
- **Boundary:** No client, credentials, account, token, service connection, live API request, or personal content was used. The exact client type and token store remain future implementation decisions.
- **Next:** P09-05 defines read and write operations separately.

## 2026-12-29 — P09-05 read/write action boundaries

- **Status:** Complete as an authorization design.
- **Evidence:** `PHASE9_READ_WRITE_ACTION_BOUNDARIES.md` separates task/reminder reads, plan preparation, local writes, notifications, and future external service operations.
- **Decision:** An explicit, unambiguous user command can authorize one reversible local change. Destructive, bulk, ambiguous, and future external changes require preview/confirmation or clarification as specified. Model proposals cannot grant authority.
- **Plan alignment:** Remaining Phase 9 task descriptions were ordered to match the approved tasks/reminders → daily planning → read-only calendar sequence. No later task was completed by this adjustment.
- **Next:** P09-06 local task/reminder data and offline design.

## 2026-12-29 — P09-06 local task/reminder data and offline design

- **Status:** Complete as a synthetic-only data and behavior design.
- **Evidence:** `PHASE9_LOCAL_TASK_REMINDER_DATA_AND_OFFLINE_DESIGN.md` proposes owner-scoped Task and Reminder records and describes local-only offline behavior and limitations.
- **Boundary:** Existing SQLite/SQLAlchemy is a candidate foundation only. Encryption, key protection, retention, backup scope, recovery, notifications, sync, and runtime behavior remain unimplemented or unverified. No real task data or schema was created.
- **Next:** P09-07 local task read/write workflow.

## 2026-12-29 — P09-07 synthetic task workflow boundary

- **Status** Complete as a fixed-fixture workflow preview.
- **Decision** Keep this task limited to reading three fixed synthetic records and changing their active/completed status. Custom titles, notes, due dates, personal content, and persistent writes remain out of scope while the personal-content gate is NO-GO.
- **Evidence** `PHASE9_LOCAL_TASK_READ_WRITE_WORKFLOW.md` records the UI and local API behavior, session isolation, revision checks, and test evidence.
- **Boundary** The preview is in-memory and resets at session revocation or API restart. Encryption, owner authentication for real data, durable recovery, idempotency, notifications, backups, and offline parity remain unverified. P09-11 and P09-C07 cover duplicate and ambiguous-write handling before reliability claims.
- **Next** P09-08 reminder workflow and confirmation, under the same synthetic-only limit.

## 2026-12-30 — P09-10 time-zone and recurrence rules

- **Status:** Complete as a design proposal.
- **Decision:** Separate date-only values, one-time instants, and recurring local-time intent. Require explicit zone and ambiguity handling rather than silently guessing a time zone, daylight-saving occurrence, or month-end date.
- **Evidence:** `PHASE9_TIME_ZONE_AND_RECURRENCE_RULES.md` records supported recurrence families, local-time semantics, daylight-saving policies, time-zone database updates, missed-occurrence behavior, confirmation requirements, and release prerequisites. It references RFC 5545 and the IANA Time Zone Database.
- **Boundary:** This task creates no recurrence code, persistent data, notification, account access, or personal-content workflow. Owner review is required before implementing these proposed rules. Encryption/key protection, backup/recovery, notification delivery, and real offline operation remain open release gates.
- **Next:** P09-11 duplicate and conflict handling.

## 2026-12-30 — P09-11 duplicate and conflict handling

- **Status:** Complete as a design proposal.
- **Decision:** Treat retries of the same write separately from user requests for similar records. Reuse a scoped operation key for retrying the same action, return the original result on a same-key/same-payload replay, reject changed-payload key reuse, and fail stale revisions without automatic merge or last-write-wins.
- **Evidence:** `PHASE9_DUPLICATE_AND_CONFLICT_HANDLING.md` records the current demo behavior, proposed idempotency receipts, duplicate review, stale-edit response, privacy limits, and recovery prerequisites. It references RFC 9110 and the active IETF Idempotency-Key draft.
- **Boundary:** No idempotency code, persistent receipt, duplicate detector, notification, account, personal data, or offline behavior was implemented. Owner review is required before implementing the proposed rules. P09-C07 remains responsible for failure, restore, and ambiguous-outcome verification.
- **Next:** P09-12 source attribution for productivity answers.

## 2026-12-30 — P09-12 source attribution in productivity answers

- **Status:** Complete for the synthetic daily planning demo.
- **Decision:** Attribute each planned task and reminder to its known synthetic source collection. Show its record reference and source revision beside the item. Keep source provenance separate from the fixed-order rationale.
- **Evidence:** `PHASE9_SOURCE_ATTRIBUTION.md` records the source contract and limitations. The daily plan API returns explicit labels, and the browser displays the label, record reference, and revision for tasks and reminders.
- **Boundary:** Attribution covers only the in-memory synthetic task and reminder demos. No external account, model-generated answer, real personal content, timestamp freshness, or durable revision history is represented. Personal-content use remains NO-GO.
- **Next:** P09-13 read-only calendar planning, subject to the documented source and permission gates.

## 2026-12-30 — P09-13 synthetic read-only calendar workflow

- **Status:** Complete as a synthetic preview only.
- **Decision:** Exercise read-only calendar browsing with two fixed UTC sample events behind the temporary local session. Keep the display explicitly synthetic, attributed, and free of event write controls.
- **Evidence:** `PHASE9_READ_ONLY_CALENDAR_DEMO.md` records the route, fixed event fixtures, UTC display policy, and release boundary. API and browser tests cover authentication, source attribution, read-only behavior, and no provider connection.
- **Boundary:** No Google or other account, OAuth token, personal event, model, or external service was accessed. The demo does not establish provider security, event freshness, or online/offline parity. Personal-content use remains NO-GO.
- **Next:** P09-14 external connection status and reconnect behavior. Any live provider work remains separately gated.

## 2026-12-30 — P09-14 connection status and reconnect preview

- **Status:** Complete as a provider-neutral preview only.
- **Decision:** Show the current build state as not connected. Provide an expandable explanation of the future reconnect safeguards without creating a simulated connected state or sending a provider request.
- **Evidence:** `PHASE9_CONNECTION_STATUS_AND_RECONNECT_PREVIEW.md` defines status meanings and reconnect requirements. The Integrations screen shows the disconnected state and clearly labeled preview steps. A browser test confirms the preview sends no Google request.
- **Boundary:** No provider state check, OAuth transaction, account, credential, permission, token, or personal content was used. Real connection and reconnect remain unimplemented and gated.
- **Next:** P09-15 permission review and disconnect controls, still without enabling a live account connection.

## 2026-12-30 — P09-15 permission review and disconnect preview

- **Status:** Complete as a provider-neutral preview only.
- **Decision:** Show no granted permissions when no service is connected. Keep disconnect unavailable, and describe the future least-privilege permission review and local/provider revocation distinction.
- **Evidence:** `PHASE9_PERMISSION_REVIEW_AND_DISCONNECT_PREVIEW.md` defines the review and disconnect requirements. Browser coverage checks the empty permission state, disabled disconnect control, and absence of provider requests.
- **Boundary:** No permission request, connection, credential, provider revocation, local data deletion, or personal content was used.
- **Next:** P09-16 expired-token behavior, still without a live provider connection.

## 2026-12-30 — P09-16 expired-token behavior preview

- **Status:** Complete as a synthetic provider-neutral preview only.
- **Decision:** Treat only a definitive trusted provider response as expiry or revocation. Treat timeout/outage as unknown status, fail closed, and never silently retry or reconnect.
- **Evidence:** `PHASE9_EXPIRED_TOKEN_BEHAVIOR_PREVIEW.md` records the response categories and redacted logging requirements. Browser coverage verifies the preview and absence of provider requests.
- **Boundary:** No real provider token existed or was tested. No account, provider request, or personal content was used.
- **Next:** P09-17 missing and malformed calendar data, using synthetic fixtures only until a provider is separately approved.
