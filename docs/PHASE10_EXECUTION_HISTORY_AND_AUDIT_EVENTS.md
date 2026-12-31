# Phase 10 execution history and audit events

**Task:** P10-05  
**Status:** Complete as a content-minimizing design proposal  
**Phase:** Automation engine

## Purpose and boundary

This design separates the history that helps an owner understand a workflow run from the security evidence that records important configuration and authorization decisions. Both are built from a fixed list of metadata fields. Neither stores the task, reminder, calendar, event, message, prompt, or model content that caused a workflow to be considered.

This is a design record only. The application has no automation runner, execution-history store, or workflow audit store. It does not claim durable evidence, protected retention, user-visible history controls, or production behavior.

## Two records with different purposes

| Record                     | Purpose                                                                                                                       | Proposed access                                                                    | Data boundary                                                                                                               |
| -------------------------- | ----------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------- |
| Workflow execution history | Let the owner see whether a configured run was evaluated, waiting for approval, completed, failed, cancelled, or left unknown | Owner-scoped, read-only projection in a future UI                                  | Fixed status and metadata fields. No event payload, action preview, prompt, or raw error.                                   |
| Security audit event       | Establish that a security-relevant workflow configuration, permission, approval, or execution transition occurred             | Restricted owner-scoped access, separately protected from routine application logs | Append-oriented content-free event fields only. No model/tool input, user content, credentials, or external target details. |

Routine application logs remain a third, separate channel. They may use a short-lived opaque request reference and normalized error code. They must not be used as a substitute for the audit event store or contain raw bodies and exception text.

## Event families

Use a fixed reviewed allowlist. A future implementation can adopt fewer event types, but adding a type or field requires privacy and threat review.

| Family                        | Event types                                                                                                                 | Record only                                                                                                                                                                  |
| ----------------------------- | --------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Workflow definition lifecycle | `workflow_created`, `workflow_edited`, `workflow_paused`, `workflow_resumed`, `workflow_retired`                            | Workflow reference, definition revision, actor class, trusted time, and normalized result.                                                                                   |
| Permission and approval       | `permission_changed`, `permission_revoked`, `approval_requested`, `approval_granted`, `approval_denied`, `approval_expired` | Workflow/run references, fixed decision, category, approval policy revision, actor class, and fixed reason code if needed. Do not store the approval screen or user wording. |
| Trigger evaluation            | `trigger_matched`, `trigger_rejected`, `duplicate_suppressed`, `limit_rejected`                                             | Trigger class, approved source class, normalized result, and policy/run references. Do not store the event payload or a raw provider identifier.                             |
| Condition evaluation          | `conditions_passed`, `conditions_blocked`                                                                                   | Definition revision, fixed result, and opaque condition-set revision. Do not record condition values or user data.                                                           |
| Run lifecycle                 | `run_started`, `run_succeeded`, `run_failed`, `run_cancelled`, `run_unknown`, `run_missed`                                  | Run reference, action category, trusted timestamps, and a fixed outcome/reason code. Do not store the action target or content.                                              |

Examples are schemas, not proof that these events are emitted today. A detailed sequence of every internal calculation is unnecessary and could reveal private data.

## Content-minimizing event fields

| Field                        | Rule                                                                                                                                      |
| ---------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- |
| `schema_version`             | Fixed reviewed positive integer.                                                                                                          |
| `event_id`                   | Opaque random event ID with no owner, workflow title, or content encoded in it.                                                           |
| `occurred_at_utc`            | Trusted service timestamp for the state transition. Do not copy an untrusted source timestamp as the audit time.                          |
| `owner_partition`            | Protected internal partition or pseudonymous owner scope. Never store a name, email, phone, handle, or device label in the event payload. |
| `workflow_ref` and `run_ref` | Opaque owner-scoped references. Omit the run reference for definition events.                                                             |
| `workflow_revision`          | Positive definition revision associated with the event.                                                                                   |
| `event_type`                 | One of the reviewed fixed event types above.                                                                                              |
| `actor_class`                | Fixed enum such as `owner`, `assistant_service`, `scheduler`, or `event_boundary`. Do not accept free-form roles.                         |
| `trigger_class`              | Optional fixed enum such as `manual`, `schedule`, or `event`. Do not include the triggering payload.                                      |
| `action_category`            | Optional P10-01 category code. Do not include an action title, recipient, target, amount, or exact action preview.                        |
| `decision`                   | Fixed enum such as `allowed`, `denied`, `pending`, `completed`, `failed`, `cancelled`, or `unknown`.                                      |
| `reason_code`                | Optional fixed non-content code. Do not put free-form explanations or exception messages here.                                            |
| `policy_revision`            | Optional opaque revision reference identifying the rule set evaluated. Do not copy the policy text into the event.                        |
| `request_ref`                | Optional short-lived opaque correlation value only when needed. Do not use it to link unrelated owner activity.                           |

