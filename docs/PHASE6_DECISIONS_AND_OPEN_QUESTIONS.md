# P06-C02 Phase 6 Decisions and Open Questions

## Status and purpose

P06-C02 records which multi-agent architecture choices are settled for the current release boundary and which require a later owner decision, implementation evidence, or review. Phase 6 remains synthetic-only. This register does not approve a runtime, provider, account integration, personal-content use, tool, or external action.

## Decisions recorded

| Decision | Current position | State |
| --- | --- | --- |
| Multi-agent runtime in v0.1 | Not required for the first release. The overall product may add it later after a reviewed workflow and evidence justify the complexity. | Closed for current release scope. Revisit only using the triggers in `PHASE6_SCOPE_REVIEW.md`. |
| Phase 6 evidence boundary | Use synthetic examples. Design documents and tabletop checks do not establish runtime or model behavior. | Closed for this phase. |
| First-release route | The current local text conversation has no specialist runtime, connected account, tool registry, or external action endpoint. No hosted fallback is enabled by this architecture decision. | Closed for current v0.1 scope. |
| Candidate roles | Six core specialist roles are candidates. Their inventory does not select roles for implementation. | Deferred until an owner-selected workflow is reviewed. |
| Delegation and tool budgets | One specialist layer, at most three specialist tasks per request, three tool calls per specialist, and six tool calls per top-level request. The current v0.1 tool allowance remains zero. | Provisional design defaults. Runtime measurements are required before product adoption or revision. |
| Timeouts and cancellation | Initial design values are 60 seconds per specialist, 120 seconds per top-level request, and a shared two-second cancellation acknowledgement window. | Provisional design defaults. Verify with runtime and provider behavior before making product claims. |
| Recovery retry | At most one retry of a task fingerprint per request, after fresh supervisor review, using a new task ID and remaining budget and deadline. | Design baseline only. Runtime behavior is unimplemented. |
| Consequential-action approval | The exact final operation is previewed and approved through a single-use trusted flow. The five-minute expiry is provisional. | Design baseline only. Owner review is required when an actual approval interface and action executor are proposed. |
| Logs and traces | Request-scoped identifiers and allowlisted, content-minimizing event fields are the design baseline. No persistent agent log sink or hosted telemetry is approved. | Design baseline only. Host-level stream capture and retention remain to be reviewed before personal-content use. |

## Open questions and closure owners

| ID | Open question | Current safe position | Responsible role | Closure point |
| --- | --- | --- | --- | --- |
| OQ-01 | Which concrete user workflow requires independent specialist tasks, and what measurable benefit should the runtime provide? | Keep multi-agent runtime out of v0.1. Do not implement specialist dispatch without a bounded workflow. | Project owner, with architecture lead | Before a runtime is selected for a later release. |
| OQ-02 | Which candidate roles should be implemented for that workflow, and what exact input and result fields do they need? | Keep the six roles as candidates. Optional service-specific roles remain ineligible. | Project owner and product/architecture lead | During workflow and agent-contract design. |
| OQ-03 | Should future specialists run in-process, in worker processes, or in another isolated execution boundary? | Use no specialist runtime yet. The design requires trusted coordinator ownership of route, budgets, state, and permissions. | Implementation lead and security reviewer | Before runtime architecture is approved. |
| OQ-04 | Which model and provider route can meet capability, privacy, latency, hardware, cost, and offline requirements for the selected workflow? | Continue the existing local-only synthetic boundary. Do not silently use a hosted model or fallback route. | Project owner and AI implementation lead | Before any agent model is selected or personal content is processed. |
| OQ-05 | Do the proposed task caps, deadlines, retry limit, and result-quality checks work for the selected runtime? | Keep current values provisional. P06-16 was a manual routing-design review and did not measure runtime quality or resources. | Implementation and evaluation leads | After a synthetic runtime exists and before release acceptance. |
| OQ-06 | What authentication, session, grant, revocation, and approval interface is required if a future workflow accesses a connected service or remote client? | v0.1 has no account or action capability. Enforce deny-by-default grants and the separate owner-approval design. | Project owner and security/integration leads | Before enabling each integration or remote action path. |
| OQ-07 | What task and diagnostic state may be retained, where is it stored, and how is it accessed, deleted, and backed up? | Keep agent context and traces request-scoped in memory. No persistent agent log or memory store is approved. | Project owner, privacy reviewer, and implementation lead | Before adding persistence or using personal content. |
| OQ-08 | How should connected-service data behave offline, including cache freshness, revocation, queued actions, and later synchronization? | Do not claim product-wide online/offline parity. Do not queue a consequential action for later execution by default. | Project owner and integration/platform leads | Before each service’s offline behavior is accepted. |
| OQ-09 | Which adversarial safety cases and measurable quality criteria must a future runtime pass? | Treat authorization, approval, duplicate dispatch, offline behavior, redaction, and injection cases as safety checks. P06-18 cases are proposed and unexecuted. | Security reviewer and evaluation lead, with owner approval of release criteria | Before runtime release or real personal-content use. |
| OQ-10 | What host-level process-stream capture and retention exists for logs and diagnostics? | The application logger’s allowlist does not control terminal, operating system, or service-manager capture. | Project owner and platform/security reviewer | Before real personal-content use. |
| OQ-11 | Is independent backup and supported at-rest protection available for personal-content use? | The Phase 5 personal-content gate remains NO-GO. This is a predecessor release gate and is not changed by Phase 6. | Project owner and platform/security reviewer | Before processing real personal content. |
| OQ-12 | What additional threat review is needed when retrieval, file parsing, images, audio, new adapters, accounts, hosted inference, or persistence are introduced? | Reassess P06-18 when any listed capability changes the trust boundary. | Security reviewer and feature owner | At the design review for each boundary change. |

