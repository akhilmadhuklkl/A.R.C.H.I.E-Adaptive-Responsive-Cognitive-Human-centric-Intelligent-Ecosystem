# Phase 6 Delegation Depth and Tool Call Limits

## Status and scope

P06-07 sets conservative initial limits for a future multi-agent request. These are design defaults for synthetic evaluation, not values enforced by the current application. There is no agent runtime, tool registry, or external action endpoint in v0.1.

The limits cap orchestration work within one accepted top-level request. They do not grant access, approve an action, define timeouts or cancellation, or limit the data volume of a tool response. Existing authorization and approval controls remain required for any future tool call.

## Recommended initial limits

| Limit                                  |                  Initial cap | Counting rule                                                                                                                                   |
| -------------------------------------- | ---------------------------: | ----------------------------------------------------------------------------------------------------------------------------------------------- |
| Specialist delegation depth            | 1 level below the supervisor | The supervisor is depth 0. A specialist is depth 1. Specialists cannot create child agents or delegate work themselves.                         |
| Specialist tasks per top-level request |                      3 total | Count each specialist task when the trusted coordinator accepts it for dispatch. A retry or replacement specialist task uses another task slot. |
| Tool calls per specialist task         |                      3 total | Count each adapter invocation before dispatch, including denied attempts, retries, and calls with uncertain outcomes.                           |
| Tool calls per top-level request       |                      6 total | Count all adapter invocations across the request, using one coordinator-owned counter.                                                          |

These small caps are a starting design choice. P06-16 reviewed representative routing decisions but did not measure task completion or cap use because no multi-agent runtime exists. Changes should be based on measured need, resource use, failure behavior, and the applicable privacy and security reviews. Raising a cap must not bypass the other controls.

## Enforcement rules

- A trusted coordinator owns all counters. Agents cannot increment, reset, or override their own budgets.
- Reserve a call or task slot before dispatch. Do not refund a slot when a call times out, is denied, is retried, or has an unknown result.
- A specialist can return a proposed tool request only if a future reviewed tool interface allows it. The trusted tool boundary checks authorization, route, scope, and required owner approval independently.
- A request that would exceed a cap is not dispatched. Return a clear `blocked` or `partial` task outcome with a budget-limit reason and any useful verified results already obtained.
- Do not silently switch to another specialist, provider, route, or uncounted batch path when a cap is reached.
- Count one adapter invocation as one tool call. A retry or follow-up invocation counts again. A bulk adapter request still counts as one invocation, so each adapter separately needs bounded item, page, and response-size limits.
- Calls made by the supervisor also count toward the top-level tool-call cap. Moving an operation from a specialist to the supervisor cannot bypass the budget.
- The caps do not authorize tools. With the current v0.1 boundary, the permitted tool-call count is zero because no tool registry or action endpoint exists.

## Example budget use

For one synthetic planning request, the supervisor may dispatch up to three independent bounded specialist tasks. If the first task makes two allowed adapter calls and the second makes one, three of the request’s six total tool calls have been used. A timed-out call still consumes its slot. If another task then asks for a fourth call of its own, that call is blocked before dispatch. The supervisor reports the limit and may return the supported partial work. It does not reset the budget or send the request to a hosted provider.

If a task needs a second specialist to build on the first task’s result, the supervisor may dispatch that as another task within the three-task limit. The new task receives only the reviewed minimum context defined in P06-06. The first specialist cannot launch it directly.

## Measurement and later review

P06-15 defines synthetic behavior scenarios, and P06-16 reviews representative routing design. Neither measures runtime task completion, useful partial-result rates, cap-hit frequency, latency, or resource use. Those measurements remain future implementation work. P06-08 separately defines timeouts and cancellation. `PHASE6_INTER_AGENT_MESSAGES.md` defines the message envelope, and `PHASE6_LOOP_PREVENTION.md` defines duplicate and cycle checks. `PHASE6_AGENT_PERMISSION_BOUNDARIES.md` defines per-agent capability boundaries. P06-12 defines consequential-action approval. These limits remain provisional until implementation tests exercise budget reservation, concurrent requests, retries, denied calls, and unknown outcomes.

## Acceptance evidence

P06-07 is complete when the design states a maximum delegation depth, per-request task cap, per-task and per-request tool-call caps, counting rules, fail-closed cap behavior, and the boundary between a call-count limit and other controls. It must also preserve the current zero-tool v0.1 state and identify evaluation follow-up. This document meets that design criterion. No runtime enforcement was implemented or tested.

