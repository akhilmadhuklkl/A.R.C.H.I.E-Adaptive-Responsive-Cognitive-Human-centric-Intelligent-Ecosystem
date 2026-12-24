# Phase 6 Specialist Timeout and Cancellation Rules

## Status and scope

P06-08 defines initial deadlines and cancellation behavior for a future specialist orchestration flow. This is a design baseline for synthetic evaluation, not behavior enforced by the current application. v0.1 has no specialist runtime or tool registry.

These rules bound how long orchestration waits and how it reports incomplete work. They do not guarantee that an inference provider or external tool stops processing after a client disconnects. Provider behavior remains implementation-specific and must be verified before the product claims that work or billing has stopped.

## Initial deadlines

| Deadline                           | Initial value | Rule                                                                                                                                                                                          |
| ---------------------------------- | ------------: | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Specialist task                    |    60 seconds | Start when the trusted coordinator accepts the task for dispatch. The task’s absolute deadline is the earlier of 60 seconds after start or the parent request deadline.                       |
| Top-level orchestration request    |   120 seconds | Includes supervisor coordination, specialist work, result review, and final response preparation. Child tasks inherit the remaining time. Starting another task does not reset this deadline. |
| Cancellation acknowledgement grace |     2 seconds | Use one shared grace window for the active cancellation request. If it ends without acknowledgements, stop waiting and report which stop states remain unconfirmed.                           |

The 60-second task limit matches the current local inference request timeout as an initial planning reference. The 120-second request limit permits bounded coordination while still giving the user a clear end point. A user-triggered cancellation may take up to two additional seconds to gather stop acknowledgements before reporting. These are provisional values for later synthetic evaluation in P06-15 and P06-16.

## Deadline handling

- Use a monotonic clock for elapsed deadlines so clock changes do not extend a task.
- Create the top-level deadline once. Pass each specialist the earlier of its task deadline and the remaining parent deadline.
- Reserve P06-07 task and tool-call budget before dispatch. Time spent waiting, cancellation, or cleanup still counts against the top-level deadline.
- When the deadline expires, do not dispatch more work or start an automatic retry. Signal cancellation to active tasks and return the supported result already available.
- Report a result as `timed_out` when the task deadline expires before a valid terminal result is accepted. The supervisor can report the top-level request as partial if it has useful verified outputs from other tasks.
- A timeout after a tool or provider call may leave its outcome unknown. Do not repeat a potentially consequential call blindly. Follow the per-agent capability boundary in `PHASE6_AGENT_PERMISSION_BOUNDARIES.md`, the approval flow in P06-12, and the failure-recovery rules in P06-17.

## User and supervisor cancellation

1. A user cancellation request immediately stops the client from presenting additional output as complete and sends one cancellation request to the trusted coordinator.
2. The coordinator marks the top-level request as cancelling, prevents new specialist tasks from being dispatched, and signals cancellation to every active child task and cancellable in-flight call.
3. Tasks that have not started are marked `cancelled` without dispatch. Completed results remain available to the supervisor for a truthful partial response.
4. The coordinator uses one shared two-second acknowledgement window for all cancellation targets. It then stops waiting and records which targets acknowledged cancellation and which have an unknown stop state.
5. The supervisor returns the accepted completed results, identifies unfinished work, and explains whether active computation is confirmed stopped or remains unknown. Partial output is not presented as a complete result.

A cancellation request is not proof that the specialist process, model provider, or remote service has stopped. For an external operation that may have been dispatched, report the outcome as unknown until a safe status check confirms it. Never automatically retry a write, send, purchase, booking, or other consequential operation after cancellation.

## Terminal-state and race rules

- Each task and top-level request accepts exactly one terminal outcome. Repeated completion, timeout, or cancellation signals after a terminal result are ignored for user-facing state and retained only as minimal operational metadata if the future logging policy permits it.
- If a valid completed result is accepted before cancellation or deadline handling wins, preserve that result. If cancellation or timeout wins first, do not later change the visible result to completed.
- If completion and cancellation arrive at effectively the same time, the trusted coordinator’s serialized state transition determines the winner. A late result may be discarded from the response and must not trigger new work.
- Cancellation and timeout do not refund specialist-task or tool-call budgets from P06-07.
- A late result must not restart a request, create new child work, or cause a hidden retry.

The state-transition rules are architectural requirements. The message types and envelope are defined in `PHASE6_INTER_AGENT_MESSAGES.md`. Transport, persistence, and durable idempotency remain implementation concerns.

## Result statuses

The specialist result schema in `PHASE6_AGENT_IO_SCHEMAS.md` uses task-level statuses `completed`, `partial`, `needs_input`, `blocked`, `failed`, `timed_out`, and `cancelled`. A task result does not determine the top-level request status by itself. The supervisor combines accepted results and reports gaps, uncertainty, or cancellation clearly. `outcome_unknown` describes uncertainty about a possible external side effect, not a task status. Keep that operation uncertainty separate from the task’s terminal status and explain both without asserting that the operation succeeded or failed.

## Synthetic examples

| Scenario                                                                         | Expected handling                                                                                                                                                             |
| -------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| A synthetic S02 planning task returns a valid result after 40 seconds.           | Accept the result if the parent request is still active.                                                                                                                      |
| A synthetic S01 task reaches 60 seconds with no valid result.                    | Signal cancellation, mark the task `timed_out`, and do not automatically retry.                                                                                               |
| The user cancels while S03 is preparing a fictional message draft.               | Stop new output, cancel active work, mark unfinished tasks `cancelled` if acknowledged, and show only a clearly labeled partial draft if a valid result was already accepted. |
| A cancellation signal is sent but no acknowledgement arrives within two seconds. | Report that cancellation was requested and the stop state is unknown. Do not claim computation stopped.                                                                       |
| A tool call may have reached a service before timeout.                           | Report the outcome as unknown. Do not repeat the operation until a safe status check and applicable authorization allow it.                                                   |
| One task completes and a second task times out.                                  | The supervisor may return supported completed work as partial and identify the missing result.                                                                                |

These scenarios use synthetic data and do not verify provider or external-service behavior.

## Acceptance evidence

P06-08 is complete when the design sets specialist and top-level deadlines, specifies cancellation propagation and acknowledgement behavior, defines terminal-state races and late-result handling, updates task result statuses, and requires honest partial or unknown reporting. It must also account for P06-07 budgets and preserve the current no-runtime boundary. This document meets that documentation criterion. No runtime behavior was implemented or tested.

