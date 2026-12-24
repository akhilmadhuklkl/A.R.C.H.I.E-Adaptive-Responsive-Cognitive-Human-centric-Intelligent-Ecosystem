# Phase 6 Multi-agent Architecture Scope and Entry Review

## Entry decision

**P06-C01 and P06-01 through P06-06 are complete.** Phase 6 may proceed sequentially using synthetic data only. P06-07 is next.

## Predecessor evidence

Phase 5 is complete for the owner-approved synthetic-only development boundary. Its 26 implementation and governance task rows are complete. The local API can serve a bounded synthetic conversation through the opt-in local inference route, and the process-scoped offline check passed for its tested local-chat case. These results do not establish product-wide online/offline parity or readiness for real personal content.

The project already has an authorization model and an approval-flow design for later agents. Those records require deny-by-default permissions, task-specific context, limited agent capability, child permissions no broader than the parent grant, and explicit owner confirmation before consequential external actions. The current v0.1 API exposes no tool registry, external account access, or action endpoint.

## Phase 6 scope

Phase 6 will decide whether multi-agent orchestration belongs in the first release, then define the supervisor and specialist roles, structured inputs and outputs, routing, context sharing, delegation limits, timeouts, cancellation, message format, loop prevention, tool permissions, approval requirements, trace identifiers, content-minimizing logs, tests, and failure recovery.

Work must use synthetic examples. No real personal content, connected service account, external message, purchase, booking, deployment, persistent personal memory, or hosted fallback is authorized by this entry review. Existing permission and approval boundaries remain in force.

## Open release boundaries

Real personal-content use remains blocked until an independent backup and supported at-rest protection are implemented and verified, including safe recovery-key handling. Product-wide online/offline parity remains unverified. Phase 6 progress cannot be used to imply that either gate has closed.

## Next task and phase order

P06-07 is the next task and will set limits on agent depth and tool calls. P06-01 records the first-release decision, P06-02 records the supervisor’s responsibilities and authority limits, P06-03 records candidate specialist roles, P06-04 records the common task-input and specialist-result schemas, P06-05 records candidate selection criteria, and P06-06 records task-specific context-sharing rules. Phase 7 and later phases remain untouched.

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

P06-05 is complete as a design-only task. `PHASE6_ROUTING_CRITERIA.md` defines a sequential decision process for answering directly, delegating a bounded subtask, clarifying intent, or stopping when a prerequisite is unavailable. It maps the six proposed core candidates to suitable outcomes, covers tie handling and independent subtasks, and gives synthetic routing examples. Optional service-domain candidates remain ineligible until a concrete workflow is selected and reviewed. The design leaves context projection, permission scope, delegation limits, message lifecycle, and runtime to their assigned tasks. P06-06 is next.

## P06-06 context sharing

P06-06 is complete as a design-only task. `PHASE6_CONTEXT_SHARING.md` defines a per-task minimum-context projection, lists eligible and excluded context types, describes how to select fields and pass only reviewed results between dependent tasks, and preserves the selected route and active-request lifecycle. It keeps data separate from capability grants and includes synthetic examples. No runtime, personal-content source, persistence, or new retention store was added. P06-07 is next.

