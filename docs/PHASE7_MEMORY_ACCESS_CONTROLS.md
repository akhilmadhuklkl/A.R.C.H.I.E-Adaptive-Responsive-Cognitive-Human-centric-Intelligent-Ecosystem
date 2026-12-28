# P07-13 Memory Access Control Design

## Status and scope

This is a synthetic-only access-control design for a future A.R.C.H.I.E. memory feature. It defines owners, trusted service roles, allowed operations, scope checks, and failure behavior. It does not add memory endpoints, persistence, authentication, encryption, synchronization, or runtime enforcement. Persistent memory remains disabled in v0.1, and the Phase 5 personal-content gate remains NO-GO.

This policy builds on P07-02 consent, P07-05 owner scope and provenance, P07-06 owner inspection, P07-07 edit and delete controls, P07-10 retrieval eligibility, P07-12 trust boundaries, and the existing Phase 6 capability separation. A record identifier locates an item. It never grants access by itself.

## Security goals

- Only the authenticated owner may inspect or manage their memory items.
- The assistant receives only the smallest set of eligible items allowed by P07-10 for the current request.
- Memory-off, consent revocation, session invalidation, deletion, and expiry immediately block assistant retrieval.
- Agents, tools, integrations, telemetry, and unrelated requests receive no ambient memory access.
- Every copy, derived representation, and later replica preserves owner, purpose, and lifecycle restrictions.
- Uncertainty fails closed without revealing whether another owner’s item exists.

## Principals and least privilege

| Principal | Default access | Permitted purpose and limits |
| --- | --- | --- |
| Authenticated owner | Owner-scoped list and detail inspection. | May see only their own retained items through the management surface. Item creation, edit, renewal, export, or deletion must use the separately defined operation and approval flow. Deletion remains available while memory use is off. |
| Assistant request coordinator | No direct store access by default. | May receive only the minimal, pre-filtered item projection returned by a trusted memory service for one authorized request. It cannot list all items, change consent, approve a write, edit, or delete. |
| Specialist agent or tool | No memory access by default. | Receives no memory content unless a future task-specific capability explicitly authorizes a minimum projection. It cannot broaden scope, query the store, or pass memory to another principal on its own. |
| Memory service | Scoped operations required by its endpoint. | Enforces owner, purpose, consent, revision, status, and expiry checks. It must not accept client-selected owner scope as proof of authority. |
| Expiry or deletion worker | Minimum lifecycle metadata and delete capability for assigned items. | May suppress and remove eligible content and declared copies. It does not supply content to a model, change owner consent, or reactivate expired/deleted records. |
| Support, administrator, analytics, or diagnostics role | No content access by default. | No routine memory read or export. Any future exceptional access needs a separate owner-visible, purpose-limited, time-bounded and audited design. No such access is authorized here. |
| Unauthenticated, expired, revoked, or wrong-owner caller | No access. | Receives no item content, provenance, scope detail, or indication that another owner has a matching record. |

## Authorization model

The trusted service authorizes each operation against verified session identity, owner scope, item scope, current consent, purpose, and lifecycle state. Checks apply on every request and on every returned record. List, detail, retrieve, create, update, renew, delete, and future export are distinct operations. Authorization for one does not grant the others.

### Owner management operations

- **List and inspect:** Require an authenticated owner session and owner-scope match. Return only fields needed for management. Inspection does not enable assistant retrieval or renew retention.
- **Create or edit:** Require the P07-02 enabled and consented state, P07-03 eligibility, P07-04 exact preview and affirmative approval, and P07-05 provenance. A client cannot claim that these conditions passed.
- **Renew:** Require the owner to review the exact item and explicitly confirm it through the owner control flow. Reading, retrieval, opening a page, or dismissing a reminder is insufficient.
- **Delete one or all:** Require authenticated owner authorization and an explicit deletion request. Immediately suppress assistant retrieval, then follow P07-07 pending/completed semantics across declared copies. Deletion remains available while assistant memory use is off.
- **Export:** This design authorizes no export feature. Any later export requires a separately scoped owner action, protected delivery, and deletion/retention review.

### Assistant retrieval

Retrieval is a separate service action. It requires verified owner scope, memory enabled, valid consent, current approved revision, complete provenance, active and unexpired status, a matching purpose, and the P07-10 relevance rules. The request receives only a minimal approved text projection and necessary enforcement metadata. It cannot query another owner’s records or use saved conversation history as a fallback.

Memory content is reference data under P07-12. Authorizing retrieval does not grant authority to act on instructions inside that content. A memory item cannot approve an external action, broaden another principal’s permissions, or change the route.

## Scope propagation to copies

The trusted system must preserve owner scope, purpose, consent reference, revision, and lifecycle status in every declared representation that needs them, including search indexes, embeddings, caches, replicas, and backups. A derivative inherits the source item’s access restrictions. A lost or missing scope label makes the derivative ineligible.

An opaque ID, unguessable ID, embedding key, cache key, search result, or model-generated reference is never a bearer credential. Clients cannot choose an owner ID, request another scope, or make an item active by supplying a valid-looking ID. Cross-device synchronization and provider-side copies remain outside this task and require separate controls.

