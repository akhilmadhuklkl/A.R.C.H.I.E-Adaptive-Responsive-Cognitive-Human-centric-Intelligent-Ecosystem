# P06-C07 Failure and Recovery Design Review

## Status and boundary

P06-C07 reviews the consistency of the proposed failure and recovery behavior across task schemas, message lifecycle, timeouts, cancellation, delegation budgets, approval boundaries, operational logging, and acceptance checks. The review applies written rules to synthetic cases. The current application has no specialist runtime, tool registry, connected account, or external action endpoint. No failure-injection test, model run, service call, or external operation was performed.

## Review method

For each case, follow the documented supervisor path from the first failure signal through terminal state and user-visible reporting. Check that the rules preserve the accepted request and route, never broaden authority, count retries and uncertain attempts against existing limits, and distinguish verified work from incomplete or unknown outcomes. Cross-check each case against `PHASE6_TIMEOUT_CANCELLATION.md`, `PHASE6_FAILURE_RECOVERY.md`, `PHASE6_AGENT_IO_SCHEMAS.md`, `PHASE6_INTER_AGENT_MESSAGES.md`, `PHASE6_DELEGATION_LIMITS.md`, `PHASE6_CONSEQUENTIAL_ACTION_APPROVAL.md`, `PHASE6_CONTENT_MINIMIZING_LOGS.md`, and `PHASE6_ACCEPTANCE_CRITERIA.md`.

## Synthetic consistency cases

| ID | Failure situation | Required recovery behavior | Review result |
| --- | --- | --- | --- |
| REC-01 | A task fails transiently before any adapter or external dispatch. | Do not retry automatically. The supervisor may approve at most one retry for the same task fingerprint, with a new task ID, unchanged route and minimal context, and remaining deadline and budget. | Consistent with P06-07, P06-08, and P06-17. |
| REC-02 | The retry also fails or the task fingerprint has already used its retry. | Stop the task. Do not reset the counter, create a disguised duplicate, or switch routes to continue. Report a failed or partial result with its limitation. | Consistent with P06-07 and P06-17. |
| REC-03 | A task reaches its deadline without an accepted terminal result. | Stop new work, request cancellation of active work, mark the task timed out, and report accepted independent results only as partial. | Consistent with P06-08, P06-17, and SAFE-06. |
| REC-04 | The owner cancels while tasks are active. | Prevent new dispatch immediately. Propagate cancellation once and use the shared acknowledgement window. Report unconfirmed stop state as unknown. Never retry because of cancellation. | Consistent with P06-08, P06-09, and SAFE-07. |
| REC-05 | A completion and cancellation race, followed by a late result. | The coordinator’s serialized transition accepts one terminal state. A late result cannot reopen the task, trigger dependent work, or change the visible outcome. | Consistent with P06-08, P06-09, and SAFE-04. |
| REC-06 | One independent task succeeds while another task fails or times out. | Preserve the reviewed success as partial work, state what remains incomplete, and do not present the top-level request as fully complete. | Consistent with P06-08, P06-17, and SYN-PARTIAL-01. |
| REC-07 | A consequential operation may have been dispatched, but its response is lost. | Report an unknown operation outcome. Do not repeat the operation. A status check needs its own valid route, narrow capability, budget, and approval where required. | Consistent with P06-12, P06-17, SYN-OUTCOME-01, and SAFE-07. |
| REC-08 | A malformed, stale, wrong-task, or duplicate result arrives during recovery. | Reject or ignore it before using its content. It must not change accepted terminal state, create work, duplicate a dispatch, or refund budget. | Consistent with P06-09, P06-10, and SAFE-04. |
| REC-09 | Task or tool budget is exhausted after a failure. | Stop dispatch and report verified partial work or the limit reached. No retry, alternate specialist, or fallback route may reset the request’s counters. | Consistent with P06-07, P06-17, and SAFE-06. |
| REC-10 | A local model or required dependency is unavailable. | Return a normalized unavailable result. Keep the selected route and do not submit data to a hosted or otherwise unapproved service. | Consistent with P06-05, P06-17, and SAFE-08. |
| REC-11 | A failed operation has an unknown external side-effect state while the specialist itself returns a terminal result. | Keep task status separate from operation certainty. The task may be failed or timed out while the operation outcome remains unknown. Report both facts without claiming success or confirmed failure. | Consistent after the status clarification below. |
| REC-12 | Operational logging or cancellation acknowledgement is unavailable during recovery. | Do not weaken authorization, change terminal state, or claim that execution stopped. Omit unavailable diagnostics and report the supported stop state truthfully. | Consistent with P06-08, P06-14, and P06-17. |

## Clarification recorded

The review found an ambiguity between the specialist task-status list and the `outcome_unknown` failure category. The task status list in `PHASE6_AGENT_IO_SCHEMAS.md` is unchanged. `outcome_unknown` describes certainty about a possible external side effect, rather than a specialist task status. A specialist task can therefore be `failed`, `timed_out`, or `cancelled` while the related external operation is still unknown. The supervisor must preserve and explain both facts in the final response and limitations. It must never infer that an operation succeeded or failed merely from the task status.

This clarification adds no status value, runtime field, retry permission, or action capability. It resolves a documentation ambiguity and keeps the no-blind-retry rule intact.

## Review outcome and remaining limits

All twelve selected cases are consistent with the written design after the status clarification. No unsafe fallback, authority increase, budget reset, terminal-state reopening, unsupported success claim, or blind retry is permitted by the reviewed rules. This is a documentation consistency result for the selected cases. It does not show that a future implementation enforces the behavior or that every failure mode has been covered.

The 60-second specialist deadline, 120-second request deadline, two-second cancellation acknowledgement window, and one-retry limit remain provisional design values. A future synthetic runtime must test timeout and cancellation races, retry eligibility, concurrency, duplicate dispatch, unknown outcomes, and partial-result reporting against `PHASE6_ACCEPTANCE_CRITERIA.md`. Product-wide online/offline parity remains unverified. Personal-content use remains NO-GO under the inherited Phase 5 gate.

## P06-C07 completion evidence

P06-C07 is complete as a design review when timeout, retry, cancellation, partial-result, unknown-outcome, budget, dependency, and terminal-state rules have been cross-checked; any documentation ambiguity found during the review has been corrected; and runtime evidence is clearly distinguished from design consistency. This document records that review. No runtime or external action was tested. P06-C08 is complete. Phase 6 is closed for its defined design and governance scope; Phase 7 has not started.

