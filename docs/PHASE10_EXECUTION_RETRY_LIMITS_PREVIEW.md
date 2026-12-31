# Phase 10 P10-10 execution and retry limits preview

## Outcome

P10-10 records a conservative candidate policy and exposes it in the automation screen as a synthetic, non-enforced preview. The proposal gives a future runner a finite run duration, prevents overlapping runs of the same workflow, limits retries to read-only actions, and prevents automatic retries of consequential actions.

## Proposed limits

| Control                       | Proposed value                                                             | Reason                                                                                                                          |
| ----------------------------- | -------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------- |
| Maximum run duration          | 60 seconds                                                                 | A stalled run should stop and become an observable timeout instead of consuming resources indefinitely.                         |
| Concurrent runs per workflow  | 1                                                                          | Avoid overlapping runs acting on the same trigger or state.                                                                     |
| Read-only attempts            | 3 total, including the first attempt, with retry delays of 1 and 5 seconds | Allow a small recovery window for a transient read failure without an unbounded loop. Retry only normalized transient failures. |
| Consequential-action attempts | 1 total, with no automatic retry                                           | A timeout can happen after an external service accepted an action. Repeating it could cause a duplicate effect.                 |
| Ambiguous outcome             | Stop and require owner review before any retry                             | Never infer success or failure from a timeout alone. Reconcile the result before another attempt.                               |
| Missed scheduled occurrence   | Mark missed and do not catch up automatically                              | Restarting the service must not create a burst of old actions.                                                                  |

These are proposed initial limits for a future runtime, not values validated against production workloads. A later reliability and acceptance review may adjust them before server enforcement is built.

## Enforcement requirements for future implementation

- Enforce the deadline and concurrency boundary in a trusted server-side runner. A browser timer is not a security control.
- Cancel work that exceeds its deadline where the underlying operation supports cancellation. Record a timeout as unknown when its external effect cannot be determined.
- Retry only allowlisted read-only operations and clearly identified transient failures. Do not retry validation, authorization, policy, or permanent provider failures.
- Do not automatically retry any consequential action. Require action-specific approval before the one attempt, then reconcile unknown outcomes before any deliberate retry.
- Add durable deduplication/idempotency and an outcome receipt before claiming duplicate protection. A single-concurrency limit by itself cannot prevent duplicates after crashes or ambiguous responses.
- Use bounded exponential delays with jitter in a real multi-worker service. The displayed 1- and 5-second delays are illustrative candidate values.
- Mark missed runs without catch-up. Preserve enough content-free state to explain the missed run and the next scheduled time.

## Current application boundary

The browser shows fixture values only. It has no scheduler, worker, queue, durable run record, timeout enforcement, retry logic, or external action path. The screen labels the proposal as not enforced, makes no provider request, and does not start a workflow. P10-C02 approval-policy decisions and the product-wide reliability/security/recovery gates remain open.

## Verification

Unit tests assert the fixed candidate values. The browser test checks their display, the non-enforced label, and that no provider request occurs. The complete local quality checks and browser suite are recorded in the project tracker for this task.

## Follow-on

P10-11 is complete as an in-memory duplicate-key preview, documented in `PHASE10_DUPLICATE_ACTION_PREVENTION_PREVIEW.md`. P10-12 is complete as a fixed schedule edge-case preview. P10-13 is complete as a content-minimizing failure-notice preview. P10-14 is complete as a static event-data security preview. P10-15 is next in numerical order. This proposal does not authorize personal-content use, connected accounts, notifications, or external actions.