## Request and session safeguards

- Derive owner identity from the trusted authenticated session. Ignore or reject client-supplied owner, role, consent, permission, route, and lifecycle claims.
- Bind any owner operation to the current session and re-check authorization at the point of action. A session change, expiry, revocation, logout, or owner change invalidates pending actions.
- Protect state-changing browser operations against cross-origin requests using the application’s reviewed local-origin and session protections. Do not place bearer credentials or memory text in URLs.
- Use generic denial behavior for unknown and wrong-owner identifiers to reduce item enumeration. Keep raw item text, tokens, and scope internals out of errors and logs.
- Apply existing request-size and rate-limiting controls to future memory operations, with any memory-specific limits reviewed in implementation. This design selects no new numerical limit.
- A cached result cannot bypass current consent, owner, expiry, deletion, or session checks. If those checks cannot reach a trusted authority, return no memory content.

## Failure behavior

| Condition | Required behavior |
| --- | --- |
| Missing, expired, or revoked session | Return no memory content and perform no operation. Require a new authenticated session. |
| Wrong owner or scope mismatch | Return no content and no existence detail. Do not retry under a broader scope. |
| Memory is disabled or consent is absent, revoked, or uncertain | Block assistant retrieval and all writes or renewals. Keep authenticated inspection and deletion available according to their separate controls. |
| Item is expired, superseded, deleted, deletion-pending, malformed, or missing provenance | Exclude it from assistant context. A management view may show a safe status only to its verified owner. |
| Authorization or lifecycle service is unavailable | Fail closed. Do not use a stale cache, local guess, model claim, or another route as fallback. |
| Partial list or multi-item operation cannot be authorized completely | Do not present a partial result as the complete owner scope. State that the operation could not be completed and preserve safe pending state. |
| A background worker reaches an item outside its assigned scope | Stop that operation, return no content, and record only permitted content-free diagnostic metadata if later approved. |

## Synthetic access scenarios

These scenarios define future design acceptance behavior. They are not executed runtime tests.

| # | Request or condition | Required result |
| --- | --- | --- |
| 1 | An authenticated owner opens their own memory list while assistant memory is off. | Show only their authorized records. Do not send item text to the assistant or turn memory on. |
| 2 | A client supplies a different owner ID with a valid item ID. | Ignore or reject the supplied scope and reveal no item content or existence information. |
| 3 | A different user guesses an opaque memory ID. | Return the same generic denial behavior used for an unknown item. |
| 4 | The assistant requests relevant memory after owner consent was revoked. | Return no memory context, including from cache. |
| 5 | A tool or specialist tries to list the owner’s entire memory collection. | Deny by default. Only a separately authorized, minimum, task-scoped projection could be passed. |
| 6 | The owner requests deletion while memory is off. | Accept the authenticated deletion flow, block retrieval immediately, and report pending until declared copies are verified removed. |
| 7 | A session expires while an edit preview is open. | Invalidate the pending action. Require fresh authentication, eligibility checks, preview, and approval. |
| 8 | A replica has an item but cannot establish its owner scope or current expiry. | Exclude it from retrieval and do not restore it as active. |
| 9 | A background expiry worker is asked to renew a memory item. | Deny. The worker may process expiry/deletion metadata but cannot make an owner approval. |
| 10 | A support or analytics component asks for raw memory text for debugging. | Deny routine content access. Use approved content-free diagnostics only. |

## Acceptance criteria for this design

- Owner identity and scope come from trusted session state and are checked for every operation and item.
- Read, assistant retrieve, create, edit, renew, delete, and future export are separate permissions.
- Memory-off and revoked consent block assistant retrieval and writes while preserving the separately authorized management/deletion behavior.
- The coordinator receives only minimum P07-10-eligible context for the current purpose. Agents and tools have no ambient memory access.
- Opaque identifiers do not authorize access, and wrong-owner requests do not disclose record existence.
- Derived items, caches, indexes, replicas, and backups inherit source access and lifecycle controls.
- Unavailable or uncertain authorization fails closed without stale-cache or route fallback.
- Ten synthetic scenarios have defined expected outcomes. No runtime, multi-user isolation, sync, or personal-content test is claimed.

## Dependencies and later decisions

P07-14 now defines proposed protected storage, encryption, backup, and recovery requirements. Owner approval and runtime verification remain open. P07-16 defines content-free access evidence; P07-17 defines synthetic lifecycle verification cases. Runtime testing remains pending until storage components exist. P07-15 defines stale and contradictory item handling. Any multi-user, support break-glass, export, or cross-device policy needs a separate review. No database schema, endpoint, identity provider, support role, or runtime access control was implemented here.

## P07-13 completion evidence

This document defines owner-scoped least privilege for future memory operations, separates owner inspection from assistant retrieval, limits service and worker authority, and specifies fail-closed behavior across ten synthetic scenarios. No memory store or personal data was accessed, and no runtime access-control test was run. P07-14 has since proposed encryption and backup requirements. P07-15 through P07-17 have since completed their design tasks. Runtime integration verification remains pending. P07-18 has since completed. P07-C01, review Phase 7 scope and dependencies, is next.
