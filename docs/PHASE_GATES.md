# Phase Gates and Dependencies

## Purpose

This checklist records phase predecessor evidence, entry/exit checks, and dependencies. It does not authorize paid services, external account access, public deployment, or release, and it does not close owner decisions that remain open.

## Phase 1 product-planning review

### Outputs available

- Owner-confirmed overall scope includes all six required capability areas.
- Owner-confirmed first direction is a desktop or web conversation using active-conversation context, without persistent memory or external actions.
- Product goals, use-case drafts, proposed release sequence, SRS, and draft v0.1 acceptance checks are recorded.
- Current and frequently used apps are recorded for later workflow discussions. No app integration is selected for v0.1.
- Privacy data flow and draft security threats are recorded, including known provider and deployment boundaries.
- Open decisions identify who decides and when each decision must be closed.

### Remaining design inputs for architecture

The owner-confirmed product direction and planning inputs are recorded. These are architecture/release details, not missing Phase 1 confirmations:

- Define a representative v0.1 conversation workflow and browser support matrix before implementation testing.
- Design and test how every in-scope capability can work offline. The feature-parity requirement is confirmed, while the local model/data approach remains unvalidated.
- Choose local inference runtime/model and test hardware, latency, quality, model licensing, and browser-to-local API safety.
- Review hosted-provider data handling before sending real personal context. No hosted provider is selected.
- Discuss a spending limit before enabling paid providers or infrastructure. No monthly limit is set for now.
- Set response-time/availability targets after a baseline and review acceptance sample sizes with the owner.

### Phase 1 exit assessment

**Assessment:** Phase 1 planning is complete based on the owner-confirmed product direction and recorded planning inputs. Architecture choices and implementation details remain for Phase 2. This gate does not approve paid services or an unreviewed implementation design.

## Phase 2 architecture entry and exit checks

