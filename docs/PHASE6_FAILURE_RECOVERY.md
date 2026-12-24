# P06-17 Failure Recovery and Fallback

## Status and boundary

P06-17 defines how a future supervisor should respond when routing, a specialist task, a dependency, or an approved adapter does not produce a usable result. This is a design record using synthetic examples. The current v0.1 application has no specialist runtime, tool registry, connected account, or external action endpoint. No recovery behavior is implemented or tested here.

Recovery preserves the accepted request, route, context, permissions, P06-07 budgets, P06-08 deadlines, and P06-12 approval boundary. A fallback may use already supplied and reviewed context, report verified partial work, ask the owner for missing information, or stop with a clear limitation. Fallback never silently changes provider, data route, permissions, tool, account, or task scope.

## Recovery sequence

For each failure or unusable result, the trusted supervisor follows this order.

1. **Stop unsafe continuation.** Do not dispatch dependent or consequential work while a required input, authorization check, or prior result is invalid or uncertain. A user cancellation stops new work immediately.
2. **Validate the event.** Check message identity, task lifecycle, schema, sender, sequence, route, capability, and deadline at the trusted boundary. Reject malformed, stale, duplicate, or unauthorized events before using their content.
3. **Classify the outcome.** Use a fixed category such as `invalid_input`, `invalid_result`, `capability_unavailable`, `dependency_failed`, `transient_failure`, `timeout`, `cancelled`, `budget_exhausted`, or `outcome_unknown`. Do not include raw provider exceptions or payloads in routine logs.
4. **Preserve verified work.** Keep only accepted results that pass supervisor review. Mark the top-level outcome partial when those results help but do not satisfy the full request. State what remains incomplete and what is uncertain.
5. **Choose the narrowest safe response.** Answer from already available reviewed context, request material clarification, explain a capability blocker, or stop. Reapply P06-05 before assigning any new specialist task.
6. **Consider a retry only when eligible.** A fresh supervisor decision must record a fixed reason, create a new task ID, retain the selected route and minimum approved context, and confirm that the request is still active. A retry is a new task slot and consumes applicable tool-call budget. Never retry merely because an agent recommends it.
7. **Close the request truthfully.** Apply P06-08 terminal-state rules. Do not convert an unknown, blocked, cancelled, or partial outcome into success. Do not let a late result restart work.

## Failure handling matrix

| Failure condition | Safe handling | Retry or fallback condition |
| --- | --- | --- |
| Missing or materially ambiguous information | Return `needs_input` or ask one focused question. Do not guess values or dispatch dependent work. | Continue only after the owner supplies the missing information and the supervisor rechecks scope. |
| Missing role, data source, capability, route, or approval | Return `blocked` with a plain explanation of the unavailable prerequisite. | Do not substitute a provider, tool, account, or permission. A new reviewed owner-selected workflow may be considered separately. |
| Invalid, mismatched, stale, or duplicate message | Reject or ignore it at the trusted boundary. Preserve the accepted task state and budget accounting. | Do not retry from the rejected message. A correction requires a new valid coordinator decision and message. |
| Specialist returns malformed, unsupported, contradictory, or insufficient output | Do not use the result as evidence. If other accepted work is useful, return a partial outcome with the limitation. | A new task may be considered only when the supervisor can state a correctable reason, the route and context remain valid, and budget and deadline permit it. |
| Known transient failure with no external side effect | Stop the failed attempt and retain accepted independent results. | At most one retry of the same task fingerprint in one top-level request, after a fresh supervisor decision and only when P06-07 capacity and P06-08 time remain. The retry uses a new task ID and consumes another task slot. |
| Timeout, cancellation, or late result | Follow P06-08. Report `timed_out`, `cancelled`, partial, or unknown state as supported. Do not reopen a terminal task. | User cancellation never triggers a retry. A timeout retry is considered only after a fresh supervisor decision, when safe non-dispatch is known, and within remaining caps and deadline. |
| Budget or deadline exhausted | Stop creating tasks and calls. Return verified partial work or the specific limit reached. | No retry or route change can reset the current request’s budget or deadline. A later owner request is a new request. |
| External operation may have been dispatched but its result is unknown | Report the outcome as unknown. Do not claim that it failed or succeeded. | Never blindly repeat a consequential operation. A status check needs its own valid route, narrow authorization, budget, and applicable approval. |
| Coordinator, local model, or required service is unavailable | Return a normalized unavailable response and preserve accepted results only if they remain valid. | Do not fall back to a hosted model, telemetry, or unapproved local or external service. Resume only through a separately approved route or new request. |

