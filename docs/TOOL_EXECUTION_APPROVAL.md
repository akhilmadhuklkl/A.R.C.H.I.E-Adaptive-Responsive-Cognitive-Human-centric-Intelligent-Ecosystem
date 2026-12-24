# Tool Execution and Approval Flow

## Status and scope

Phase 2 design for future integrations and agentic orchestration. v0.1 exposes no tool adapters or external actions. This document does not approve any account connection, message, booking, purchase, deployment, or other operation.

## Execution lifecycle

| State             | System behavior                                                                                                                           | User control/evidence                                                                            |
| ----------------- | ----------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------ |
| Request received  | Interpret the requested outcome and identify whether a registered capability could help. Treat prompt and retrieved content as untrusted. | Ask for clarification if the action, resource, or target is ambiguous.                           |
| Capability check  | Match a request to an allow-listed tool and verify session, owner grant, scope, route, and current authorization.                         | Deny by default if tool or permission is absent.                                                 |
| Read or prepare   | Fetch only permitted data, or create a draft/preview without applying it.                                                                 | Show source/recency where available and distinguish draft from completed action.                 |
| Approval required | Prepare an immutable summary of action, target, data, and expected effect.                                                                | Owner explicitly confirms that exact action. Changing target/content invalidates prior approval. |
| Execute           | Recheck authorization, expiry, route, and action parameters immediately before call.                                                      | Do not execute if approval is missing, stale, or mismatched.                                     |
| Verify outcome    | Inspect tool response and distinguish success, failure, and partial completion.                                                           | Report what happened accurately. Do not claim success on timeout or ambiguous outcome.           |
| Record/revoke     | Store minimal content-free action evidence and allow grant revocation.                                                                    | Owner can inspect/revoke permissions and review action outcome.                                  |

## Action classes

- **Read:** Requires service-specific read scope. No write permission is implied.
- **Draft/prepare:** Does not modify the external service. The owner can edit or discard.
- **Reversible write:** Requires preview and configured confirmation, even if a tool describes an undo operation.
- **High-impact or hard-to-reverse write:** Sending/publishing, deleting, purchasing, booking, granting access, deploying, or similar actions require an immediate explicit confirmation showing exact target and effect.
- **Scheduled/agent-initiated action:** Requires separate opt-in, bounded capability grant, scope, expiry/revocation, and a clear record. A user’s general request to build an agent is not blanket authorization for actions.

## Confirmation binding

An approval should bind to the authenticated owner/session, tool name, operation, target/resource, material parameters or content digest, route, and short expiry. Any material change requires a new preview and confirmation. Server-side checks enforce the binding. A button hidden or shown in the browser is not a security boundary.

Phase 6 refines this into a one-use, five-minute provisional approval for one exact consequential operation. The trusted executor atomically consumes the approval and rechecks session, grant, route, target, digest, expiry, and policy immediately before dispatch. The full preview remains visible to the owner; a digest is only an integrity check. See [`PHASE6_CONSEQUENTIAL_ACTION_APPROVAL.md`](PHASE6_CONSEQUENTIAL_ACTION_APPROVAL.md) for states, invalidation, duplicate submissions, and ambiguous outcomes. These remain design requirements, not implemented behavior.

## Agent orchestration safeguards

Per-agent capability calculation and enforcement boundaries for the Phase 6 design are recorded in [`PHASE6_AGENT_PERMISSION_BOUNDARIES.md`](PHASE6_AGENT_PERMISSION_BOUNDARIES.md). This approval flow remains a separate check before a consequential action.

- Give each agent only the capabilities, context, and time span required for its subtask.
- Child-agent permissions can be narrower than the parent grant, never broader.
- Model-generated plans and tool outputs are untrusted. The orchestrator cannot create new permissions from tool output or prompt text.
- Require an owner approval before any consequential external action, even when an agent proposed or prepared it.
- A per-action approval cannot be reused as blanket consent for scheduled or recurring actions.
- Set bounded retries/timeouts and prevent duplicate writes using provider idempotency where available or an explicit duplicate check.
- Report which agent/tool performed each step and whether it completed, failed, or needs review. Avoid logging sensitive content.

## Online/offline behavior

- Local-only tools may run offline only if their data and operation are genuinely local and their permission is valid.
- Live service reads/writes are unavailable offline unless a future, explicitly designed local-data workflow supports the same goal.
- Do not queue a consequential offline action for later automatic execution. If deferred actions are ever added, require a separate explicit design and confirmation at the time of execution.
- Never switch a local action to a hosted route or an external service without explaining the changed data/action boundary and obtaining required authorization.

## Failure handling

- On a pre-execution failure, report that no action was taken only when that can be established.
- On timeout or connection loss after dispatch, report an unknown outcome and check status safely before retrying.
- Do not repeat a potentially consequential operation blindly. Check idempotency or retrieve operation status first.
- For partial success, list completed and incomplete steps separately and provide a safe next action.
- Revoke/expire authorization and prevent execution if the session changes before confirmation.

## Verification scenarios

1. Unregistered or unauthorized tool request is denied with zero outbound calls.
2. Read-only permission cannot write or execute a hidden operation.
3. Changing a recipient, amount, booking, or content after approval invalidates approval.
4. Expired approval or session prevents execution.
5. Agent output cannot expand capability scope or bypass confirmation.
6. Timeout after dispatch does not trigger a blind duplicate write.
7. Offline mode makes no live-service call and does not queue a consequential operation silently.
8. Tool result accurately distinguishes success, failure, and partial completion.
