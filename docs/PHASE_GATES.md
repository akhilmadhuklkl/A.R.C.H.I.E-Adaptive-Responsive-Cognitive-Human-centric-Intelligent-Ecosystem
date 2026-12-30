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

Current scope and evidence are recorded in [`PHASE4_SCOPE_REVIEW.md`](PHASE4_SCOPE_REVIEW.md) and [`PHASE4_COMPLETION_EVIDENCE.md`](PHASE4_COMPLETION_EVIDENCE.md). All 26 Phase 4 tracker tasks are complete for the local-only/no-personal-persistence boundary. P04-12 adds SQLite connection lifecycle support, P04-13 adds an empty Alembic baseline, and P04-15 applies a process-local request limit. No personal-data tables are enabled. P04-16 passed a live authenticated synthetic Qwen3 0.6B API request. Physical network-disabled verification remains open and blocks offline-parity claims.

The local API includes health/readiness, versioned status, process-local sessions, bearer authorization, exact local-origin checks, normalized errors, request IDs, content-free request logs, a 128 KiB API request-body cap, a local SQLite engine, migration infrastructure, and request limiting. `POST /api/v1/responses` remains disabled by default and can call the opt-in local Ollama adapter after authorization. No personal-data tables exist. P04-16 passed a live synthetic request. Physical network-disabled operation remains unverified.

## Phase 5 Assistant Intelligence scope review

The scope, dependency review, and governance completion evidence are recorded in [`PHASE5_SCOPE_REVIEW.md`](PHASE5_SCOPE_REVIEW.md) and [`PHASE5_COMPLETION_EVIDENCE.md`](PHASE5_COMPLETION_EVIDENCE.md). Phase 4 is complete for its recorded boundary. Phase 5 is 26/26 complete for the current local-only task scope, but Phase 5 exit remains **NO-GO**. A process-scoped test passed for one synthetic local API chat while external address ranges were blocked for the app processes; loopback health and inference passed, temporary rules were removed, and Wi-Fi remained enabled. The local model content identity and cancellation behavior were reviewed as recorded in the private project evidence. These checks do not establish whole-device offline behavior. Host protection, backup, and recovery remain unresolved, and the active runtime cloud setting must be verified before any personal-content use. No system settings were changed. Keep development synthetic-only until supported at-rest protection and an independent backup/recovery path are implemented and verified.

## Phase 5 host protection path

A supported host-level encryption path has not been selected or verified for this device. Any future option must be evaluated for compatibility, cost, recovery-key protection, and owner approval before a setting is changed. No paid upgrade, vendor contact, registry change, firmware change, or encryption action has been started.

## Review rule

Update this checklist when scope, data flow, deployment exposure, integrations, or device targets change. A phase gate records evidence and unresolved dependencies. It does not imply that a future phase is implemented or released.

## Final host backup and encryption check — 2026-12-24

The Phase 5 release gate remains **NO-GO**. Owner-provided host checks did not establish supported at-rest protection or an independent backup. The approved backup direction has not been verified as configured or actively syncing. No cloud backup or successful restore is verified.

Host-level encryption eligibility could not be established from the available evidence. No registry, firmware, Secure Boot, firewall, backup, or encryption settings were changed. No vendor request or paid upgrade was made or authorized.

The Phase 5 implementation and governance task rows remain 26/26 complete for the local synthetic scope. This count does not close the separate release gate. Keep synthetic-only use and do not start Phase 6 until an independent backup and supported at-rest protection are implemented and verified, including secure recovery-key handling.

## Owner decision and supported alternatives — 2026-12-24

No vendor contact was made. A separate backup destination and configured cloud backup were not verified. No independent backup destination is currently available or verified.

A compatible and owner-approved encryption path has not been identified and implemented. Phase 5 remains NO-GO for personal-content use. The project may remain synthetic-only while the separate engineering milestone and personal-content gate are tracked distinctly.

## Owner-approved Phase 5 synthetic-only closure — 2026-12-24

The owner approved closing Phase 5 for synthetic-only development. The 26 Phase 5 task rows are complete, so the project may proceed sequentially to Phase 6 using synthetic data only. This closes the Phase 5 engineering milestone for the current local-only evaluation boundary. It does not declare the product ready for real personal content and does not claim product-wide online/offline feature parity.

The personal-content release gate remains **NO-GO** until independent backup and supported at-rest protection are implemented and verified with safe recovery-key handling. No purchase, vendor contact, account sign-in, personal-data processing, or later-phase task was started.

## Phase 6 entry review — 2026-12-24