Construct records from the allowlist before serialization. Redacting an arbitrary payload after capture is insufficient.

## Prohibited event data

Do not store prompts, model answers, tool output, user commands, event bodies, task/reminder/calendar fields, message content, action previews, external recipients or destinations, provider responses, credentials, tokens, keys, raw account identifiers, IP addresses, local paths, device names, content hashes, or free-form error text. Avoid exact condition values and resource IDs that could reveal another owner’s information.

## Ordering, integrity, and failure handling

- Assign trusted UTC event time at the service boundary. If event ordering is uncertain, record a normalized uncertainty or use an owner-scoped sequence where its guarantees are defined. Do not claim a total global order.
- Keep audit events append-oriented or use an equivalently reviewed tamper-evident approach. Corrections are new events. Do not claim that the store is tamper-proof.
- Enforce owner partitioning and least-privilege access in the trusted API and storage layer. An assistant, agent, tool, integration, support role, or administrator gets no default access to raw audit events.
- If a consequential operation requires an audit receipt and durable event recording is unavailable, do not perform the operation or report success. Preserve the operation identity and reconcile any ambiguous outcome before retrying.
- A failed audit write must not weaken authorization, repeat a side effect, or change a denied decision into an allowed one.
- An owner-facing history view is a safe projection. It should show fixed statuses and times, not the underlying content or unrestricted security details.
- Deletion or expiry receipts contain only the minimum metadata necessary and follow their own disclosed retention rule. A tombstone must not preserve deleted content or silently exceed the approved lifetime.

## Retention and backup scope

The owner-approved P07 memory-access audit policy in [`PHASE7_DECISIONS_AND_OPEN_QUESTIONS.md`](PHASE7_DECISIONS_AND_OPEN_QUESTIONS.md) and [`PHASE7_MEMORY_ACCESS_EVIDENCE.md`](PHASE7_MEMORY_ACCESS_EVIDENCE.md) retains ordinary detailed memory access events for 90 days. Only relevant events for a documented unresolved security investigation may be retained longer, for the shortest necessary time and no more than 180 days from each event. That policy is defined for memory access evidence. This task does not silently apply it to every category of workflow history or audit record.

For Phase 10 records, use 90 days as the proposed ordinary detailed-event default and the same 180-day absolute maximum for a narrowly scoped, documented investigation as a consistency proposal. P10-C02 must confirm whether this scope extension applies to workflow events and define the user-visible history period before an event store is implemented. Until then, no persistence or retention guarantee is claimed. Any approved backup copy must expire within the event’s approved lifetime and the existing bounded backup purge policy.

Workflow execution history and security audit events may need different user-facing lifetimes. P10-C02 should decide whether users can delete history, whether security events follow the approved investigation exception, and how backup deletion is demonstrated. Retention must not be extended merely because the underlying workflow remains configured.

## Synthetic event example

This example contains metadata only and is not generated by the current application.

```json
{
  "schema_version": 1,
  "event_id": "evt-example-opaque",
  "occurred_at_utc": "2030-01-07T14:00:00Z",
  "owner_partition": "owner-scope-opaque",
  "workflow_ref": "workflow-example-opaque",
  "run_ref": "run-example-opaque",
  "workflow_revision": 2,
  "event_type": "run_unknown",
  "actor_class": "assistant_service",
  "trigger_class": "schedule",
  "action_category": "prepare_for_review",
  "decision": "unknown",
  "reason_code": "response_not_confirmed"
}
```

## Completion evidence

P10-05 is complete as a design record that separates user-facing run history from security audit evidence, defines a fixed event allowlist and content-free field set, documents failure and access boundaries, and records retention scope for owner review. The P07 memory audit retention policy is cited with its original scope. No audit store, logger, endpoint, personal content, or workflow runtime was added.
