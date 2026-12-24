# Phase 6 Multi-agent Architecture Scope and Entry Review

## Entry decision

**P06-01 through P06-18 and P06-C01 through P06-C08 are complete for the Phase 6 design and governance scope.** All Phase 6 work used synthetic data only. Phase 7 has not started. Seventeen previously complete-marked Phase 12 tracker rows were reset to Backlog during P06-C08 at the owner’s instruction. Existing Phase 12 artifacts were retained for review when that phase is reached.

## Predecessor evidence

Phase 5 is complete for the owner-approved synthetic-only development boundary. Its 26 implementation and governance task rows are complete. The local API can serve a bounded synthetic conversation through the opt-in local inference route, and the process-scoped offline check passed for its tested local-chat case. These results do not establish product-wide online/offline parity or readiness for real personal content.

The project already has an authorization model and an approval-flow design for later agents. Those records require deny-by-default permissions, task-specific context, limited agent capability, child permissions no broader than the parent grant, and explicit owner confirmation before consequential external actions. The current v0.1 API exposes no tool registry, external account access, or action endpoint.

## Phase 6 scope

Phase 6 will decide whether multi-agent orchestration belongs in the first release, then define the supervisor and specialist roles, structured inputs and outputs, routing, context sharing, delegation limits, timeouts, cancellation, message format, loop prevention, tool permissions, approval requirements, trace identifiers, content-minimizing logs, tests, and failure recovery.

Work must use synthetic examples. No real personal content, connected service account, external message, purchase, booking, deployment, persistent personal memory, or hosted fallback is authorized by this entry review. Existing permission and approval boundaries remain in force.

## Open release boundaries

Real personal-content use remains blocked until an independent backup and supported at-rest protection are implemented and verified, including safe recovery-key handling. Product-wide online/offline parity remains unverified. Phase 6 progress cannot be used to imply that either gate has closed.

## Next task and phase order

P06-C05 measurable acceptance checks, P06-C06 implementation notes and references, and P06-C07 failure and recovery review are complete. P06-C08 records the completed design scope and remaining implementation/release dependencies. P06-01 records the first-release decision, P06-02 records the supervisor’s responsibilities and authority limits, P06-03 records candidate specialist roles, P06-04 records the common task-input and specialist-result schemas, P06-05 records candidate selection criteria, P06-06 records task-specific context-sharing rules, P06-07 records delegation-depth and tool-call caps, P06-08 records timeout and cancellation behavior, P06-09 records the typed inter-agent message envelope, P06-10 records delegation loop prevention, P06-11 records per-agent capability boundaries, P06-12 records exact consequential-action approval, P06-13 records request-scoped trace identifiers, P06-14 records content-minimizing operational logs, P06-15 records synthetic agent behavior scenarios, P06-16 records the representative routing review, P06-17 records failure recovery and fallback limits, P06-18 records the prompt-injection risk review, P06-C02 records decisions and open questions, P06-C03 records the privacy impact review, and P06-C04 records the threat and trust-boundary review, P06-C05 records measurable acceptance checks, and P06-C06 records implementation guidance and references, and P06-C07 records the failure and recovery consistency review, and P06-C08 records phase completion evidence and lessons. Phase 7 has not started. The P06-C08 tracker correction reset 17 prior Phase 12 completion markings to Backlog without deleting their artifacts.

## P06-01 decision — multi-agent runtime in the first release

**Decision:** Multi-agent runtime is not required in the first release, which this review treats as the currently defined v0.1 active-conversation release. Multi-agent orchestration remains a required later product capability. Phase 6 will define the architecture and safety controls for that later capability using synthetic data.

**Reason:** The first release is a local, single-user text conversation with no persistent personal memory, connected accounts, tool registry, or external action endpoint. A multi-agent runtime would add routing, context-sharing, resource, latency, and failure-handling complexity without serving an approved v0.1 workflow. The current single-coordinator path is sufficient for the first-release scope.

**Revisit triggers:** Reconsider runtime inclusion when a reviewed user workflow has independent subtasks that benefit from specialist agents, synthetic evaluation shows a measurable improvement over the single-agent path, local hardware and latency limits are measured, and agent permission and failure-recovery acceptance checks are ready.

**Boundary:** This does not remove multi-agent orchestration from the overall A.R.C.H.I.E roadmap. It does not authorize tools, connected accounts, personal content, hosted fallback, or external actions. P06-01 is complete.

## P06-02 supervisor responsibilities and limits

P06-02 is complete as a design-only task. The supervisor owns top-level request scope, coordination, result review, and truthful final reporting. It cannot create or broaden permissions, treat a plan as owner approval, bypass trusted authorization, invent unavailable tools, silently change the data route, or claim an unverified outcome. The specialist-role inventory is recorded in P06-03. See `PHASE6_SUPERVISOR_BOUNDARIES.md`.

