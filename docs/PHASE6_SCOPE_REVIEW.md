# Phase 6 Multi-agent Architecture Scope and Entry Review

## Entry decision

P06-C01 and P06-01 are complete. P06-02 is next. Phase 6 continues sequentially using synthetic data only.

## Predecessor evidence

Phase 5 is complete for synthetic-only development with all 26 task rows done. The local conversation path and a bounded process-scoped offline test passed for documented synthetic cases. These results do not establish product-wide online/offline parity or readiness for real personal content.

The project has an authorization model and approval-flow design for future agents. They require deny-by-default permissions, task-specific context, limited agent capabilities, child permissions no broader than the parent grant, and explicit owner confirmation before consequential external actions. The current v0.1 API exposes no tool registry, external account access, or action endpoint.

## P06-01 decision

A multi-agent runtime is not required in the first v0.1 release. Multi-agent orchestration remains a required later product capability. This decision treats “v1” in P06-01 as the currently defined v0.1 first release.

The initial release is a local, single-user text conversation without persistent personal memory, connected accounts, a tool registry, or external actions. A multi-agent runtime would add routing, context-sharing, resource, latency, and failure-handling complexity without serving an approved v0.1 workflow.

Revisit the decision when a reviewed workflow has independent subtasks that benefit from specialist agents, synthetic evaluation shows measurable improvement over the single-agent path, local resource limits are tested, and permission and recovery checks are defined. This does not remove multi-agent orchestration from the overall product direction.

## Phase 6 scope

Phase 6 will define supervisor and specialist roles, structured inputs and outputs, routing, context sharing, delegation limits, timeouts, cancellation, message format, loop prevention, tool permissions, approval requirements, trace identifiers, content-minimizing logs, tests, and failure recovery.

Work must use synthetic examples. No real personal content, connected service account, external message, purchase, booking, deployment, persistent personal memory, or hosted fallback is authorized by this review. Existing permission and approval boundaries remain in force.

## Open release boundaries

Real personal-content use remains blocked until an independent backup and supported at-rest protection are implemented and verified, including safe recovery-key handling. Product-wide online/offline parity remains unverified. Phase 6 progress cannot be used to imply that either gate has closed.

## Next task

P06-02 will define supervisor responsibilities and limits.