P06-01 through P06-18 and P06-C01 through P06-C08 are complete for the design/governance scope. Phase 5 is accepted as complete for synthetic-only development, with its personal-content safety gate still NO-GO and product-wide online/offline parity unverified. The existing authorization and tool-approval designs provide the predecessor rules for multi-agent work. Phase 6 continues using synthetic data only. P06-01 through P06-18 are complete, and Phase 6 is complete for its design/governance scope. Phase 7 has not started. No Phase 7 task was started. P06-C08 reset 17 prior Phase 12 completion markings to Backlog at the owner’s instruction and retained the artifacts for later review. P06-16 is a manual design-consistency review with no runtime or model evaluation. P06-17 and P06-18 are design-only recovery and prompt-injection reviews. P06-C02 records provisional decisions and open questions, P06-C03 reviews privacy impact, and P06-C04 records security threats and trust boundaries. P06-C05 records measurable design criteria and future-runtime safety gates, with no runtime checks claimed as passed. P06-C06 records implementation guidance and external references without selecting a protocol or dependency. P06-C07 reviewed twelve synthetic failure and recovery cases and clarified that uncertain external-operation outcome is separate from specialist task status. P06-C08 records the phase completion boundary and remaining implementation/release dependencies. No runtime behavior is claimed as verified. See `PHASE6_COMPLETION_EVIDENCE.md`. See `PHASE6_ACCEPTANCE_CRITERIA.md`, `PHASE6_IMPLEMENTATION_NOTES_AND_REFERENCES.md`, and `PHASE6_SCOPE_REVIEW.md`, `PHASE6_DECISIONS_AND_OPEN_QUESTIONS.md`, `PHASE6_PRIVACY_IMPACT_REVIEW.md`, `PHASE6_SECURITY_THREAT_REVIEW.md`, `PHASE6_ROUTING_EVALUATION.md`, `PHASE6_FAILURE_RECOVERY.md`, `PHASE6_PROMPT_INJECTION_REVIEW.md`, `PHASE6_SUPERVISOR_BOUNDARIES.md`, `PHASE6_CANDIDATE_SPECIALIST_ROLES.md`, `PHASE6_AGENT_IO_SCHEMAS.md`, `PHASE6_ROUTING_CRITERIA.md`, `PHASE6_CONTEXT_SHARING.md`, `PHASE6_DELEGATION_LIMITS.md`, `PHASE6_TIMEOUT_CANCELLATION.md`, `PHASE6_INTER_AGENT_MESSAGES.md`, `PHASE6_LOOP_PREVENTION.md`, `PHASE6_AGENT_PERMISSION_BOUNDARIES.md`, `PHASE6_CONSEQUENTIAL_ACTION_APPROVAL.md`, `PHASE6_TRACE_IDENTIFIERS.md`, `PHASE6_CONTENT_MINIMIZING_LOGS.md`, and `PHASE6_AGENT_BEHAVIOR_SCENARIOS.md`.

## Phase 7 entry and current status

Phase 7 Memory has started in sequential order after the Phase 6 design/governance scope reached 26/26 complete. P07-01 defines persistent memory and P07-02 defines proposed consent and opt-out behavior for synthetic planning only. P07-03 defines candidate memory categories and minimization rules. The Phase 5 personal-content gate remains NO-GO, so this phase must not store or process real personal information. Product-wide online/offline parity remains unverified. The prior Phase 12 tracker completion markings were reset to Backlog at the owner’s instruction, and their artifacts are retained for review when Phase 12 is reached. See `PHASE7_PERSISTENT_MEMORY_DEFINITION.md` and `PHASE7_CONSENT_AND_OPTOUT.md`.

## Phase 7 P07-02 completion and next task

P07-02 records the proposed consent and opt-out behavior in `PHASE7_CONSENT_AND_OPTOUT.md`. Persistent memory stays off by default, enabling requires an informed affirmative choice, and each proposed item is reviewed before it is saved. Turning memory off immediately stops new writes and retrieval. The design says that off is not deletion and requires a clear path to inspect and delete saved items. Uncertain consent state fails closed. These are design recommendations only. No personal-content processing or runtime change was authorized. P07-03 allowed memory categories and exclusions is next. Phase 7 remains synthetic-only under the inherited Phase 5 NO-GO personal-content gate.

## Phase 7 P07-03 completion and next task

P07-03 records a conservative proposed allowlist, exclusions, and data-minimization rules in `PHASE7_MEMORY_CATEGORIES_AND_MINIMIZATION.md`. Candidate items are narrow, non-sensitive, user-provided or user-confirmed, and still require P07-02 consent. The design excludes secrets, high-impact identity and financial data, sensitive or intimate information, precise location, third-party and child data, bulk histories, and unconfirmed inferences. Derived representations inherit the source restrictions, and uncertain classification fails closed. This is design work only. P07-04, define memory creation and update rules, is next. Phase 7 remains synthetic-only under the inherited Phase 5 NO-GO personal-content gate.

## Phase 7 P07-04 completion and next task

P07-04 defines creation and update preconditions in `PHASE7_MEMORY_CREATION_AND_UPDATE_POLICY.md`. A write requires verified consent, an eligible category, a continuing purpose, user-stated or user-confirmed wording, an exact preview, and affirmative approval. New facts and replacements remain concise. An existing approved value stays active until its replacement is approved, and the old version is excluded from retrieval after replacement. Ambiguous conflicts require clarification. Uncertain outcomes fail closed. This is a synthetic-only design with no runtime changes. P07-05, memory provenance and timestamps, is next. Phase 7 remains under the Phase 5 personal-content NO-GO gate.