The responsible roles identify who must lead a decision. They do not imply that the listed person has approved the decision or that a future implementation task has started.

## Sequencing and dependencies

P06-01 through P06-18 and P06-C01 through P06-C08 are complete as design and governance records. P06-C03 completed the privacy impact review in `PHASE6_PRIVACY_IMPACT_REVIEW.md`. P06-C04 completed the threat and trust-boundary review in `PHASE6_SECURITY_THREAT_REVIEW.md`. P06-C05 measurable acceptance checks, P06-C06 implementation notes and references, P06-C07 failure and recovery review, and P06-C08 completion evidence and lessons are complete. Phase 7 has not started. The open questions above remain assigned to the stage where evidence or owner choice is actually needed. They do not authorize skipping the next Phase 6 task, starting Phase 7, connecting an account, selecting a paid provider, or using personal content.

The immediate Phase 6 sequence remains synthetic-only. Privacy, security, and acceptance reviews may refine these questions in their assigned tasks. Any later implementation decision must preserve the current authorization, approval, routing, context, failure-recovery, and prompt-injection boundaries.

## P06-C05 acceptance criteria decision

Use `PHASE6_ACCEPTANCE_CRITERIA.md` as the measurable design baseline for the proposed multi-agent architecture. Separate `DESIGN_RECORDED` and `DESIGN_REVIEWED` evidence from `RUNTIME_VERIFIED` results. Treat its twelve applicable safety cases as hard gates for a future implementation. Keep numeric zero-leakage, authorization, dispatch, replay, cap, route, and state-integrity requirements explicit. Do not set model-quality or latency thresholds until a runtime, representative fixture set, hardware, route, and run method are fixed and the owner approves the decision rule. Do not transfer P05 scoring thresholds or the P06-16 manual 12/12 routing result to runtime quality.

**Status:** The acceptance design is recorded. The future runtime checks have not run and have no passing result. P06-C07 failure and recovery review is complete, and P06-C08 completion evidence and lessons is complete. Phase 7 has not started. This task does not authorize runtime implementation, providers, accounts, personal-content use, or external actions.

## Acceptance evidence

P06-C02 is complete when current architecture decisions are recorded, unresolved questions name a responsible role and closure point, provisional defaults are distinguished from approved product behavior, and the sequential synthetic-only phase boundary remains explicit. This register satisfies that documentation criterion. P06-C05 acceptance criteria are separately recorded in `PHASE6_ACCEPTANCE_CRITERIA.md`. P06-C06 references and implementation guidance are recorded in `PHASE6_IMPLEMENTATION_NOTES_AND_REFERENCES.md`. No runtime, provider, account, or external operation was selected or enabled.


## P06-C06 implementation references decision

Use the implementation guidance in `PHASE6_IMPLEMENTATION_NOTES_AND_REFERENCES.md` as a map back to the existing project contracts and official technical references. Preserve the current Next.js/React/TypeScript browser baseline and FastAPI/Python API baseline recorded in project architecture documents. Recheck the official guidance against pinned versions when implementation starts. Evaluate Agent2Agent only if independent-agent interoperability becomes a real requirement. No protocol, package, telemetry sink, provider, or runtime is selected by this task.

**Status:** Reference mapping and implementation ordering are recorded. No code or dependencies were added. Phase 6 remains synthetic-only. P06-C07 failure and recovery review is complete, and P06-C08 completion evidence and lessons is next.


## P06-C07 failure and recovery review

The design consistency review in `PHASE6_FAILURE_RECOVERY_REVIEW.md` found that the task-status enum and `outcome_unknown` could be read as competing status values. Keep the specialist task status and external-operation certainty separate. The schema, timeout/cancellation rules, and recovery record now state that a task can fail or time out while a possible external operation remains unknown. No new status value, retry permission, or capability was added. The selected synthetic cases are design review evidence only. No runtime behavior is verified. P06-C08 completion evidence and lessons is next.


## P06-C08 completion record

`PHASE6_COMPLETION_EVIDENCE.md` closes the defined Phase 6 design and governance scope at 26/26 tasks. It records the distinction between design consistency evidence and future runtime verification, lists the lessons and remaining implementation/release dependencies, and keeps Phase 7 unstarted. As directed by the owner, 17 previous Phase 12 Complete statuses were reset to Backlog while retaining their artifacts for later review. The inherited personal-content and product-wide offline release gates remain open.

