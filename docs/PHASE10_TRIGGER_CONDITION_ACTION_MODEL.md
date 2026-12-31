# Phase 10 trigger, condition, and action model

**Task:** P10-02  
**Status:** Complete as a provider-neutral design model  
**Phase:** Automation engine

## Purpose

This model gives triggers, conditions, and actions separate jobs. A trigger may ask A.R.C.H.I.E. to evaluate a workflow. Conditions decide whether that workflow is eligible to proceed. An action describes the exact effect that might follow. Keeping the three separate prevents an incoming event or a model-generated suggestion from becoming permission to change data or contact an outside service.

The model is for design and synthetic validation. It does not add a scheduler, event listener, workflow runner, provider connection, notification system, or action executor.

## Trigger types

| Trigger type                    | Example                                                              | Current disposition                 | Boundary                                                                                                                                         |
| ------------------------------- | -------------------------------------------------------------------- | ----------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| User-started                    | The user selects “preview this workflow” or makes a direct request   | Suitable for a synthetic preview    | The request starts evaluation only. It does not grant permission for effects beyond the workflow’s approved scope.                               |
| Scheduled                       | A workflow reaches a configured date or time                         | Design only                         | Time zone, daylight-saving changes, missed runs, duplicate ticks, and schedule limits must be handled before a scheduler is enabled.             |
| A.R.C.H.I.E.-owned state change | A synthetic task changes to a test status                            | Synthetic design/test fixtures only | The event must come from a trusted application boundary and must not contain instructions that change the workflow’s permissions.                |
| External provider event         | A calendar, social, messaging, or other service sends a change event | Deferred                            | Requires an approved provider, minimum scopes, credential lifecycle, privacy/security review, and revocation behavior. No provider is connected. |
| Model or tool output            | A model suggests that an action should occur                         | Cannot trigger an action by itself  | Output is untrusted information. It may be displayed or evaluated within an already approved workflow, but it cannot create authorization.       |

## Condition groups

Conditions run after a trigger and before an action is made available. A future implementation should evaluate them in a consistent, inspectable order.

1. **Workflow state** checks that the workflow exists, is enabled, is in the expected version, and has not been paused, cancelled, or revoked.
2. **Input validity and trust** checks required fields, source identity, schema, freshness, and whether the event is data rather than instructions. Invalid or ambiguous input stops the workflow safely.
3. **Scope and permission** checks that the specific category, data source, operation, and destination are in the user-approved allowlist. A trigger or condition cannot broaden that allowlist.
4. **Context rules** check user-defined facts such as task status, allowed time window, recurrence rule, or other explicitly configured criteria. A model may help interpret a request, but trusted code must enforce permission and safety conditions.
5. **Limits and duplicate state** check rate, retry, concurrency, expiration, and whether an equivalent operation may already be running or complete.
6. **Approval requirement** determines whether a preview can be shown, whether the user must confirm the exact operation, or whether the category is unavailable. Approval applies to a specific effect and target, not to future unrelated actions.

If a condition cannot be evaluated reliably, the proposed behavior is to stop and show a safe status. A timeout, lost response, or interrupted run must remain an unknown outcome until state is checked. It must not be converted into success or definite failure by assumption.

## Action types

| Action type                       | Example                                                                                                                   | Current disposition                               | Required boundary                                                                                                                                                    |
| --------------------------------- | ------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Observe and present               | Show a synthetic status or summary                                                                                        | Preview only in this phase                        | Identify source, timestamp/freshness, and any missing data.                                                                                                          |
| Prepare a draft or preview        | Prepare a plan, reminder preview, or unsent message draft                                                                 | Preview only                                      | Show the complete proposed result. Do not submit or persist externally.                                                                                              |
| Change A.R.C.H.I.E.-owned state   | Create or update a task/reminder                                                                                          | No real personal records now                      | Enable only after protected storage, recovery, retention/deletion, and offline gates are satisfied, with clear user authorization and visible controls.              |
| Read an external service          | Read a real calendar or other provider data                                                                               | Deferred                                          | Require provider and permission approval, least privilege, clear connection state, and revocation handling.                                                          |
| Change an external service        | Send, post, purchase, book, or edit an external record                                                                    | Disabled                                          | Requires an approved integration and action-specific confirmation immediately before the exact effect. Duplicate protection and recovery evidence are also required. |
| High-impact or destructive effect | Move money, change security access, permanently delete important data, or make a high-impact health/legal/safety decision | No unattended execution under the proposed policy | Keep the user in direct control. Future support, if any, requires an explicit owner decision and separate review.                                                    |

## Conceptual evaluation path

```text
trigger arrives
  -> identify workflow and source
  -> validate the event as data
  -> check workflow state, scope, permissions, context, and limits
  -> stop with a visible reason, prepare a preview, or request specific approval
  -> only a separately approved and enabled action could execute in a future release
  -> record a content-minimizing outcome as succeeded, failed, cancelled, or unknown
```

This is a design sequence, not evidence that the application implements these stages. A user approval must be bound to the shown action, target, and relevant data. An incoming event cannot approve itself. A pending approval must expire or be cancelled according to a later explicit policy, and any change to the proposed effect should require renewed review.

## Design invariants

- Triggers start evaluation and never grant new permissions.
- Conditions can restrict a workflow but cannot expand its scope.
- Every action maps to one P10-01 category and one explicit effect.
- Untrusted text from events, providers, tools, or models is never interpreted as policy or consent.
- A category requiring approval cannot be silently downgraded to a lower-impact label to avoid review.
- Retries do not repeat a possibly completed effect without deduplication or state reconciliation.
- Cancellation, pause, and revocation stop future work. In-flight work with uncertain outcomes is reported as unknown until reconciled.
- No runtime, real account, notification, personal content, or external write is enabled by this design.

## Relationship to later Phase 10 work

- P10-03 will define scheduled workflow data.
- P10-04 will define event-driven workflow data.
- P10-05 specifies execution history and audit events in `PHASE10_EXECUTION_HISTORY_AND_AUDIT_EVENTS.md`.
- P10-09 and P10-10 will define approval and run limits.
- P10-11 will define duplicate prevention.
- P10-12 is complete as a fixed missed-run and daylight-saving preview, documented in `PHASE10_SCHEDULE_TIMEZONE_EDGE_CASES_PREVIEW.md`.
- P10-14 will cover hostile or misleading event data.
- P10-16 will test pause, retry, and cancellation paths.

P10-C02 still owns unresolved product choices such as which sources and categories are allowed, the duration and meaning of approvals, and whether any effect may proceed under a standing user authorization. P10-C05 will define measurable acceptance checks for the phase.

## Completion evidence

P10-02 is complete as a documented model with distinct trigger, condition, and action responsibilities; current dispositions; failure behavior; and links to dependent Phase 10 design tasks. Prettier and repository whitespace checks passed. No application code or runtime behavior changed.
