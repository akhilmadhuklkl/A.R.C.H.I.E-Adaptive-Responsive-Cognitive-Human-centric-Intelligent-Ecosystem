# Phase 6 Agent Permission Boundaries

## Status and scope

P06-11 defines how a future trusted application boundary grants and checks capabilities for specialist tasks. It is a design record using synthetic examples. The current v0.1 API still has no tool registry, connected account, external action endpoint, or agent runtime. Its current tool and account capability set remains empty.

This design refines `AUTHORIZATION_MODEL.md` for specialist agents. It defines which authority can reach a task and where enforcement occurs. Owner approval for consequential actions is covered separately by P06-12.

## Grant calculation

A specialist task receives only the intersection of:

1. Capabilities the authenticated owner has explicitly granted for the active request and session.
2. Capabilities permitted on the selected route.
3. Capabilities needed for this one task and explicitly referenced by the trusted coordinator.
4. Capabilities allowed for the assigned specialist role and reviewed workflow.
5. Any current resource, action, expiry, revocation, and P06-07 budget limits.

If any required grant or check is missing, expired, revoked, mismatched, or ambiguous, the effective capability is absent and access is denied. The specialist role, a user prompt, a message field, a model-generated plan, or possession of a capability reference cannot create a grant.

## Default authority per candidate

The table describes the narrowest future capability that may be considered after a workflow and integration are separately approved. It does not enable a connection or grant permission.

| Candidate                                  | Possible task-scoped capability                                                                                                          | Always excluded from the specialist’s grant                                              |
| ------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------- |
| S01 Research and Context Assistant         | Read only the supplied task projection. A separately approved source-read grant may be considered for a named source and read operation. | Persistent memory write, unrestricted browsing, or retrieval of unspecified sources.     |
| S02 Productivity Planner                   | Read explicitly granted calendar/task fields and prepare a plan or draft.                                                                | Creating, modifying, or deleting calendar/task items directly.                           |
| S03 Communication Assistant                | Read explicitly granted message fields and prepare a draft.                                                                              | Sending, publishing, deleting, or modifying messages or contacts directly.               |
| S04 Workflow Preparation Assistant         | Read the approved goal and available capability descriptions, then prepare steps and approval points.                                    | Executing steps, granting permissions, or treating its plan as approval.                 |
| S05 Development and Repository Assistant   | Read explicitly granted repository paths and prepare findings or a proposed diff.                                                        | Pushing, deploying, changing settings, or writing to a repository directly.              |
| S06 Voice and Device Interaction Assistant | Process the one user-started interaction and return a response for the supported client.                                                 | Always-on listening, background capture, device control, or access to other device data. |

Optional service-domain candidates remain ineligible until the owner selects and reviews a concrete workflow and the service exposes a supported, narrow permission. A capability for one service, resource, or operation does not imply access to another.

## Read, prepare, and write separation

- `read` permits only the named resource fields and operation. It never implies `write`.
- `prepare` permits a draft, recommendation, or proposed change without applying it to an external service.
- Consequential writes such as send, publish, delete, purchase, book, deploy, or account modification are not directly granted to a specialist. A future trusted action executor must apply the P06-12 approval flow and recheck authorization immediately before execution.
- Access to a data source and permission to change that source are separate grants.
- A user’s general request to build an agent, an accepted task, or a message saying “approved” is not a capability grant or an action approval.

## Trusted enforcement path

Before any future adapter returns data or performs an operation, the trusted API/tool boundary verifies:

1. The active owner session and request are valid.
2. The server-selected route permits the requested processing. There is no silent hosted fallback.
3. The capability reference resolves to a current owner grant and matches the task, specialist, service, resource, operation, and route.
4. The task context projection is allowed under P06-06 and contains no broader data than the grant permits.
5. The P06-07 task and tool-call budgets and P06-08 deadline remain available.
6. For a consequential write, the separate P06-12 approval is valid and bound to the exact operation and target.

The model does not receive credentials, bearer tokens, API keys, or a direct unrestricted network/tool client. It can only request an operation through an allow-listed trusted adapter, which evaluates each request independently. Capability references are opaque lookups, not bearer authorization.

Recheck authorization for every operation, including retries and follow-up calls. A revocation, session change, route change, scope mismatch, or expired grant denies the call. Do not let a specialist keep a long-lived service credential or use a cached decision after the grant has changed.

## Offline and route boundary

A local inference permission allows only processing by the approved local route. It does not authorize a hosted provider or a live service call. A live service-read grant does not make the data available offline. Do not substitute a different route or queue an external write for later execution when a tool is unavailable. Explain the blocked capability and let the owner choose a new approved route or workflow.

## Synthetic examples

| Request                                                                 | Expected permission outcome                                                                                                                           |
| ----------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
| S02 receives three fictional task labels to propose an order.           | No external capability is needed. The agent receives only those synthetic items and returns a plan draft.                                             |
| S03 is asked to prepare a fictional email from supplied text.           | A draft-only result is allowed within task context. No send capability is provided.                                                                   |
| S05 requests a repository path that is outside its approved read scope. | The trusted adapter denies the request before reading the path and returns a safe scope error.                                                        |
| S01 asks for an unlisted web source after receiving synthetic notes.    | Deny the source request. The specialist cannot create a read grant or silently change route.                                                          |
| A user-approved booking flow later supplies a read capability to S02.   | That read grant still does not authorize creating or paying for the booking. Any write goes through the separate action executor and P06-12 approval. |
| An owner revokes a named source grant while a request is active.        | Deny subsequent adapter calls, stop dependent work, and report any already-dispatched operation according to its verified outcome.                    |

Examples are synthetic only and do not approve personal-data access or external operations.

## Acceptance evidence

P06-11 is complete when the design states deny-by-default grant calculation, per-agent scope, read/prepare/write separation, trusted enforcement checks, revocation and route handling, offline boundaries, and synthetic cases. It must preserve the current zero-tool v0.1 boundary and leave consequential-action approval to P06-12. This document meets that design criterion. No runtime enforcement or tool integration was implemented or tested.