## Phase 7 P07-05 completion and next task

P07-05 defines minimal provenance and timestamp semantics in `PHASE7_MEMORY_PROVENANCE_AND_TIMESTAMPS.md`. It records opaque item and owner-scope identifiers, category and purpose, origin kind, consent reference, revision, status, and separate timestamps for creation, approved update, user-asserted effective time, explicit re-confirmation, and supersession. Service record times are timezone-aware UTC. Client clocks cannot establish approval order, and uncertain ordering must not be presented as precise. Offline timestamp and synchronization policy remains open. This is synthetic-only design work. P07-06, user inspection of stored memories, is next. The personal-content gate remains NO-GO.

## Phase 7 P07-06 completion and next task

P07-06 defines an owner-facing memory inspection view in `PHASE7_USER_MEMORY_INSPECTION.md`. The owner can inspect retained records through an authenticated management view even while assistant memory use is off. The screen shows only user-relevant content, category, purpose, safe provenance, timestamps, and lifecycle state. It does not send the list to a model or reactivate assistant retrieval. Owner scope is checked by the trusted service, and incomplete or uncertain information is labeled without reconstruction. This is synthetic-only design work. P07-07, user editing and deletion of memories, is next. The personal-content gate remains NO-GO.

## Phase 7 P07-07 completion and next task

P07-07 defines owner edit, single-item delete, and delete-all flows in `PHASE7_MEMORY_EDIT_AND_DELETE_CONTROLS.md`. Edits require verified owner scope, consent, category eligibility, preview, fresh approval, and revision checks. Deletion stays available while memory use is off, blocks assistant retrieval immediately, and remains pending until all declared in-scope copies are verified removed. Offline devices, unavailable backups, and out-of-scope provider records prevent broad completion claims. Retention, purge timing, and deletion tests remain later dependencies. This is synthetic-only design work. P07-08, retention and expiry behavior, is next. The personal-content gate remains NO-GO.

## Phase 7 P07-08 completion and next task

P07-08 defines finite memory retention in `PHASE7_MEMORY_RETENTION_AND_EXPIRY.md`. The owner approved the 365-day maximum from creation or the latest explicit item-specific confirmation. A generic in-app reminder 30 days before expiry remains proposed and unapproved. Use and inspection do not extend retention. Expiry immediately blocks assistant retrieval and starts deletion across declared copies. P07-14 now proposes backup purge windows, pending owner approval and runtime verification. Completed deletion cannot be claimed while backups are unverified. This is synthetic-only design work. P07-09, conversation-history retention, is next. The personal-content gate remains NO-GO.

## Phase 7 P07-09 completion and next task

P07-09 defines saved conversation history separately from memory in `PHASE7_CONVERSATION_HISTORY_RETENTION.md`. Current v0.1 conversation turns remain ephemeral under the existing 30-minute inactivity/session/process lifecycle. Future saved history is off by default and requires an explicit per-conversation save action. The proposed saved-history period is 90 days with a generic in-app reminder 14 days before expiry. Reading or using history does not extend retention or supply it to the assistant. The proposed values need owner approval before implementation, and backup purge timing remains a P07-14 dependency. P07-10 through P07-12 have since completed. Phase 7 remains synthetic-only under the personal-content NO-GO gate.

## Phase 7 P07-10 completion and next task

P07-10 defines a pre-filtered retrieval strategy in `PHASE7_MEMORY_RETRIEVAL_AND_RANKING.md`. Only owner-authorized, consent-valid, approved current, active, unexpired items with matching purpose and scope can be ranked. Direct owner selection and purpose/scope fit lead the ordering, conflicts require clarification, and saved history is excluded from automatic retrieval. A maximum of three memory items per request is provisional. P07-11 manually applied the strategy to 13 synthetic cases, matched all 13 expected actions, and found zero ineligible retrievals. The evaluation resolved the over-cap behavior by requiring a pause and owner choice rather than a potentially misleading partial result. This is design evidence only. P07-12 has since completed. The personal-content gate remains NO-GO.

## Phase 7 P07-12 completion and next task

P07-12 defines trust boundaries in `PHASE7_UNTRUSTED_CONTENT_BOUNDARY.md`. Approved memory text and all user, model, document, integration, tool, agent, and derived content remain untrusted data. They cannot change trusted policy, consent, routes, permissions, or approval state, and content alone cannot dispatch tools or external actions. Twelve synthetic threat scenarios have explicit expected safe behavior. This is design evidence only, with no runtime or detector tested. P07-13 has since completed. The personal-content gate remains NO-GO.

## Phase 7 P07-13 completion and next task

