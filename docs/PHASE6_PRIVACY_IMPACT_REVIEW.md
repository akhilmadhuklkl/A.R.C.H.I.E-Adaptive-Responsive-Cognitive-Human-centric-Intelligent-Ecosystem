# P06-C03 Phase 6 Privacy Impact Review

## Scope and conclusion

This review covers the Phase 6 multi-agent architecture and its synthetic design work through P06-18. It evaluates planned task-context projection, specialist results, request-scoped traces, operational logs, approval references, recovery behavior, and proposed future integrations. No agent runtime, connected account, real personal content, or external operation was used for this review.

The design is appropriate for continued synthetic-only planning because it requires minimum task context, keeps specialist output under supervisor review, separates data from permission, and defines content-minimizing logs. The privacy boundary is **NO-GO for real personal content**. The future runtime, provider behavior, host-level log capture, data deletion behavior, backup, and supported at-rest protection have not all been implemented and verified. Completing P06-C03 does not close the Phase 5 personal-content gate or establish product-wide offline parity.

## Current and proposed data flow

| Stage | Current v0.1 handling | Future multi-agent design boundary |
| --- | --- | --- |
| User request and active conversation | The API can hold bounded conversation turns in process memory when the local response feature is explicitly enabled. The existing Phase 5 privacy review describes its session and expiry behavior. | A supervisor accepts one request and selects a bounded task. The full conversation is not shared with specialists by default. |
| Task context | Phase 6 uses fictional examples. No specialist receives real content. | P06-06 requires a fresh minimum projection for each task. Unrelated history, credentials, unrestricted records, and unapproved account data are excluded. |
| Specialist result | No specialist runtime exists. | Results are untrusted data. The supervisor reviews relevance, evidence, uncertainty, limitations, and scope before using or forwarding selected fields. |
| Route and provider | The active development route is local-only for the tested inference path. No specialist dispatch or hosted fallback exists. | The coordinator must keep the selected route. A route or provider change requires a separately reviewed owner decision and cannot be triggered by model or source text. |
| Capabilities and approval | The current tool and account capability set is empty. | Opaque capability references do not grant access. A trusted boundary checks scope and revocation. Consequential actions require the separate exact-preview approval flow. |
| Trace and operational logs | The current API logger is allowlisted and writes to a process stream. The application has no agent trace collector. | Trace context is request-scoped in memory. Proposed operational logs exclude prompts, results, context, credentials, targets, and raw exceptions. Host capture remains outside application control. |
| Storage and memory | No personal-data tables or agent memory store are enabled. Existing conversation state is process-local under Phase 5 rules. | Phase 6 creates no persistent specialist memory, task graph, context store, or transcript store. Any later persistence requires a separate owner decision and review. |
| Repository and CI | Project source and synthetic design records may be committed and checked by automation. | Keep real prompts, personal records, credentials, local databases, model artifacts, and private datasets out of Git, public documentation, and CI output. |

Possible later workflows may involve communications, calendars, tasks, files, activity records, location, or other account data. These are examples of categories that would require purpose-specific minimization and consent review. None is authorized for Phase 6.

## Privacy risks and controls

