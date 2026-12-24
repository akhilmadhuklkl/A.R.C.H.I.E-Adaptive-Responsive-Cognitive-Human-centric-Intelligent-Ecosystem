# Authorization and Permission Model

## Status and current boundary

Owner-confirmed v0.1 boundary. The API is local-only for one owner, with no remote access, external integrations, automation, persistent memory, or external action tools. The local API uses one immutable `local-owner` principal as its internal identity model. A valid session is required to authorize requests. It denies tool and account access because no such permission is defined. Remote identity and authorization require a later owner decision.

Authentication proves which user/session is making a request. Authorization decides what that authenticated session may do. A valid session does not imply permission to access every data source or take every action.

## Default policy

- Deny access unless a capability is explicitly declared and granted.
- Grant the minimum scope for one capability and one intended workflow.
- Separate read, draft, and write permissions. A read grant never implies a write grant.
- Scope authorization to the owner, session, integration, resource, and action where applicable.
- Keep authorization checks in the API/tool boundary. UI hiding is not an authorization control.
- Check permission immediately before data access or action execution, not only when a screen loads.
- Explain unavailable or denied actions without leaking private resource data.
- Revocation takes effect for subsequent requests and invalidates cached credentials where supported.

## Capability levels for later phases

| Level                  | Example                                                                              | Default confirmation expectation                                                                                                  |
| ---------------------- | ------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------- |
| Conversation only      | Use the current prompt and active-session turns.                                     | No external action. v0.1 scope.                                                                                                   |
| Local inference        | Process the active context on the owner’s device.                                    | Must show local processing state and respect the offline policy.                                                                  |
| Read integration       | Read a defined calendar, message, activity, or repository resource.                  | Owner must connect the specific service and grant a narrow read scope.                                                            |
| Prepare or draft       | Produce a proposed event, message, code change, or plan without applying/sending it. | User reviews the result. No implicit write.                                                                                       |
| Consequential write    | Send, publish, create, modify, delete, book, purchase, or deploy.                    | Show target and effect and require the configured explicit confirmation immediately before execution.                             |
| Scheduled/agent action | An agent or schedule invokes a previously approved capability.                       | Separate opt-in, bounded scope, expiration/revocation, and auditable execution. Never inherit broad user authority automatically. |

## Multi-agent authorization boundary

Multi-agent orchestration remains a future required capability. The orchestrator and each specialist agent must receive only task-specific context and a narrow capability grant. Delegation may reduce scope, but must not expand it. Agents cannot grant themselves permissions, change approval rules, or use a different tool than the user-approved task allows. Tool adapters enforce permissions independently of model-generated plans.

The Phase 6 per-agent capability calculation, role boundaries, and trusted enforcement checks are recorded in [`PHASE6_AGENT_PERMISSION_BOUNDARIES.md`](PHASE6_AGENT_PERMISSION_BOUNDARIES.md). The exact per-action owner preview, approval binding, expiry, invalidation, and dispatch checks are recorded in [`PHASE6_CONSEQUENTIAL_ACTION_APPROVAL.md`](PHASE6_CONSEQUENTIAL_ACTION_APPROVAL.md).

## Online/offline rules

- A local inference grant permits local model processing only; it does not authorize sending context to a hosted provider. The current API adapter is opt-in, loopback-only, and has no hosted fallback.
- A hosted inference route must be explicitly enabled and follow the selected provider/data policy.
- Do not silently fall back from local to hosted processing after a local failure or network change.
- External services and live third-party data remain unavailable offline unless a separately authorized cached/local workflow is designed.
- Show which route is active before processing when route choice changes where user data goes.

Detailed previews, confirmation binding, execution states, and retry safeguards are in [`TOOL_EXECUTION_APPROVAL.md`](TOOL_EXECUTION_APPROVAL.md).

## Permission lifecycle

1. Identify the requested capability, data, action, route, and required scope.
2. Explain the scope and any external data transfer in understandable terms.
3. Obtain the owner’s grant for that specific capability.
4. Validate authorization server-side or in the trusted local boundary before each use.
5. For a consequential write, present a preview and require explicit confirmation at execution time.
6. Record minimal, content-free evidence of the grant and action outcome where appropriate.
7. Allow the owner to revoke access and verify that later requests fail closed.

## v0.1 authorization checks

- Accept application-session credentials only for the local single-owner API. Reject missing, malformed, expired, revoked, or unknown sessions before any conversation operation.
- Permit browser state-changing requests only from explicitly configured local web origins. Do not expose the API to network interfaces.
- Requests are limited to active-session conversation and the selected local/online inference route.
- There is no tool registry exposed to the model and no external action endpoint.
- A browser request cannot override server-side route, session, or capability policy.
- Missing, expired, or invalid session authorization is rejected before model processing.
- Reset ends the conversation context but does not grant or revoke unrelated service permissions.

## Verification cases

1. An unconfigured integration or tool request is denied and no service is contacted.
2. A read-only grant cannot perform a write action.
3. A session cannot access another session’s conversation or permissions.
4. Revoking a grant causes subsequent access attempts to fail.
5. A local route does not transmit content to a hosted provider after local failure.
6. An agent cannot use capabilities outside its delegated task scope or execute a consequential action without the required confirmation.

## Open design details

Exact permission names, token formats, identity provider, storage for grants, and confirmation UI depend on deployment and integration choices. No service permissions are approved by this architecture document.

## Implemented local v0.1 boundary

Session-bound routes require an active bearer token issued by the process-local session store. Session routes and state-changing `/api/v1` requests require an exact configured browser origin. CORS is restricted to those origins and does not allow credentials. These controls defend the intended browser/API boundary. They do not provide isolation from another process running under the same trusted operating-system account, and browser Origin values are not operating-system identity proof. The API is intended to bind to loopback only. Remote exposure remains out of scope and requires a separate identity and threat design.