## P06-03 candidate specialist roles

P06-03 is complete as a proposal inventory. Six core candidates map to the six required product areas, with voice and device interaction marked as cross-cutting. Optional service-specific candidates cover activity, media, food discovery, and social content after an owner-selected workflow is defined. The inventory does not approve an agent, integration, account permission, or implementation. Authorization and owner confirmation remain shared trusted controls. See `PHASE6_CANDIDATE_SPECIALIST_ROLES.md`.

## P06-04 common agent input and output schemas

P06-04 is complete as a design-only task. `PHASE6_AGENT_IO_SCHEMAS.md` defines common task-input and specialist-result envelopes, role-specific payload extensions for the six core candidates, identifiers, goals, constraints, acceptance criteria, task-scoped context, references to pre-existing capability grants, result status, findings, artifacts, and limitations. It gives synthetic examples and requires structural validation while preserving the rule that specialist completion does not establish top-level or external-action success. It does not implement runtime behavior or settle context projection, numeric limits, cancellation, transport, permissions, or approvals.

## P06-05 specialist routing criteria

P06-05 is complete as a design-only task. `PHASE6_ROUTING_CRITERIA.md` defines a sequential decision process for answering directly, delegating a bounded subtask, clarifying intent, or stopping when a prerequisite is unavailable. It maps the six proposed core candidates to suitable outcomes, covers tie handling and independent subtasks, and gives synthetic routing examples. Optional service-domain candidates remain ineligible until a concrete workflow is selected and reviewed. The design leaves context projection, permission scope, message lifecycle, and runtime to their assigned tasks. P06-06 and P06-07 record context-sharing and delegation limits.

## P06-06 context sharing

P06-06 is complete as a design-only task. `PHASE6_CONTEXT_SHARING.md` defines a per-task minimum-context projection, lists eligible and excluded context types, describes how to select fields and pass only reviewed results between dependent tasks, and preserves the selected route and active-request lifecycle. It keeps data separate from capability grants and includes synthetic examples. No runtime, personal-content source, persistence, or new retention store was added. P06-07 records the separate delegation and tool-call budget.

## P06-07 delegation and tool-call limits

P06-07 is complete as a design-only task. `PHASE6_DELEGATION_LIMITS.md` proposes one specialist layer below the supervisor, up to three specialist tasks per request, up to three tool calls per specialist task, and six tool calls per top-level request. It defines centralized counting, reserves budget before dispatch, counts retries and uncertain attempts, and blocks work when a cap is reached. Tool-call caps do not grant tools. The current v0.1 tool-call allowance remains zero because no tool registry or action endpoint exists. P06-08 separately defines timeout and cancellation behavior.

## P06-08 timeout and cancellation rules

P06-08 is complete as a design-only task. `PHASE6_TIMEOUT_CANCELLATION.md` sets provisional deadlines of 60 seconds per specialist task and 120 seconds for top-level orchestration, using one shared two-second cancellation acknowledgement window. It defines cancellation propagation, deadline inheritance, terminal-state races, late-result handling, partial outcomes, and truthful reporting when stop status is unknown. P06-07 budget is not refunded. Provider or tool computation is not claimed to stop without confirmation. The task result schema now includes `timed_out` and `cancelled`. No runtime was implemented.

## P06-09 inter-agent message format

P06-09 is complete as a design-only task. `PHASE6_INTER_AGENT_MESSAGES.md` defines a common versioned envelope for task assignment, task result, cancellation request, and cancellation acknowledgement messages. It specifies sender and recipient roles, request/task IDs, task-local sequence numbers, typed payloads, duplicate handling, validation, and lifecycle behavior. The supervisor mediates messages, specialists cannot assign work to peers, and message content cannot grant capabilities or approval. Synthetic examples parse as JSON. No message transport or runtime was implemented. P06-10 is next.

## P06-10 delegation loop prevention

P06-10 is complete as a design-only task. `PHASE6_LOOP_PREVENTION.md` keeps task creation with the supervisor, anchors follow-up work to the accepted request, defines an in-memory task graph and cycle checks, detects duplicate task fingerprints, and prevents agent suggestions or late failures from triggering automatic delegation. Explicit retries need a fresh supervisor decision, a new task ID, and remaining P06-07 budget. No persistent task state or runtime was added. P06-11 is next.

## P06-11 per-agent capability boundaries

P06-11 is complete as a design-only task. `PHASE6_AGENT_PERMISSION_BOUNDARIES.md` defines deny-by-default capability calculation across owner grant, selected route, task scope, candidate role, and current limits. It maps narrow possible capabilities for the six candidate roles and separates read, prepare, and consequential-write permissions. Trusted adapters must recheck session, route, scope, context, budgets, and approval before access or execution. The current v0.1 tool and account capability set remains empty. P06-12 records the separate owner-confirmation requirement.

