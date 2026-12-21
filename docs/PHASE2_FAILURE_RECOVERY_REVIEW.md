# Phase 2 Failure and Recovery Review

## Status and scope

This review checks the current failure behavior in `FAILURE_RECOVERY.md`, `API_CONVENTIONS.md`, and `REQUEST_ROUTING.md` against the browser-first architecture. It defines design and test expectations only. The application, local inference runtime, transport, and providers have not yet been implemented or selected, so no runtime behavior is claimed as verified. v0.1 remains active-conversation text only, with no persistent personal memory, integrations, or external actions.

## Request states and invariants

| State/outcome | Required user-visible result | State and recovery invariant |
|---|---|---|
| Queued or pre-dispatch rejection | Explain why the selected route is unavailable or the request is invalid. | No inference dispatch occurred. Keep route unchanged; user may edit or explicitly select another permitted route. |
| Dispatched and responding | Show progress and allow cancellation where supported. | Request remains bound to its initial route. Do not imply provider cancellation unless the provider confirms it. |
| Completed | Show only a response with a terminal completed state. | Exactly one terminal outcome is recorded for the request. |
| Rejected or failed before dispatch | Show a safe, actionable failure. | Retry is a new explicit request after appropriate correction or readiness check. |
| Timeout or connection lost after dispatch | Say the outcome is unknown or incomplete when dispatch/response status cannot be established. | Do not blindly resubmit. Reconcile status if the selected transport/provider supports it, or offer an explicit new request with possible duplicate inference/cost disclosed. |
| Partial stream then error | Label received text as incomplete and show the error. | Never concatenate a retry into the partial output as if it were one complete response. Keep prior partial output visibly separate or discard it on user choice. |
| Cancel accepted by client | Stop rendering new output immediately and mark cancelled. | Late chunks and late completion events are ignored after cancellation/reset. Provider-side work/billing may continue unless verified otherwise. |
| Reset during active request | Clear visible and app-managed context, invalidate the old conversation, and stop rendering its later output. | A late response cannot restore or append to the reset conversation. New requests use a new context identifier. |
| Route/runtime becomes unavailable | Report the selected route failure and a recovery choice. | No silent local-to-hosted fallback or route migration, including on retry. |

## Failure paths and expected response

| Failure path | Design expectation | Test evidence
|---|---|---|
| Invalid request, expired session, or oversized input | Reject before inference with normalized error and no request-body echo. | API contract test for status, safe error envelope, and zero provider dispatch. |
| Local runtime absent, starting, crashed, or model missing | Distinguish unavailable/not-ready from completed response. Give a bounded retry or setup/recovery hint. | Fake runtime tests for startup timeout, process exit, and missing model. |
| Offline request needs a live external fact | State that live data is unavailable offline. Do not invent freshness or contact a service. | Offline network capture and response assertion. |
| Hosted provider rate-limits, errors, or times out | Preserve selected route, expose a normalized error and `Retry-After` where valid, and avoid provider diagnostics. | Provider-adapter contract tests. |
| Browser disconnects during streaming | Mark outcome incomplete/unknown and preserve the original route for any new attempt. | Stream disconnect test with route/network trace. |
| Cancellation races with completion or reset | Apply a deterministic terminal-state rule and ignore stale events. | Repeated race tests where cancel/reset and completion are deliberately reordered. |
| Duplicate submit caused by double-click or client retry | De-duplicate only within a defined request lifecycle where supported. Never imply inference was not billed if dispatch may have happened. | Concurrent duplicate request test and request-ID behavior review. |
| Partial output followed by retry | Keep partial output distinct from the new response and explain that a new generation is being requested. | UI state test with synthetic partial text and retry. |
| Application restart | Do not restore app-managed conversation context in v0.1. | Browser/API storage inspection and restart test using synthetic marker text. |
| Future tool action times out after dispatch | Reconcile action state before any retry and require approval again if target or parameters change. This is out of v0.1 and remains gated. | Capability-specific tests before a future action feature is enabled. |

## Cross-document review findings

- Existing `FAILURE_RECOVERY.md` correctly prohibits hidden retry loops, false success, and unsupported provider-cancellation claims.
- `REQUEST_ROUTING.md` correctly keeps requests on one route and disallows silent fallback.
- `API_CONVENTIONS.md` defines normalized timeout, conflict, cancellation, and stream terminal states. The chosen transport must still specify whether a cancelled or disconnected request can be reconciled and how late events are rejected.
- Reset and context isolation need an explicit race test so that a delayed response cannot repopulate a reset session.
- Request identifiers and idempotency behavior remain unresolved. Inference retries may incur cost, and unlike future external writes they do not necessarily have a safe provider-side idempotency guarantee.
- Local runtime startup, health checks, model-not-found errors, and shutdown need concrete recovery details after runtime selection.
- No external actions exist in v0.1. Future action timeout recovery must be reviewed before any integration or agent can execute a write.

## Verification gate

Before release testing is accepted, run the scenarios above for the selected browser, API transport, local runtime, and any approved provider. Record build/environment, criterion ID, route, expected and observed states, and outcome without storing prompt or response text in routine evidence. Resolve all defects that can cause silent route changes, cross-session/context leakage, false completion, or duplicate consequential actions.

This review does not close provider selection, local runtime selection, deployment/authentication, numeric reliability targets, or future tool permissions.