P07-13 defines owner-scoped least privilege in `PHASE7_MEMORY_ACCESS_CONTROLS.md`. A trusted authenticated session supplies owner identity, each operation has a separate permission, and memory inspection stays distinct from assistant retrieval. Agents and tools have no ambient access, while expiry/deletion workers receive only narrow lifecycle privileges. Wrong-owner requests reveal no record existence, and uncertain authorization or lifecycle state fails closed without stale-cache fallback. Ten synthetic scenarios define future expected behavior. No memory endpoint, store, or runtime enforcement was added. P07-14 has since proposed protected storage and backup requirements. The destination and retention values still need owner approval and implementation evidence. The personal-content gate remains NO-GO.

## Phase 7 P07-14 completion and next task

P07-14 defines the future storage, key, backup, and restore requirements in `PHASE7_PROTECTED_STORAGE_AND_BACKUP.md`. Memory and its derivatives must be encrypted at rest, backup payloads encrypted before upload, and keys held separately from provider copies. Restore must verify integrity, owner scope, consent, expiry, and deletion tombstones before activation. Twelve synthetic failure cases define expected behavior. The proposed daily backup cadence, 24-hour recovery target, 30-day rolling retention, and 30-day purge window are not owner-approved settings and have not been implemented or tested. No cloud account or backup was configured. The recorded Windows host-level backup and encryption gap remains unresolved, so personal-content use remains NO-GO. P07-15 through P07-17 have since completed their design tasks. Runtime integration verification remains pending. P07-18 has since completed. P07-C01, review Phase 7 scope and dependencies, is next.

## Phase 7 P07-15 completion and next task

P07-15 defines stale and contradictory memory handling in `PHASE7_STALE_AND_CONTRADICTORY_MEMORY.md`. It separates scope differences and explicit approved replacements from unresolved conflicts, and prohibits resolution by recency, semantic score, repeated use, model confidence, or untrusted source text. Conflicting or materially uncertain items are withheld from retrieval, with owner clarification required when the answer or action depends on them. Fourteen synthetic cases have defined outcomes and a manual design consistency review. No runtime or personal data was used. P07-14 backup values remain proposed, and the Phase 5 personal-content gate remains NO-GO. P07-16 and P07-17 have since completed their design tasks. Runtime integration verification remains pending. P07-18 has since completed. P07-C01, review Phase 7 scope and dependencies, is next.

## Phase 7 P07-16 completion and next task

P07-16 defines dedicated content-free memory access evidence in `PHASE7_MEMORY_ACCESS_EVIDENCE.md`, separate from P06-14 operational logs. Its fixed event and field allowlist records only necessary authorization, lifecycle, and normalized outcome data. Raw memory, transcripts, prompts, secrets, direct identifiers, and arbitrary strings are prohibited. Fourteen synthetic cases were reviewed, including generic wrong-owner denial and fail-closed behavior when evidence storage is unavailable. The owner approved a 90-day default audit-event period and an absolute 180-day cap for narrowly scoped documented security investigations. Implementation and purge verification remain outstanding. No event store or runtime behavior was implemented or tested. P07-14 backup settings also remain proposed, so the Phase 5 personal-content gate remains NO-GO. P07-17 has since defined lifecycle verification across copies. Runtime testing remains pending. P07-18 has since completed. P07-C01, review Phase 7 scope and dependencies, is next.

## Phase 7 P07-17 completion and next task

P07-17 defines a synthetic verification plan in `PHASE7_DELETION_ACROSS_COPIES_VERIFICATION.md` for deletion and expiry across primary storage, revisions, indexes, embeddings, derivatives, caches, replicas, backups, restore staging, and P07-16 audit evidence. Eighteen cases specify observable outcomes for immediate suppression, partial failure, idempotent retry, offline devices, and restoration from old backups. The repository has no persistent memory, index, replica, or backup runtime, so no runtime integration test or actual deletion was performed. The P07-14 backup destination and purge settings remain proposed, and the host backup/encryption gate remains NO-GO for personal content. P07-18 has since completed. P07-C01, review Phase 7 scope and dependencies, is next.

## Phase 7 P07-18 completion and next task

P07-18 documents current memory limitations and planned owner controls in `PHASE7_MEMORY_LIMITATIONS_AND_CONTROLS.md`. It states that persistent personal memory is unavailable in the current application and distinguishes planned controls from implemented ones. It explains consent, exact item approval, inspection, correction, opt-out, deletion, retention, audit history, backup health, offline and provider limits, and honest pending/unavailable states. Twelve synthetic user journeys were reviewed. The README was updated with the current Phase 7 status and a link to this guide. No memory or UI feature was implemented. Backup and host-protection gates remain unresolved, so personal-content use remains NO-GO. P07-C01, review Phase 7 scope and dependencies, is next.

## Phase 7 P07-C01 completion and next task

P07-C01 reviewed the Phase 7 predecessor documents, approved-versus-proposed settings, and outstanding dependencies in `PHASE7_SCOPE_AND_DEPENDENCY_REVIEW.md`. The review confirms that the completed 18 tasks are design or synthetic evidence and that no persistent memory runtime or backup integration is implemented. The recorded host protection/recovery gap, unconfigured backup destination, absent runtime safeguards, and missing integration lifecycle evidence still block personal-content use and release claims. Those dependencies do not block sequential synthetic governance work. P07-C02 is next. No device, cloud account, runtime, or personal data was inspected or changed.