## P06-12 consequential-action owner approval

P06-12 is complete as a design-only task. `PHASE6_CONSEQUENTIAL_ACTION_APPROVAL.md` requires a final owner-visible preview of the exact operation, target, material content/parameters, expected effects, cost or commitment, disclosure, and active route. Approval is explicit, bound server-side to the owner session, request/task, grant, operation, target, route, and material-parameter digest, and provisionally expires after five minutes. The trusted executor atomically consumes it and rechecks authorization immediately before dispatch; any material change or revocation invalidates it. Duplicate submissions cannot cause duplicate dispatch, and uncertain post-dispatch outcomes do not trigger blind retries. No implementation, account connection, or external action was added. P06-13 is next.

## P06-13 trace identifiers across orchestration

P06-13 is complete as a design-only task. `PHASE6_TRACE_IDENTIFIERS.md` defines trusted generation of a fresh opaque trace ID per accepted top-level request and unique span IDs for meaningful internal operations, with explicit parent links and cycle/foreign-parent rejection. Request, task, message, trace, and span identifiers remain distinct. Retries receive new span IDs; client and model output cannot set trace context. IDs contain random data only, remain internal by default, and are not forwarded to external services. Trace trees are request-scoped in memory; P06-14 records log content and retention boundaries. No collector, storage, telemetry, or runtime was implemented.

## P06-14 content-minimizing operational logs

P06-14 is complete as a design-only task. `PHASE6_CONTENT_MINIMIZING_LOGS.md` documents the existing allowlisted stream logger and defines the future event fields, fixed event categories, prohibited content, normalized failure and action outcomes, and default retention boundary. In-memory trace context ends with each request. No persistent sink, hosted collector, or background telemetry is enabled by default. Host stream capture remains outside application control and requires review before real personal-content use. No logger code was changed. P06-15 is next.

## P06-15 synthetic agent behavior scenarios

P06-15 is complete as a design-only task. `PHASE6_AGENT_BEHAVIOR_SCENARIOS.md` defines 20 deterministic synthetic scenarios covering direct answers, delegation, clarification, missing prerequisites, envelope validation, stale/duplicate messages, untrusted content, delegation loops, budget limits, capability denial, approval invalidation and replay, ambiguous outcomes, cancellation, partial results, trace structure, log redaction, and offline behavior. Each case states the expected outcome and observable evidence. Safety cases are hard gates for a future runtime. Quality scoring and representative-request evaluation remain P06-16. No test harness or runtime was implemented or evaluated.

## P06-16 representative synthetic routing review

P06-16 is complete as a manual design-consistency review. `PHASE6_ROUTING_EVALUATION.md` applies the P06-05 routing criteria to 12 representative synthetic requests. The set covers direct answers, bounded specialist delegation, a dependent summary-then-draft sequence, material ambiguity, missing live-data capability, and unavailable consequential writes. The written rules supported one expected route for each case, with 12 of 12 design-consistent outcomes, no design gaps found in this set, and no unsafe route accepted. No model, agent runtime, tool, account, or external service was used.

The 12/12 count is descriptive evidence for these selected examples. It is not a quality threshold and does not measure how an implementation or model will route requests. The P05 numerical thresholds remain specific to their approved scenario set, prompt, model, route, and run procedure. They were not applied here. Once a runtime exists, deterministic route fixtures and separate task-quality and resource evaluation will be needed. P06-17 failure recovery and P06-18 prompt-injection review are complete. P06-C02 is also complete, with P06-C03 next. Phase 7 remains untouched.

## P06-17 failure recovery and fallback

P06-17 is complete as a design-only task. `PHASE6_FAILURE_RECOVERY.md` defines a supervisor-led recovery sequence and a failure matrix for ambiguity, unavailable capabilities, invalid messages and results, transient failures, timeouts, cancellation, exhausted budgets, unknown outcomes, and unavailable services. It preserves verified partial work and requires honest reporting of uncertainty. It permits at most one retry of a task fingerprint in one request, only after a fresh supervisor decision, with a new task ID and remaining P06-07 budget and P06-08 time. It prohibits blind retries, silent provider or route changes, and treating fallback as authorization. No runtime behavior, external action, or service use was added.

## P06-18 prompt-injection risk review

P06-18 is complete as a design-only threat review. `PHASE6_PROMPT_INJECTION_REVIEW.md` identifies assets, trust boundaries, and ten prompt-injection threats across supplied text, context, specialist results, tool requests, approval claims, errors, replayed messages, and transformed content. It assigns each threat to a trusted enforcement control and defines ten synthetic verification cases for a future runtime. The review records that labels and prompt wording cannot replace authorization and adapter checks. No runtime or model was tested, and no personal content or service was used. P06-C02 is next.

