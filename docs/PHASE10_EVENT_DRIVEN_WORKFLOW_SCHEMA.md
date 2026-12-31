# Phase 10 event-driven workflow schema

**Task:** P10-04  
**Status:** Complete as a provider-neutral design proposal  
**Phase:** Automation engine

## Purpose and boundary

This design describes how a future workflow could listen for a narrowly selected event, validate it, and ask the P10-02 condition model whether the workflow should continue. The workflow then refers to one P10-01 action category. The event itself never approves or defines an action.

This is a schema proposal only. The application has no event listener, webhook receiver, workflow runner, or event-triggered action executor. A.R.C.H.I.E.-owned events are synthetic examples in this design. External provider events are deferred until a provider and its permission, privacy, security, revocation, and recovery behavior receive separate approval.

## Workflow definition fields

| Field                    | Required content                           | Validation or meaning                                                                                   |
| ------------------------ | ------------------------------------------ | ------------------------------------------------------------------------------------------------------- |
| `workflow_id`            | Opaque stable identifier                   | Issued by a future trusted API. It is not a permission or secret.                                       |
| `version`                | Positive integer revision                  | Event matches use one definition version. Stale updates must be rejected and reviewed.                  |
| `status`                 | `draft`, `paused`, `enabled`, or `retired` | `enabled` is a future state only. The current application does not listen for events.                   |
| `display_name`           | Bounded user-visible label                 | Avoid personal or sensitive details in operational logs.                                                |
| `trigger.type`           | `event`                                    | Scheduled triggers are defined separately in P10-03.                                                    |
| `trigger.source.kind`    | `archie_owned` or `external_provider`      | External-provider sources remain unavailable until specifically approved.                               |
| `trigger.source_ref`     | Stable reference to one approved source    | Resolve and authorize it through a trusted API. A user-supplied string cannot select arbitrary sources. |
| `trigger.event_type`     | One allowlisted event type                 | Match exact type names. Unknown types are rejected or ignored safely.                                   |
| `trigger.schema_version` | Supported positive schema version          | Validate the normalized event against this version before conditions run.                               |
| `conditions`             | P10-02 condition references                | Conditions evaluate trusted normalized fields and can narrow scope only.                                |
| `action_ref`             | One P10-01 category and allowlisted action | The event cannot change the action, destination, approval rule, or data scope.                          |

The trigger selector uses source identity, exact event type, and schema version. Business predicates such as a status value or a time window belong in conditions. This preserves the P10-02 separation between starting evaluation and deciding eligibility.

## Normalized event envelope

A future trusted ingestion boundary should convert source-specific input into a small normalized envelope before the workflow engine sees it.

| Field             | Meaning                                                       | Handling                                                                                                                  |
| ----------------- | ------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------- |
| `event_id`        | Stable source-scoped identifier                               | Required for deduplication. If the source cannot provide a stable identity, the event cannot start an effectful workflow. |
| `source_ref`      | Approved source identifier                                    | Must match the configured workflow source and current owner scope.                                                        |
| `event_type`      | Exact allowlisted event name                                  | Unknown or malformed names do not match a workflow.                                                                       |
| `schema_version`  | Version for the normalized event fields                       | Unsupported versions fail closed with a safe outcome.                                                                     |
| `occurred_at_utc` | Source-reported occurrence instant, when reliable             | Treat as untrusted metadata until source-specific validation completes.                                                   |
| `received_at_utc` | Trusted boundary receipt instant                              | Used for freshness and processing limits, not as proof that the source is authorized.                                     |
| `subject_ref`     | Opaque owner-scoped resource reference, when needed           | Do not place a title, message, contact detail, or raw provider payload here.                                              |
| `data`            | Explicitly allowlisted, validated fields needed by conditions | Minimize fields. Treat every text value as untrusted data. Do not store or log a raw event body by default.               |

Transport authentication and provider-specific signature verification cannot be chosen in this provider-neutral schema. A future integration must verify the provider message at the trusted API boundary before creating a normalized envelope. An internal event must be emitted only from an authorized application boundary. Neither path is implemented here.

## Matching and evaluation flow

```text
event reaches a future trusted boundary
  -> authenticate the source using an approved source-specific method
  -> validate and minimize the event into a normalized envelope
  -> find only enabled workflows matching owner scope, source, exact type, and schema version
  -> check event identity, freshness, workflow revision, and processing limits
  -> evaluate P10-02 conditions without granting new authority
  -> stop safely, prepare a preview, or request the applicable user approval
  -> a future separately approved action path could execute the referenced action
  -> record a content-minimizing outcome
```

The workflow selector does not contain arbitrary user-defined code or a free-form model-generated predicate. Conditions are separately versioned and validated. A model may summarize an event for the user, but model output cannot select a workflow, alter permissions, or authorize an action.

## Duplicate, ordering, and failure behavior

- Assume that event delivery may be duplicated, delayed, or out of order. A source timestamp alone does not establish processing order.
- Require stable source-scoped event identity for any future workflow that can change state. P10-11 will define the idempotency and replay behavior.
- Treat the same event delivered again as a duplicate candidate. Do not run an effect twice based on repeated delivery.
- Reject or quarantine invalid, unauthenticated, unsupported, or over-limit input without evaluating an action. Avoid returning source-validation detail that would help an attacker.
- If the source is unavailable, validation times out, or the handler loses its response, report an unknown processing outcome until the event state is reconciled. Do not ask the source to repeat an effect as a fresh event without preserving identity.
- Bound event size, processing time, concurrency, and queued work before enabling a listener. P10-10 will define execution limits.
- Pause, retirement, owner-scope revocation, or a definition-version change must prevent an old event from starting a new workflow run.
- Do not replay a backlog after an outage without an explicit later policy and owner-visible preview.

## Synthetic example

This example illustrates a possible internal event. It is not emitted by the current application and will not run.

```json
{
  "workflow_id": "example-workflow-id",
  "version": 1,
  "status": "draft",
  "display_name": "Example task review",
  "trigger": {
    "type": "event",
    "source": {
      "kind": "archie_owned",
      "source_ref": "synthetic-task-preview"
    },
    "event_type": "task.status_changed",
    "schema_version": 1
  },
  "conditions": ["synthetic-status-condition"],
  "action_ref": "prepare-review-preview-only"
}
```

An event envelope for that fictional selector could contain an opaque event ID, the exact source and type, schema version, receipt time, an opaque subject reference, and only the synthetic status field needed for evaluation. It would contain no user task title or message body.

## Open decisions and later work

P10-C02 must record which event source families and event types could be considered, how users consent to a source, and what disable/revocation means. Provider-specific authentication, scopes, retention, and failure handling remain unresolved until a provider is proposed. No current choice authorizes listening to Google, WhatsApp, social media, or other real accounts.

P10-05 defines execution history and audit events in `PHASE10_EXECUTION_HISTORY_AND_AUDIT_EVENTS.md`. P10-10 will set size, rate, concurrency, and queue limits. P10-11 will define deduplication and run identity. P10-14 will test hostile or misleading event content. P10-16 will cover pause, retry, and cancellation. P10-C05 will define measurable acceptance criteria.

## Completion evidence

P10-04 is complete as a provider-neutral event workflow design with distinct trigger selectors, a minimized normalized envelope, source trust boundaries, condition and action references, and duplicate, ordering, and failure behavior. Only synthetic examples are described. No listener, webhook, provider connection, persistent event store, or action execution was added.
