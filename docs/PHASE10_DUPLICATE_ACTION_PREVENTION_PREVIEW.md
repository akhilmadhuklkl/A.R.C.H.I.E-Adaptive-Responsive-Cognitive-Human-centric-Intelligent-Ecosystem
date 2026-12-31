# Phase 10 P10-11 duplicate action prevention preview

## Outcome

P10-11 adds a browser preview that presents the same synthetic delivery key twice. The sample evaluator accepts the first occurrence for one evaluation pass and suppresses the duplicate key. A reset clears the in-memory preview. The fixture contains an opaque workflow-occurrence-action key and no user or provider data.

## Future service design

A future trusted service should derive a stable idempotency key from the workflow identity, the unique trigger occurrence, and the action position or reference. It should store the key under an owner-scoped unique constraint before dispatch so concurrent workers cannot both claim the same action. The durable record needs a small state machine such as `claimed`, `dispatching`, `succeeded`, `failed`, and `unknown`, plus a content-free outcome reference. Payload text and external destinations do not belong in the key or routine log.

If a process crashes after an external service accepts the action but before A.R.C.H.I.E. records success, a local uniqueness check alone cannot establish whether the action happened. The service must use provider-supported idempotency when available or reconcile the external outcome. An `unknown` outcome must stop for owner review and must not be retried automatically. Duplicate suppression and retry policy are connected, but the execution-limits preview itself does not prevent duplicates.

## Current application boundary

The implementation is a pure in-memory sample evaluator and local UI state. It is reset by page reload, has no database or durable claim, no concurrent worker, and no external action. It demonstrates a decision rule only. It does not promise exactly-once or at-most-once real execution and does not clear any release gate.

## Verification

Unit tests verify that a repeated synthetic key is suppressed and distinct keys are independently eligible. The browser test verifies the displayed sample key, first/duplicate results, reset behavior, and absence of provider requests. The tracker records the current complete suite and build/typecheck/lint results.

## Follow-on

P10-12 is complete as a fixed schedule edge-case preview. P10-13 is complete as a content-minimizing failure-notice preview. P10-14 is complete as a static event-data security preview. P10-15 is next in numerical order. P10-C02 approval-policy questions and all production durability, security, privacy, and recovery gates remain open.