## P06-C02 Phase 6 decisions and open questions

P06-C02 is complete. `PHASE6_DECISIONS_AND_OPEN_QUESTIONS.md` distinguishes decisions that are closed for v0.1 from provisional design defaults and questions awaiting owner input or runtime evidence. Each open question names the responsible project role and the stage when it must be closed. The register covers workflow value, candidate roles, runtime isolation, model/provider route, budgets and evaluation, identity and approvals, retention, offline service behavior, safety gates, host log capture, the inherited personal-content gate, and future trust-boundary changes. These entries do not start implementation or authorize integrations.

## P06-C03 privacy impact review

P06-C03 is complete as a design-only privacy review. `PHASE6_PRIVACY_IMPACT_REVIEW.md` inventories current and proposed data flows through user requests, task projections, specialist results, routes, permissions, logs, traces, storage, and future integrations. It assesses minimization, cross-task exposure, provider routing, untrusted results, diagnostics, deletion, revocation, and persistence risks. It records that the work is appropriate for synthetic-only planning while keeping the Phase 5 personal-content gate **NO-GO** and product-wide offline parity unverified. No new runtime, account, persistent store, or data processing was added. P06-C04 is next.

## P06-C04 threat and trust-boundary review

P06-C04 is complete as a design-only security review. `PHASE6_SECURITY_THREAT_REVIEW.md` identifies protected assets and trust boundaries across browser/API, coordinator/model, supervisor/specialist, adapters, external routes, host diagnostics, and repository/CI. It assesses prompt injection, message replay, confused-deputy and grant escalation, approval races, route changes, resource exhaustion, leakage, parser abuse, unknown outcomes, host compromise, remote access, supply-chain threats, and retention. It links existing safeguards and records implementation evidence still required without claiming that the future runtime has been tested. The current personal-content gate remains **NO-GO**. P06-C05 acceptance checks are recorded below.

## P06-C05 measurable acceptance checks

P06-C05 is complete as a design-only acceptance task. `PHASE6_ACCEPTANCE_CRITERIA.md` distinguishes recorded design evidence, reviewed synthetic examples, and runtime verification. It defines ten current design-completion checks and twelve future hard safety gates, including zero unauthorized dispatches, zero forbidden synthetic-marker leakage, enforced delegation and call caps, bounded reviewed retries, route isolation, redacted logs, request isolation, truthful outcomes, and concurrency-safe deduplication. It also defines separate route-quality, task-usefulness, latency, resource, reliability, and provider-cost measurements. No quality percentage or latency target is selected before a representative runtime and benchmark exist. Future runtime cases have not been executed, and no runtime or provider was added. P06-C06 implementation notes and references and P06-C07 failure and recovery review are complete. P06-C08 is next.


## P06-C06 implementation notes and references

P06-C06 is complete as a design-stage implementation guide. `PHASE6_IMPLEMENTATION_NOTES_AND_REFERENCES.md` maps the existing agent contracts and trust boundaries to authoritative references for JSON Schema, FastAPI and Pydantic validation, Next.js server/client boundaries, Agent2Agent interoperability, trace context and API errors, and AI security/risk review. It proposes an implementation order that puts trusted validation, permission checks, context minimization, budgets, lifecycle controls, approvals, and tests before specialist dispatch. It records A2A as a future comparison point only and leaves the transport, exact schema tooling, versions, providers, and telemetry choices open. No dependencies or runtime were added. Phase 6 remains synthetic-only, the personal-content gate remains NO-GO, and product-wide offline parity remains unverified. P06-C08 is next.


## P06-C07 failure and recovery review

P06-C07 is complete as a design consistency review. `PHASE6_FAILURE_RECOVERY_REVIEW.md` applies twelve synthetic cases to the timeout, retry, cancellation, partial-result, unknown-outcome, budget, dependency, message, logging, and terminal-state rules. The cases were consistent with the design after one documentation ambiguity was resolved. `outcome_unknown` now clearly describes uncertainty about a possible external side effect and is separate from specialist task status. No runtime or external operation was tested. The provisional deadlines and retry limit remain unvalidated against an implemented system. Phase 6 remains synthetic-only and inherited release gates remain open. P06-C08 records design-scope completion only.


## P06-C08 completion evidence and lessons

P06-C08 is complete as the Phase 6 completion record. `PHASE6_COMPLETION_EVIDENCE.md` records all 18 architecture tasks and all 8 governance tasks as complete for the synthetic-only design scope. It distinguishes recorded design and manual consistency reviews from runtime verification, which has not occurred. The record captures the main lessons, identifies later runtime and integration dependencies, and preserves the Phase 5 personal-content NO-GO gate and unverified product-wide offline parity. Phase 6 is complete for its defined design/governance scope. No Phase 7 work was started.