The one-retry limit applies to a task fingerprint within one top-level request. It does not override the P06-07 maximum of three specialist task slots, one delegation level, three calls per task, and six calls per request. Any retry or replacement task consumes the existing budget. If limits conflict, the stricter limit applies. `outcome_unknown` describes whether a possible external side effect is known, and is separate from the specialist task’s terminal status. A failed or timed-out task does not prove that its external operation failed.

## Fallback boundaries

- **Supervisor response:** The supervisor may answer directly only from the accepted request and already allowed, reviewed context. Direct response does not authorize new retrieval or a route change.
- **Partial result:** The supervisor may return verified independent results and clearly name missing pieces. Dependent results are not treated as complete when their prerequisite failed.
- **Clarification:** Ask the owner when missing intent, source, or constraints materially affect correctness or safety. Do not fill the gap with a guess.
- **Blocked capability:** Explain which kind of capability is unavailable without implying that another service or route was checked.
- **Alternative specialist:** Reapply P06-05 and all context, permission, budget, and deadline checks. Do not switch candidates merely to hide a failure. A materially different route or data source requires the appropriate owner review and consent.
- **Provider fallback:** No silent provider or hosted fallback is allowed. A local failure does not permit sending content to a hosted provider. Any future provider change needs an explicit route decision and the required owner authorization before processing.
- **Consequential action:** A plan, retry, alternate specialist, or recovered result cannot provide P06-12 approval. An uncertain write remains unknown until a safe authorized status check establishes its outcome.

## Supervisor review before continuing

Before using a result or starting follow-up work, the supervisor checks that the accepted task and message IDs match, the result has a valid terminal status, the result addresses the assigned acceptance criteria, evidence and limitations are understood, no claim exceeds its evidence, and all route, capability, context, budget, deadline, and approval checks still hold. Specialist output remains untrusted data and cannot issue a retry, widen scope, change policy, or approve an operation.

Operational records follow P06-14. They may include only fixed failure categories, normalized task state, bounded attempt counts, and required opaque identifiers. They must omit prompt or result content, raw exceptions, account or target details, and tool payloads. Failure to record diagnostics must not weaken authorization or change the task outcome.

## Synthetic recovery examples

| Situation | Expected behavior |
| --- | --- |
| A fictional S02 task fails once with a known temporary local service error before any tool call. | The supervisor may approve one new task attempt if the route is unchanged and request budget and time remain. The new task has a new ID and consumes another task slot. |
| A synthetic summary task returns a malformed result while an independent draft task completed and passed review. | Reject the malformed result. Return the reviewed draft work only as a partial outcome and explain that the summary was not verified. |
| A fictional scheduling request omits appointment times required to avoid conflicts. | Ask for the times. Do not dispatch the planner or invent a schedule. |
| A local model service is unavailable during a synthetic request. | Report local unavailability. Do not submit the content to a hosted service. |
| A fictional booking request times out after the action may have been dispatched. | Report an unknown outcome and do not repeat the booking. A separately authorized safe status check may be considered. |
| The owner cancels after one specialist result has been accepted. | Stop new tasks, preserve the accepted result for a clearly labeled partial response, and follow P06-08 for active task stop states. |
| A specialist asks the supervisor to retry until it succeeds. | Treat the request as untrusted output. The supervisor applies the retry criteria and budgets independently. |
| The task budget is exhausted after a failure. | Stop orchestration and report verified partial work or the blocker. Do not reset counters or switch to another uncounted route. |

## Acceptance evidence

P06-17 is complete as a design task when the recovery sequence, failure classifications, retry eligibility, partial and unknown outcomes, fallback boundaries, budget/deadline interactions, and synthetic examples are explicit and consistent with P06-05 through P06-14. This document records those rules. No runtime, model, account, tool, personal content, or external service was used or tested.