## Phase 7 P07-C02 completion and next task

P07-C02 consolidates confirmed values, open owner decisions, verification responsibilities, and their gating effects in `PHASE7_DECISIONS_AND_OPEN_QUESTIONS.md`. The 365-day active-memory maximum and 90-day/180-day audit-event periods remain approved design values. Saved-history settings, the memory reminder, backup provider and proposed operating values, the provisional retrieval cap, supported-device/offline scope, and category allowlist remain open product choices. Runtime architecture, host protection, recovery, purge, deletion, and restore evidence remain open verification work. No spending limit was set and no paid use was authorized. A cloud backup direction is noted, with no provider selected or configured. P07-C03 is next. Personal-content use remains NO-GO.

## Phase 7 P07-C03 completion and next task

P07-C03 reviews the proposed memory data flow and privacy risks in `PHASE7_PRIVACY_IMPACT_REVIEW.md`. It identifies overcollection, purpose drift, unauthorized access, provider disclosure, incomplete deletion or restore, audit leakage, device/key loss, and stale offline state as material risks. The design records include proposed controls, but none are established by runtime evidence. Provider and data-flow choices, owner decisions, host protection, and implementation/testing of consent, access, retention, deletion, backup, and restore remain open. The review uses repository records and synthetic scenarios only, with no legal-compliance claim. It permits P07-C04 synthetic security review. Personal-content use remains NO-GO.

## Phase 7 P07-C04 completion and next task

P07-C04 consolidates the Phase 7 security threat and trust-boundary review in `PHASE7_SECURITY_THREAT_REVIEW.md`. Threats include identity/scope spoofing, control-state tampering, false approval, disclosure, denial of service, instruction injection, retrieval oracles, stale copies, unsafe rendering, backup rollback, key/device compromise, audit abuse, route substitution, and metadata leakage. Existing safeguards are design requirements only. Runtime enforcement and security tests are absent, and host, provider, recovery, deletion, audit, and offline dependencies remain open. No blocker prevents P07-C05 synthetic acceptance work. Personal-content use and runtime-release claims remain NO-GO.

## Phase 7 P07-C05 completion and next task

P07-C05 defines measurable pass/fail checks in `PHASE7_ACCEPTANCE_CHECKS.md`. Critical behaviors require zero unsafe outcomes, all required deterministic cases passing twice before a future runtime gate is verified, and skipped, missing, timed-out, or inconclusive cases remain unverified. Coverage maps to consent, owner isolation, retrieval, untrusted content, minimization, audit retention, deletion, restore, offline behavior, provider routing, and failures. Owner-approved retention values are not presented as implemented. The retrieval cap and operational/performance numbers remain open. No runtime tests were run. P07-C06 is next. Personal-content use remains NO-GO.

## Phase 7 P07-C06 completion and next task

P07-C06 records implementation boundary notes and primary references in `PHASE7_IMPLEMENTATION_NOTES_AND_REFERENCES.md`. It maps the existing Next.js/React/TypeScript and FastAPI/Python baseline to future authentication, consent, authorization, retrieval, storage, cryptography, browser storage, logging, lifecycle, provider, and test responsibilities. It links current official framework, OWASP, and browser documentation as evaluation sources. It does not choose an authentication provider, database, model or backup provider, key store, device matrix, or deployment environment. No implementation or runtime verification occurred. P07-C07 synthetic failure and recovery review is next. Personal-content use remains NO-GO.

## Phase 7 P07-C07 completion and next task

P07-C07 defines failure and recovery behavior in `PHASE7_FAILURE_AND_RECOVERY_REVIEW.md`. It distinguishes unknown outcomes from durably accepted pending operations, requires fail-closed access when ownership, consent, provenance, or lifecycle is uncertain, and preserves immediate deletion suppression with pending status for unverified copies. Retries must be idempotent and repeat trusted authorization checks. Restore applies tombstones, current consent, owner scope, integrity, expiry, and key checks before activation. Numerical retry, timeout, queue, and backoff values remain undecided. No runtime recovery test was run. P07-C08 completion evidence and lessons are next. Personal-content use remains NO-GO.

## Phase 7 P07-C08 completion and exit decision

P07-C08 records the evidence and lessons for all 26 planned Phase 7 design/governance tasks in `PHASE7_COMPLETION_EVIDENCE_AND_LESSONS.md`. P07-C09 records the owner’s design decisions and separates the Phase 7 design handoff from the personal-content release gate. Current host protection, provider/account setup, runtime controls, backup/restore, and runtime acceptance evidence remain unverified. Personal-content use remains NO-GO. No later phase has started.

## Phase 7 P07-C09 exit-gate reconciliation