| Check                                                                                                                | Entry or exit         | Evidence required                                                                                                                                                |
| -------------------------------------------------------------------------------------------------------------------- | --------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Keep the six required capability areas in the product scope.                                                         | Entry                 | Architecture options preserve a path for each area, even if v0.1 implements only conversation.                                                                   |
| Maintain the v0.1 boundary of active-conversation context with no app-managed persistent memory or external actions. | Entry                 | Data-flow and component diagrams show no memory store or integration/action connector for v0.1.                                                                  |
| Design the confirmed browser-based web client against owner workflow, accessibility, privacy, cost, and maintenance. | Before implementation | Written design with trade-offs and supported environment assumptions. Native Windows is not needed for the initial client.                                       |
| Compare local, hosted, and hybrid deployment approaches against the confirmed online/offline requirement.            | Before selection      | See `docs/ARCHITECTURE_OPTIONS.md`; the owner requires all functionality to work online and offline. Define and verify local implementation for each capability. |
| Use the implementation references and open questions as comparison inputs.                                           | Before selection      | See `docs/IMPLEMENTATION_NOTES.md`; record the chosen path and evidence in an architecture decision record.                                                      |
| Compare provider/deployment approaches without sending real personal data during evaluation.                         | Before selection      | Data-flow, cost, retention, credential, and access-control comparison.                                                                                           |
| Define system context and trust boundaries for online and offline paths.                                             | Exit                  | See `docs/SYSTEM_CONTEXT.md`; verify data-flow assumptions against the selected deployment before implementation.                                                |
| Define versioned API conventions and normalized error responses.                                                     | Exit                  | See `docs/API_CONVENTIONS.md`; contract tests cover success, streaming, auth, limits, cancellation, and errors.                                                  |
| Create architecture and data-flow diagrams.                                                                          | Exit                  | See `docs/ARCHITECTURE_DIAGRAMS.md`; check all trust boundaries against routing, memory, and authorization notes.                                                |
| Record architecture decisions and rejected alternatives.                                                             | Exit                  | See `docs/ARCHITECTURE_DECISION_RECORD.md`; unresolved choices remain assigned with closure points.                                                              |
| Define authentication and conversation-session flows for local and remote modes.                                     | Exit                  | See `docs/AUTH_SESSION_FLOWS.md`; validate the selected local endpoint and remote access controls before release.                                                |
| Define configuration and secret-handling boundaries.                                                                 | Exit                  | See `docs/CONFIGURATION_SECRETS.md`; verify browser assets and logs contain no secret material.                                                                  |
| Define deny-by-default authorization and delegated-agent boundaries.                                                 | Exit                  | See `docs/AUTHORIZATION_MODEL.md`; enforce checks at trusted API/tool boundaries.                                                                                |
| Define future tool execution and explicit approval flow.                                                             | Exit                  | See `docs/TOOL_EXECUTION_APPROVAL.md`; test confirmation binding, revocation, and duplicate-action handling.                                                     |
| Map future external-integration data flows and offline boundaries.                                                   | Exit                  | See `docs/INTEGRATION_DATA_FLOWS.md`; validate a concrete service workflow before adapter implementation.                                                        |
| Define a provider-neutral inference contract for local and hosted routes.                                            | Exit                  | See `docs/INFERENCE_PROVIDER_ABSTRACTION.md`; adapters pass contract tests without exposing provider SDK types.                                                  |
| Define active conversation context lifecycle and session isolation.                                                  | Exit                  | See `docs/CONVERSATION_CONTEXT.md`; reset, route, and cross-session cases pass.                                                                                  |
| Define storage boundaries for temporary context, diagnostics, credentials, and future memory.                        | Exit                  | See `docs/MEMORY_BOUNDARIES.md`; verify no v0.1 conversation persistence or content caching.                                                                     |
| Review privacy impact of the Phase 2 architecture.                                                                   | Exit                  | See `docs/PHASE2_PRIVACY_REVIEW.md`; revisit when provider, deployment, or integrations are selected.                                                            |
| Review Phase 2 architecture security threats and trust boundaries.                                                   | Exit                  | See `docs/PHASE2_SECURITY_REVIEW.md`; implementation-level tests remain required before release.                                                                 |
| Draft the logical data model for active sessions and future entities.                                                | Exit                  | See `docs/LOGICAL_DATA_MODEL.md`; verify v0.1 entities remain ephemeral.                                                                                         |
| Define device synchronization policy across desktop, mobile, and wearable phases.                                    | Exit                  | See `docs/DEVICE_SYNCHRONIZATION.md`; verify v0.1 conversation content is not synchronized.                                                                      |
| Define explicit online/offline request routing and fallback behavior.                                                | Exit                  | See `docs/REQUEST_ROUTING.md`; verify no silent local-to-hosted route changes.                                                                                   |
| Compare client and server responsibility boundaries.                                                                 | Before selection      | See `docs/CLIENT_SERVER_BOUNDARIES.md`; choose only after the owner defines offline needs and client preference.                                                 |
| Show how v0.1 acceptance checks can be tested.                                                                       | Exit                  | Test strategy maps each acceptance area to a feasible test method and evidence.                                                                                  |
| Record unresolved owner decisions and their impact.                                                                  | Exit                  | Updated decision register with no silent assumptions.                                                                                                            |
| Define measurable Phase 2 architecture acceptance criteria.                                                          | Exit                  | See `docs/PHASE2_ACCEPTANCE_CRITERIA.md`; implementation evidence and owner review of proposed numeric limits remain required.                                   |
| Review failure and recovery behavior across request, stream, session, and route boundaries.                          | Exit                  | See `docs/PHASE2_FAILURE_RECOVERY_REVIEW.md`; selected runtime/transport/provider tests remain required before release.                                          |
| Record Phase 2 completion evidence, lessons, and follow-up gates.                                                    | Exit                  | See `docs/PHASE2_COMPLETION_EVIDENCE.md`; documentation completion does not imply implementation or release readiness.                                           |

## Phase 2 completion assessment

Architecture planning evidence is consolidated in [`PHASE2_COMPLETION_EVIDENCE.md`](PHASE2_COMPLETION_EVIDENCE.md). The documented planning tasks can be marked complete while implementation-blocking decisions and tests remain open.

## Dependencies and current blockers

- Architecture exploration can proceed using options and documented assumptions.
- Selecting a final client architecture depends on the initial workflow and client preference.
- Connecting a provider or sending personal content depends on provider review, data-handling decision, and credential design.
- Public or remote deployment depends on an access-control decision and corresponding threat review.
- Release sign-off depends on owner review of acceptance limits and results from the selected implementation.

## Phase 3 project initialization exit review

The predecessor inputs and Phase 3 dependencies were reviewed in [`PHASE3_SCOPE_REVIEW.md`](PHASE3_SCOPE_REVIEW.md). Product direction, Phase 2 architecture-planning evidence, stack baseline, repository conventions, locked dependencies, automated checks, clean-clone setup, privacy/security reviews, recovery guidance, and completion evidence are recorded. **Phase 3 project initialization is complete.** The tracker records 26 of 26 Phase 3 tasks complete and 78 of 390 project tasks complete.