| Risk | Privacy consequence | Current or proposed control | Remaining evidence needed |
| --- | --- | --- | --- |
| Too much context reaches a specialist | Unrelated personal details may be exposed to a model or execution component. | Create a separate minimum projection per task, validate the selected route, and exclude full history by default. | Implement projection enforcement and test prohibited-field markers at runtime. |
| Cross-task or cross-request leakage | One specialist may receive another task’s information or stale context may survive the request. | Keep projections separate and coordinator-owned. Discard task graph, trace tree, and context at request end. | Verify isolation across tasks, cancellation, concurrency, and process lifecycle. |
| Prompt injection requests disclosure | Hostile text may persuade a model to reveal extra context or request a broader source. | Treat source and specialist content as untrusted data. Keep authorization and route decisions outside model text. | Execute P06-18 synthetic injection cases against the implemented boundary. |
| Provider or route surprise | Content may be sent to an unreviewed hosted provider or another data route. | No silent fallback. Preserve the selected route and fail closed when it is unavailable. | Verify runtime provider configuration, outbound behavior, and route-change consent before any personal-content use. |
| Unreviewed specialist output becomes a user claim | Inaccurate or sensitive material may be repeated or passed to another task. | Supervisor reviews evidence, confidence, limitations, and scope. Pass only selected fields to a dependent task. | Test result review, rejection, correction, and partial reporting with synthetic fixtures. |
| Sensitive data enters logs or traces | Prompts, drafts, identifiers, or account details could be retained beyond the request. | P06-13 and P06-14 define opaque request-scoped identifiers and an allowlist with content exclusions. | Verify runtime serialization and inspect host stream capture, access, retention, deletion, and backup. |
| Indirect identification through retained identifiers | Long-lived identifiers could link activity across requests or users. | Use opaque request-scoped IDs with no content, identity, account, or timestamp data. No persistent agent trace store is approved. | Confirm implementation generation, lifecycle cleanup, and any future aggregation behavior. |
| Data remains in caches, crash reports, model runtime, or backups | Content could persist outside the API’s explicit store. | Phase 6 adds no cache or backup. Existing model/runtime handling remains under Phase 5 review. | Verify actual runtime, host diagnostics, model files, cache, backup, and deletion behavior before personal content. |
| Access or approval survives revocation | Stale grants or previews could allow continued access or an unintended operation. | Recheck session, route, grant, expiry, scope, budget, and exact approval at the trusted boundary for each operation. | Implement and test revocation, expiry, route-change invalidation, and duplicate-operation handling. |
| Future persistence changes purpose or retention | Personal context could be reused or retained beyond the owner’s expectation. | No persistent agent memory, transcript store, or diagnostic sink is approved. | Before persistence, define purpose, fields, access, retention, export, correction, deletion, backup, and user notice. |

## Data minimization and lifecycle requirements

1. Collect or pass only fields needed for the accepted task. Missing information stays unknown until the owner supplies it or an approved source is selected.
2. Keep task data separate from capability grants. A task projection cannot authorize retrieval or expand scope.
3. Review specialist results before reuse. Preserve provenance, uncertainty, and limitations while forwarding the smallest required subset.
4. Keep context and trace state within the active request. A cancelled or completed request cannot leave new agent memory behind.
5. Build diagnostics from fixed fields and normalized categories. If a field cannot be safely normalized, omit it. Logging failure cannot bypass authorization or alter operation status.
6. Do not claim an external read, write, deletion, or recovery succeeded without evidence from the authorized boundary.
7. Reassess when a workflow introduces new data categories, providers, integrations, retention, remote access, or a change to the current local-only boundary.

## Owner control and future rights

The current Phase 6 design does not establish a persistent personal-data store or an integration consent interface. If a later workflow processes personal content, the owner must be able to understand which fields are used, for what task and route, and whether data leaves the device. The workflow must also define how the owner can revoke access, clear active state, request deletion, and learn about any data that cannot be deleted from a provider, host diagnostic, or backup. These controls require a concrete service and deployment review before enabling that workflow.

## Open dependencies and gates

- The Phase 5 personal-content gate remains open pending an independent backup and supported at-rest protection with safe recovery-key handling.
- Product-wide online/offline parity is unverified. No Phase 6 design closes that gate.
- Host-level capture and retention of process streams are not controlled by the application and remain to be inspected before personal-content use.
- There is no multi-agent runtime to test projection isolation, provider routing, deletion, revocation, log redaction, or the P06-18 prompt-injection cases.
- No connected service workflow, data scope, provider route, persistent memory, or telemetry sink is approved.

These are explicitly tracked dependencies for later owner, implementation, platform, and security work. They do not prevent the remaining Phase 6 synthetic design and governance tasks from proceeding sequentially.

## Related records

- `PHASE5_PRIVACY_REVIEW.md` for current local inference, session, log, and host-runtime boundaries.
- `PHASE6_CONTEXT_SHARING.md` for minimum task projections and dependent-result handling.
- `PHASE6_CONTENT_MINIMIZING_LOGS.md` and `PHASE6_TRACE_IDENTIFIERS.md` for diagnostic limits.
- `PHASE6_AGENT_PERMISSION_BOUNDARIES.md` and `PHASE6_CONSEQUENTIAL_ACTION_APPROVAL.md` for authorization and action controls.
- `PHASE6_PROMPT_INJECTION_REVIEW.md` for untrusted-content threats and proposed synthetic cases.
- `PHASE6_DECISIONS_AND_OPEN_QUESTIONS.md` for owner decisions and closure points.

## Acceptance evidence

P06-C03 is complete when the current and proposed data flows, data categories, purposes, exposure and retention risks, safeguards, owner-control needs, residual limitations, and review triggers are documented without implying that a design-only control is implemented. This review meets that criterion. No personal content, account, runtime, or external service was used.