P07-C09 in `PHASE7_EXIT_GATE_RECONCILIATION.md` records the owner-approved saved-history policy, reminder timing, retrieval cap, candidate category scope, desktop-browser-first device scope, and OneDrive backup direction and values. The owner confirmed the Phase 7 design/governance exit. This is not a personal-content release approval. Current Windows host protection and OneDrive account readiness could not be verified. No account was connected or configured, and no backup or recovery test ran. The personal-content gate remains BLOCKED / NO-GO. Phase 8 has not started at the owner’s direction.

## Phase 8 AI tools and providers completion and release-gate status

P08-C01 is complete in `PHASE8_SCOPE_AND_DEPENDENCY_REVIEW.md`. Phase 7 design/governance exit is owner-confirmed, while the separate personal-content gate remains NO-GO. P08-01 is complete as a provider-neutral capability requirements list in `PHASE8_PROVIDER_CAPABILITIES.md`. P08-02 is complete as an official-source terms and data-setting review in `PHASE8_PROVIDER_TERMS_AND_DATA_REVIEW.md`. P08-03 is complete as a provider-neutral design contract in `PHASE8_PROVIDER_ADAPTER_INTERFACE.md`. P08-04 is complete for current local-provider configuration validation in `PHASE8_PROVIDER_CONFIGURATION_VALIDATION.md`. P08-05 implements local-only provider selection in `archie_api.provider_selection` and records its boundaries in `REQUEST_ROUTING.md`. P08-06 defines typed model capability metadata in `PHASE8_MODEL_CAPABILITY_METADATA.md`. P08-07 implements the local API timeout and no-automatic-retry policy in `PHASE8_TIMEOUT_AND_RETRY_POLICY.md`. P08-08 defines API throttling and provider quota handling in `PHASE8_RATE_LIMIT_AND_QUOTA_POLICY.md`. P08-09 implements bounded local provider health checks in `PHASE8_PROVIDER_HEALTH_CHECKS.md`. P08-10 adds response-level usage and cost provenance in `PHASE8_PROVIDER_USAGE_AND_COST_RECORDS.md`. P08-11 defines safe fallback rules in `PHASE8_MODEL_FALLBACK_RULES.md`. P08-12 adds bounded structured-output validation in `PHASE8_STRUCTURED_OUTPUT_VALIDATION.md`; the current Ollama provider capability remains unsupported. P08-13 defines and tests synthetic tool-call proposal compatibility in `PHASE8_TOOL_CALL_COMPATIBILITY.md`; no tool execution is enabled. P08-14 hardens current secret/error handling in `PHASE8_PROVIDER_SECRET_HANDLING.md`; there is no credential field or hosted account. P08-15 reviews the approved single-model quality baseline in `PHASE8_PROVIDER_QUALITY_EVALUATION.md`; multi-candidate comparison remains deferred. P08-16 reviews local latency observations and documents unknown operating cost in `PHASE8_LATENCY_AND_OPERATING_COST.md`. P08-17 records Ollama 0.40.25 historical smoke evidence and a 0.40.26 startup-log observation in `PHASE8_SUPPORTED_PROVIDER_VERSIONS.md`; a formal compatibility range and fresh 0.40.26 inference test remain unverified. P08-18 defines the provider integration change checklist in `PHASE8_PROVIDER_INTEGRATION_CHANGE_CHECKLIST.md`. P08-C02 records decisions and open questions in `PHASE8_DECISIONS_AND_OPEN_QUESTIONS.md`. P08-C03 completed the source-and-document privacy impact review in `PHASE8_PRIVACY_IMPACT_REVIEW.md`. P08-C04 completed the source-and-document security threat review in `PHASE8_SECURITY_THREAT_REVIEW.md`. P08-C05 completed measurable acceptance criteria in `PHASE8_ACCEPTANCE_CRITERIA.md`. P08-C06 completed implementation notes and references in `PHASE8_IMPLEMENTATION_NOTES_AND_REFERENCES.md`. P08-C07 completed the source, test, and documentation review in `PHASE8_FAILURE_AND_RECOVERY_REVIEW.md`. P08-C08 completed completion evidence and lessons in `PHASE8_COMPLETION_EVIDENCE_AND_LESSONS.md`. All 26 planned Phase 8 tasks are recorded complete. Phase 8 is complete, and Phase 9 is next in sequence. Phase 9 implementation has not started. Product release remains blocked by the separate unresolved gates below. No hosted provider or account is connected, no hosted request or paid use is authorized, and no monthly spending limit is set. Provider terms, privacy, security, configuration, and cost decisions remain assigned to their Phase 8 tasks. Tool calling may be evaluated with fake or synthetic tools only until permissions and execution are separately reviewed.

Phase 8 task completion does not mark hosted inference, paid use, account access, personal-content use, external tools, full offline parity, current-runtime compatibility, production-grade recovery, or live security as approved or verified. No separate owner-exit task is required for Phase 8. Begin Phase 9 only when the project owner asks to start it.

## Phase 9 P09-01 productivity priorities

