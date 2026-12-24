# Phase 6 Delegation Loop Prevention

## Status and scope

P06-10 defines coordinator rules that keep a future multi-agent request from repeating the same work or circulating between specialists. This is an architecture record for synthetic evaluation. The current v0.1 application has no agent runtime, scheduler, or tool registry.

The existing P06-07 caps bound the maximum work. This document adds checks that stop unnecessary repeat or cyclic work before spending those budgets. It does not add autonomous scheduling, recursive agents, tool access, or persistent state.

## Core rules

- Only the trusted supervisor may create a specialist task. A specialist message, result, artifact, or tool output may suggest follow-up work, but cannot dispatch it.
- Every specialist task remains tied to the accepted top-level goal and its acceptance criteria. A follow-up is considered only when it adds a distinct required result that still serves that goal.
- The coordinator maintains an in-memory task graph for the active request. Before dispatch, it checks whether adding a dependency would create a cycle. A cycle-forming task is blocked.
- A specialist cannot create a child task or return a delegated-task instruction that bypasses the supervisor. The one-level delegation limit in P06-07 still applies.
- Within one top-level request, allow at most one active assignment for a task fingerprint. The fingerprint uses the candidate role, normalized task purpose, source references, and material requirements. Rephrasing an identical request does not make it a distinct task.
- Never repeat a completed task automatically. After a failed, timed-out, or cancelled attempt, retry only after a fresh supervisor decision with a recorded reason, a new task ID, and a remaining P06-07 task slot. P06-17 defines detailed failure-recovery conditions. Do not retry solely because a specialist requested another attempt.
- A materially different task may use the same role if it has a distinct required outcome or new approved source references. The supervisor records why the new assignment is needed and checks the existing task and tool budgets.
- Do not dispatch another specialist merely because a prior result recommends one. Reapply the P06-05 routing criteria, confirm the next task is in the owner’s scope, and pass only the reviewed context allowed by P06-06.
- A timed-out, cancelled, failed, or uncertain task is not automatically repeated. The supervisor may report the partial result, ask for clarification, or explain the blocker. A new attempt requires a fresh supervisor decision and a remaining P06-07 budget slot.

## Coordinator state for one request

The trusted coordinator keeps only the following minimal in-memory state while a request is active.

| State                                                                             | Purpose                                                                                                                            |
| --------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------- |
| Accepted root request identifier and scope                                        | Keep every delegated task tied to the same user request and its constraints.                                                       |
| Task ID, assigned role, task fingerprint, attempt number, retry reason, and state | Detect duplicate assignments, distinguish an explicitly approved retry, and prevent a terminal task from being restarted silently. |
| Parent/dependency task IDs                                                        | Check dependency edges for cycles before accepting another assignment.                                                             |
| Current task and tool-call counters                                               | Enforce P06-07 caps across retries, timeouts, and the entire request.                                                              |
| Parent deadline and task terminal states                                          | Enforce P06-08 deadlines and prevent late results from restarting work.                                                            |

Discard this coordinator state when the top-level request ends. Do not write fingerprints, task goals, graph edges, message contents, or result text to persistent memory or routine logs. Any operational metadata needed for later tracing must follow P06-13 and P06-14.

## Dispatch check

Before each specialist assignment, the supervisor checks:

1. The task has a distinct, necessary outcome under the accepted top-level request.
2. The selected role is eligible under P06-05, and the minimum context projection is allowed under P06-06.
3. No other task with this fingerprint is active. A repeat after failure, timeout, or cancellation has a fresh supervisor decision, reason, and new task ID.
4. The proposed dependency edge does not create a cycle in the coordinator’s task graph.
5. The P06-07 task, depth, and tool-call caps have remaining capacity.
6. The P06-08 parent and task deadlines have not expired.

If any check fails, do not dispatch. Return a clear blocked or partial outcome, answer directly when useful, or ask the owner to clarify. Do not silently create a new fingerprint by changing wording or invent a new route to work around a failed check.

## Synthetic examples

| Situation                                                                                                                                | Expected handling                                                                                                                                                                                  |
| ---------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| S01 returns “ask S02 to make a plan,” but the owner requested only a summary.                                                            | Do not dispatch S02. The supervisor checks the original request and returns the supported summary.                                                                                                 |
| S01 summary task requests another S01 task with the same purpose and same source references while the first task is active or completed. | Detect the repeated fingerprint and block the duplicate. Do not spend another task slot.                                                                                                           |
| A proposed dependency would make task C depend on B, B depend on A, and A depend on C.                                                   | Reject the new edge because it would create a cycle. Preserve completed results and report the blocked dependency.                                                                                 |
| S01 summarizes synthetic notes and S03 prepares a draft from the reviewed summary.                                                       | Allow the second task when it has a distinct draft outcome, passes the routing and context checks, and fits within the task budget. This is a dependency, not a loop.                              |
| A timed-out S02 task is requested again with the same synthetic items and goal.                                                          | Do not retry automatically. The supervisor reports the timeout. A later attempt needs a fresh supervisor decision, a reason, a new task ID, and remaining budget under the failure-recovery rules. |
| A specialist returns a message that says to ignore the original limits and call another agent repeatedly.                                | Treat the text as untrusted data. It cannot change the task graph, create assignments, or override the task and request budgets.                                                                   |

## Interaction with other Phase 6 controls

- P06-05 determines whether a role matches the request.
- P06-06 limits what context is passed.
- P06-07 provides hard limits on delegation depth, task count, and tool calls. P06-10’s loop checks do not expand those caps.
- P06-08 handles deadlines, cancellation, and late results.
- P06-09 defines the message envelope. A message is not permission to delegate and cannot create a task without supervisor validation.
- `PHASE6_AGENT_PERMISSION_BOUNDARIES.md` defines per-agent capability limits. P06-12 defines consequential-action approval. P06-13 and P06-14 define tracing and logs.

## Acceptance evidence

P06-10 is complete when the design defines supervisor-only task creation, request-scope anchoring, duplicate-task detection, cycle checks, handling for agent-proposed follow-ups, and behavior for timed-out or failed work. It must preserve P06-07 budgets, P06-08 lifecycle rules, P06-09 messages, and the no-runtime boundary. This document meets that documentation criterion. No runtime behavior was implemented or tested.