Open decisions remain specific gates rather than general blockers. Phase 4 may begin with P04-01, limited to initializing the FastAPI application entry point without a provider, database, external account, deployment, or personal conversation data. P04-02 may add validated non-secret development settings. The representative workflow and supported environment must be defined before final interface/compatibility acceptance. Provider and spending decisions are required before hosted or paid use. Local runtime and hardware evidence are required before offline inference or parity claims. Authentication and local-origin protections are required before enabling local inference in a browser. Concrete workflows and permission reviews are required before connecting services or enabling agent/tool execution. No release-readiness or full-feature parity claim is made by this exit review.

## Phase 4 Core Backend scope review

Current scope, dependencies, and verification follow-ups are recorded in [`PHASE4_SCOPE_REVIEW.md`](PHASE4_SCOPE_REVIEW.md). **P04-01, P04-02, P04-03, P04-07, and P04-C02 are complete. P04-04 identity modeling, P04-05 ephemeral sessions, and P04-06 authorization/origin controls are complete under the owner-confirmed local-only access boundary. P04-08 request validation is complete at the protected response API boundary; P04-09 normalized errors is complete; P04-10 structured logging is complete; P04-11 request correlation IDs is complete; P04-14 repository/service boundaries and P04-17 local API authentication behavior and P04-18 bounded backend security/recovery review and P04-C03 current-boundary privacy review and P04-C05 backend acceptance criteria, P04-C04 current-boundary security review, and P04-C06 implementation notes, P04-C07 current-API failure/recovery review, and P04-C08 interim checkpoint evidence are complete.** The tracker reports 22 of 26 Phase 4 tasks complete and 100 of 390 project tasks complete. The cross-phase dependency audit found no completed task with an unresolved predecessor. Legacy phase-entry dependencies were mapped to completed review tasks, and the root task has no predecessor. P04-08 and P04-09 are complete. P04-09 normalizes validation, HTTP, origin, CORS preflight, and unexpected errors into safe envelopes. P04-10 emits allowlisted JSON metadata for API requests without request bodies, tokens, raw paths, or unstructured Uvicorn access logs. P04-11 carries one validated or generated UUIDv4 through API response headers, normalized error envelopes, CORS, and structured logs. P04-14 now separates response route, schema, and service ownership. P04-17 documents local-only API authentication behavior. Remote authentication remains deferred. The response service fails closed because inference remains unconfigured. Database connection and migration work remain deferred pending a database/data-retention decision. The P04-18 review identified a total request-body limit, now enforced at 128 KiB for API requests. P04-C05 defines measurable checks for current API behavior and separates deferred runtime acceptance. Inference/runtime testing remains a release gate. The P04-C03 privacy review must be reopened when the data flow changes. P04-C08 records the current checkpoint, and Phase 4 remains in progress because inference runtime selection and local-model evaluation are still gated. Database and remote rate-limiting work are outside the current persistence-free, loopback-only v0.1 scope.

P04-03 separates process-liveness and API-process readiness semantics, and P04-07 adds the initial `/api/v1/status` route group. In-process tests cover all three endpoints and OpenAPI registration. The owner confirmed a local-only, single-user v0.1 boundary, recorded in `DECISIONS.md`. P04-04 defines the local-owner identity, and P04-05 implements process-local sessions. P04-06 enforces active bearer sessions on session-bound routes and exact configured origins on session and state-changing API requests, with a restricted CORS policy. These controls do not isolate other processes running as the trusted local OS account. P04-08 attaches the tested request schema with provisional prompt limit to the protected `POST /api/v1/responses` route. Valid requests are not dispatched and return 503 because inference is unconfigured. P04-09 implements normalized error envelopes. A live loopback HTTP smoke check passed for `/health` and `/ready` on an isolated temporary port. Identity, authentication, session, database, migration, remote-exposure, provider, and personal-data work remain behind the owner decisions and privacy/security gates that control them. Root-doc CI formatting and automated secret/dependency scanning remain follow-ups before broader release use.

## Review rule

Update this checklist when scope, data flow, deployment exposure, integrations, or device targets change. A phase gate records evidence and unresolved dependencies. It does not imply that a future phase is implemented or released.