P09-01 is complete as an owner-approved planning decision recorded in `PHASE9_PRODUCTIVITY_PRIORITIES.md`. The approved order is tasks and reminders first, daily planning second, and read-only calendar support third. P09-02 is next in sequence. This decision does not select a provider or account, authorize personal-content use, or clear the product-release gates.

## Phase 9 P09-02 first integration target

P09-02 is complete as an owner-approved scope decision. A.R.C.H.I.E.-managed local tasks and reminders are the first productivity target; Google or other external account connections are deferred. No account access, personal-content use, offline capability claim, or external write was authorized. P09-03 is next.

## Phase 9 P09-03 API and permission scope review

P09-03 is complete as an official-documentation review in `PHASE9_API_AND_PERMISSION_SCOPE_REVIEW.md`. The current local target uses no external API or OAuth scope. Future Google Calendar and Google Tasks scope candidates and public-app verification implications are documented. No account or service was connected. P09-04 is next.

## Phase 9 P09-04 OAuth connection and revocation design

P09-04 is complete as a provider-neutral design record in `PHASE9_OAUTH_CONNECTION_AND_REVOCATION_DESIGN.md`. No live client, account, token, service connection, or personal data was used. The design documents token-storage prerequisites, truthful disconnect outcomes, and the provider-wide effect of revocation. P09-05 is next.

## Phase 9 P09-05 read/write action boundaries

P09-05 is complete as a local task/reminder authorization design in `PHASE9_READ_WRITE_ACTION_BOUNDARIES.md`. It separates read, prepare, and write capabilities and sets confirmation requirements. The remaining Phase 9 implementation tasks are sequenced to match the owner-approved P09-01 priorities; no later task was marked complete. P09-06 is next.

## Phase 9 P09-06 local task/reminder data and offline design

P09-06 is complete as a synthetic-only design in `PHASE9_LOCAL_TASK_REMINDER_DATA_AND_OFFLINE_DESIGN.md`. It proposes owner-scoped local task and reminder records and documents offline limits, encryption/key requirements, backup and retention open items, and notification uncertainty. No schema, store, notification, account, or personal data was created. P09-07 is next.

## Phase 9 P09-07 synthetic task read/write workflow

P09-07 is complete as a fixed-fixture preview in `PHASE9_LOCAL_TASK_READ_WRITE_WORKFLOW.md`. The local API and browser view support reading three fixed sample tasks and changing only a sample task’s active/completed state. The routes require a temporary local session, reject extra task content, isolate temporary state per session, use expected revisions, and discard sample changes when the session is revoked. The API suite passed 218 tests, Ruff passed, and web typecheck and ESLint pass under the required Node 26.15.1 runtime. The two repository-wide Pyright findings were corrected in a verification follow-up, and the full repository Pyright check now reports zero errors. Focused API tests passed (49 tests), with Ruff passing on the changed files. The targeted task-demo browser test passed in installed desktop Chrome, but Playwright did not exit cleanly during teardown. The bundled Chromium binary is absent and the broader browser suite has no confirmed final result. The preview does not clear the release gate for real personal tasks. Persistence, encryption/key protection, idempotency and ambiguous-write recovery, retention, backups, notification behavior, and real offline operation remain open. Personal-content use remains NO-GO. P09-08 has since completed as a fixed-choice reminder preview with a separate explicit confirmation. Its API and browser checks passed, although the Playwright runner again did not exit cleanly after the focused Chrome test. Notification delivery is not implemented. P09-09 is next.

P09-09 is complete as a read-only daily planning preview in `PHASE9_DAILY_PLANNING_SYNTHETIC_DEMO.md`. The authenticated API reads fixed sample tasks and reminders, omits completed tasks, and returns an ordered proposal using a documented fixed demo sequence. It makes no changes and does not call a model or schedule notifications. The full API suite passed 226 tests; Ruff, full Pyright, web typecheck, and ESLint passed. The focused Chrome Playwright test passed and exited cleanly with loopback available to the local test server. Personal-content use remains NO-GO. P09-10 and P09-11 have since completed as design proposals. P09-12 has since added source attribution for the synthetic daily plan. P09-13 has since completed as a synthetic preview with no provider connection. P09-14 has since completed as a provider-neutral preview. P09-15 permission review and disconnect controls is complete as a provider-neutral preview; P09-16 expired-token behavior is complete as a synthetic preview; P09-17 missing and malformed calendar data is next.

## Phase 9 P09-10 time-zone and recurrence rules

P09-10 is complete as a design proposal in `PHASE9_TIME_ZONE_AND_RECURRENCE_RULES.md`. It separates date-only due dates, one-time instants, and recurring local-time intent. It requires a validated IANA time-zone identifier, explicit handling of daylight-saving gaps and repeated times, owner-selected month-end behavior, and review when updated time-zone rules change future occurrences. Missed notifications and unavailable local runtime behavior remain explicitly unguaranteed. No recurrence implementation, persistent data, notification, or personal content was used. The design needs owner review before implementation, and persistence, key protection, backup/recovery, notification, and real offline gates remain open. P09-11 and P09-12 have since completed. P09-13 has since completed as a synthetic preview with no provider connection. P09-14 has since completed as a provider-neutral preview. P09-15 permission review and disconnect controls is complete as a provider-neutral preview; P09-16 expired-token behavior is complete as a synthetic preview; P09-17 missing and malformed calendar data is next.

