# Phase 6 Multi-agent Architecture Scope and Entry Review

## Entry decision

P06-C01 and P06-01 through P06-11 are complete. P06-12 is next. Phase 6 continues sequentially using synthetic data only.

## Predecessor evidence

Phase 5 is complete for synthetic-only development with all 26 task rows done. The local conversation path and a bounded process-scoped offline test passed for documented synthetic cases. These results do not establish product-wide online/offline parity or readiness for real personal content.

The project has an authorization model and approval-flow design for future agents. They require deny-by-default permissions, task-specific context, limited agent capabilities, child permissions no broader than the parent grant, and explicit owner confirmation before consequential external actions. The current v0.1 API exposes no tool registry, external account access, or action endpoint.

## P06-01 decision

A multi-agent runtime is not required in the first v0.1 release. Multi-agent orchestration remains a required later product capability. This decision treats “v1” in P06-01 as the currently defined v0.1 first release.

The initial release is a local, single-user text conversation without persistent personal memory, connected accounts, a tool registry, or external actions. A multi-agent runtime would add routing, context-sharing, resource, latency, and failure-handling complexity without serving an approved v0.1 workflow.

Revisit the decision when a reviewed workflow has independent subtasks that benefit from specialist agents, synthetic evaluation shows measurable improvement over the single-agent path, local resource limits are tested, and permission and recovery checks are defined. This does not remove multi-agent orchestration from the overall product direction.

## P06-02 supervisor responsibilities and limits

The future supervisor owns the scope of one top-level request, coordination, review of delegated results, and accurate reporting of evidence and uncertainty. It has no inherent authority to grant permissions, expand a child agent’s capability, approve consequential actions, bypass trusted authorization, invent unavailable tools, or silently change the data route. The v0.1 API remains without a tool registry or external action endpoint. Candidate roles are recorded in P06-03. Routing, schemas, shared context, numeric delegation limits, and operational safeguards remain assigned to later Phase 6 tasks. See `PHASE6_SUPERVISOR_BOUNDARIES.md`.

## P06-03 candidate specialist roles

The candidate inventory maps the six mandatory product areas to six core role proposals: research and context, productivity planning, communication, workflow preparation, development and repositories, and voice and device interaction. Voice and device interaction is marked as cross-cutting because it may be a client capability instead of a separate agent. Optional service-domain candidates include activity insights, media discovery, food and local discovery, and social content. These are proposals for later synthetic evaluation. They do not approve an agent, service connection, account permission, or implementation. Authentication, authorization, route checks, and owner confirmations remain shared trusted controls. See `PHASE6_CANDIDATE_SPECIALIST_ROLES.md`.

## Phase 6 scope

Phase 6 will define supervisor and specialist roles, structured inputs and outputs, routing, context sharing, delegation limits, timeouts, cancellation, message format, loop prevention, tool permissions, approval requirements, trace identifiers, content-minimizing logs, tests, and failure recovery.

Work must use synthetic examples. No real personal content, connected service account, external message, purchase, booking, deployment, persistent personal memory, or hosted fallback is authorized by this review. Existing permission and approval boundaries remain in force.

## Open release boundaries

Real personal-content use remains blocked until an independent backup and supported at-rest protection are implemented and verified, including safe recovery-key handling. Product-wide online/offline parity remains unverified. Phase 6 progress cannot be used to imply that either gate has closed.

## P06-04 schemas

P06-04 records common task-input and specialist-result envelopes with role-specific payload extensions for the six core candidate roles. The schemas include task identifiers, goals, constraints, acceptance criteria, task-scoped context, existing capability references, task-level status, findings, evidence, confidence, artifacts, and limitations. Synthetic examples demonstrate draft-only behavior. Specialist output remains untrusted, and a specialist completion status does not prove top-level or external-action success. No runtime, integration, or permission was enabled. See `PHASE6_AGENT_IO_SCHEMAS.md`.

## P06-05 routing criteria

P06-05 records when to answer directly, delegate one bounded subtask, ask for clarification, or stop because a trusted prerequisite is unavailable. It maps the six core candidates to suitable request outcomes, explains tie handling and independent subtasks, and provides synthetic examples. Optional service-domain roles remain ineligible until a concrete workflow is selected and reviewed. No routing runtime or capability was added. See `PHASE6_ROUTING_CRITERIA.md`.

## P06-06 context sharing

P06-06 defines a separate minimum-context projection for each specialist task. It identifies eligible and excluded information, describes field selection and reviewed result handoff between dependent tasks, and preserves the selected route and active-request boundary. Context does not grant access or cause new data retrieval. The examples are synthetic only, with no runtime or persistent storage added. See `PHASE6_CONTEXT_SHARING.md`.

## P06-07 delegation limits

P06-07 records an initial maximum of one specialist layer below the supervisor, three specialist tasks per top-level request, three tool calls per specialist task, and six tool calls per request. Retries and uncertain attempts consume budget, which is reserved before dispatch. Reaching a cap blocks further work. These are provisional caps for synthetic evaluation. The current v0.1 allowance remains zero tool calls because no tool registry or action endpoint exists. See `PHASE6_DELEGATION_LIMITS.md`.

## P06-08 timeout and cancellation

P06-08 sets provisional deadlines of 60 seconds per specialist task and 120 seconds for top-level orchestration, with one shared two-second cancellation acknowledgement window. It defines cancellation propagation, inherited deadlines, terminal-state races, late results, and honest reporting of partial work or unknown stop status. Timeouts and cancellation do not refund P06-07 budget. Provider or tool work is not claimed to stop without confirmation. The task result schema includes `timed_out` and `cancelled`. No runtime enforcement was added. See `PHASE6_TIMEOUT_CANCELLATION.md`.

## P06-09 inter-agent messages

P06-09 defines a common versioned envelope for task assignment, task result, cancellation request, and cancellation acknowledgement. Messages include request and task identifiers, task-local ordering, sender and recipient, and typed payloads. The supervisor mediates handoffs. Duplicate messages do not repeat work, and message content cannot grant permissions or approval. Four synthetic JSON examples are included. No transport or runtime was implemented. See `PHASE6_INTER_AGENT_MESSAGES.md`.

## P06-10 loop prevention

P06-10 keeps task creation with the supervisor, anchors follow-up work to the accepted request, and checks a request-scoped task graph for cycles. It blocks duplicate active work and prevents agent suggestions or late failures from triggering automatic delegation. An explicit retry requires a fresh supervisor decision, a reason, a new task ID, and remaining P06-07 budget. No persistent task state or runtime was added. See `PHASE6_LOOP_PREVENTION.md`.

## P06-11 per-agent permission boundaries

P06-11 defines deny-by-default capability calculation across the owner grant, selected route, task scope, candidate role, resource/action limits, and current authorization state. It separates read, prepare, and consequential-write permissions. Trusted adapters recheck session, route, task, context, budget, and approval before access or execution. The current v0.1 tool and account capability set remains empty. No runtime or integration was added. See `PHASE6_AGENT_PERMISSION_BOUNDARIES.md`.

## Next task

P06-12 will define owner approval for consequential actions.