## Phase 9 P09-11 duplicate and conflict handling

P09-11 is complete as a design proposal in `PHASE9_DUPLICATE_AND_CONFLICT_HANDLING.md`. It distinguishes repeated network requests from similar but intentionally separate items, proposes scoped idempotency receipts for retries, and requires stale writes to fail and return for owner review. Candidate duplicates are warnings that the owner can resolve, not automatic deletion or merging. No durable idempotency, personal data, notification, account, or offline behavior was implemented. P09-12 has since added attribution labels for synthetic tasks and reminders in the daily-plan preview. P09-13 has since completed as a synthetic preview with no provider connection. P09-14 has since completed as a provider-neutral preview. P09-15 permission review and disconnect controls is complete as a provider-neutral preview; P09-16 expired-token behavior is complete as a synthetic preview; P09-17 missing and malformed calendar data is next. The personal-content release gate remains NO-GO.

## Phase 9 P09-12 productivity source attribution

P09-12 is complete for the synthetic daily planning demo in `PHASE9_SOURCE_ATTRIBUTION.md`. Each planned task and reminder carries a truthful synthetic source label, record reference, and source revision, which the browser shows beside the item. The fixed-order rationale remains separate from source provenance. The API suite passed 226 tests, Pyright reported zero errors, Ruff passed, and web typecheck and ESLint passed. The focused daily-plan browser test passed in Chrome desktop, although the Playwright process did not exit cleanly during teardown. No model, account, external source, or personal content was used. P09-13 has since completed as a synthetic calendar preview with no provider connection. P09-14 has since completed as a provider-neutral preview. P09-15 permission review and disconnect controls is complete as a provider-neutral preview; P09-16 expired-token behavior is complete as a synthetic preview; P09-17 missing and malformed calendar data is next. Personal-content use remains NO-GO.

## Phase 9 P09-13 synthetic read-only calendar workflow

P09-13 is complete as a synthetic read-only calendar preview in `PHASE9_READ_ONLY_CALENDAR_DEMO.md`. An authenticated local-session API returns two fixed sample events with explicit UTC times and source attribution. The browser displays them in UTC and states that no Google account or real calendar is connected. No event write controls are present. The full API suite passed 228 tests; Pyright reported zero errors; Ruff, web typecheck, and ESLint passed. The focused Chrome desktop browser test reported success, but Playwright did not exit cleanly during teardown. The repository runtime is Node 24.22.3 while the web project specifies Node 26.15.1. No personal data or external service was used. P09-14 has since completed as a provider-neutral preview. P09-15 permission review and disconnect controls is complete as a provider-neutral preview; P09-16 expired-token behavior is complete as a synthetic preview; P09-17 missing and malformed calendar data is next. Personal-content use remains NO-GO.

## Phase 9 P09-14 connection status and reconnect preview

P09-14 is complete as a provider-neutral preview in `PHASE9_CONNECTION_STATUS_AND_RECONNECT_PREVIEW.md`. The Integrations screen truthfully shows `Not connected` and offers an expandable, clearly labeled reconnect explanation. Only the no-connection state is current. No provider status request, OAuth flow, account, token, or personal content was used. Web typecheck and ESLint passed with the repository's Node 24.22.3 runtime warning. The focused Chrome desktop test reported success and observed no Google provider requests, but Playwright did not exit cleanly during teardown. P09-15 permission review and disconnect controls is complete as a provider-neutral preview; P09-16 expired-token behavior is complete as a synthetic preview; P09-17 missing and malformed calendar data is next. Real provider access remains separately gated, and personal-content use remains NO-GO.

## Phase 9 P09-14 connection status and reconnect preview

## Phase 9 P09-15 permission review and disconnect preview

P09-15 is complete as a provider-neutral preview in `PHASE9_PERMISSION_REVIEW_AND_DISCONNECT_PREVIEW.md`. It explains the permission details and disconnect behavior a future approved integration must expose. The current build has no connected service or permission grant, so disconnect is disabled and no provider action is available. Browser coverage verifies no Google provider request. No OAuth, account, token, permission grant, or personal content was used. P09-16 expired-token behavior is complete as a synthetic preview; P09-17 missing and malformed calendar data is next. Personal-content use remains NO-GO.

## Phase 9 P09-16 expired-token behavior preview

P09-16 is complete as a synthetic provider-neutral preview in `PHASE9_EXPIRED_TOKEN_BEHAVIOR_PREVIEW.md`. The UI distinguishes definitive expiry from network failure and preserves the actual not-connected state. A focused browser test checks the preview and confirms no Google request. No provider, account, token, or personal content was used, so real provider expiry handling remains unverified and gated. P09-17 missing and malformed calendar data is next. Personal-content use remains NO-GO.
