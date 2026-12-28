# Phase 7 failure and recovery behavior review

**Task:** P07-C07  
**Review type:** Synthetic design review  
**Outcome:** Continue to P07-C08 for completion evidence and lessons. Personal-content use remains NO-GO.

## 1. Scope and limits

This review consolidates failure behavior for the future persistent-memory lifecycle, including authentication, consent, storage, retrieval, audit evidence, encryption keys, expiry, deletion, offline copies, backup, and restore. It clarifies how to contain failures, which user-visible state is truthful, and what evidence is needed before claiming recovery.

No memory runtime, backup provider, device, account, key service, or personal content was used. The recovery behaviors below are design requirements, not results of runtime testing. Timeouts, retry counts, operational quotas, and service-level targets remain unset where no owner-approved value exists.

## 2. Safe state model

The following state meanings apply to future owner-visible status and internal reconciliation. An implementation must not use a status word to imply stronger evidence than it has.

| State | Meaning | Permitted claim |
| --- | --- | --- |
| `not_submitted` | The service has not received an authorized operation. | No claim that the operation started. |
| `unknown` | The request may have reached a service, but the system cannot prove whether durable state changed. | “Status unknown” or “could not confirm.” Do not claim accepted or complete. Block affected memory access until trusted state is checked. |
| `accepted_pending` | The trusted lifecycle service durably recorded the operation, but one or more required effects or copies remain incomplete or unverified. | “Request accepted and pending.” Identify only safe, owner-scoped status detail. |
| `processing` | A bounded worker is applying the accepted operation to declared in-scope components. | “Processing.” Do not claim deletion, expiry, or restore completion. |
| `complete` | Every required in-scope effect and copy was independently verified. | Claim completion only for the explicitly enumerated A.R.C.H.I.E.-managed scope. Never imply a third-party provider copy is cleared without its evidence. |
| `failed_recoverable` | The operation did not complete, and a safe, idempotent retry or owner action is available. | State failure without exposing memory or secret details. Preserve tombstones and safe suppression. |
| `failed_blocked` | A required key, owner decision, provider, copy inventory, or integrity condition is unavailable or unsafe to bypass. | State what class of dependency is blocking progress. Do not offer an unsafe bypass. |

Status transition evidence must come from trusted service state. Client text, model output, timestamps supplied by a browser, provider claims without verification, and successful request submission do not establish a transition.

## 3. Failure response and recovery table

| Failure | Immediate containment | Recovery behavior | User-visible status and completion rule |
| --- | --- | --- | --- |
| Authentication expires, changes owner, or cannot be verified | Return no memory content. Invalidate pending writes, previews, renewals, and approvals tied to the old session. | Require fresh authentication and repeat eligibility, preview, and approval checks. Never retry under a broader identity or scope. | State that the operation needs authentication. Do not imply that an uncommitted write or edit occurred. |
| Consent is absent, revoked, memory is off, or its current state cannot be read | Return no assistant memory and perform no create, update, or renewal. | Reconcile trusted consent state. Re-enable only through its separate explicit owner flow. Inspection and deletion stay separately authorized. | State “unavailable” or “off” accurately. No silent re-enable or fallback is allowed. |
| A save or edit preview changes, expires, or the client disconnects before approval | Persist zero candidate or derivative records. | Discard the stale preview. Recreate it from current source and require a fresh owner approval. | State that it was not saved or that status is unknown if the service cannot verify the write outcome. |
| Storage is unavailable, write outcome is ambiguous, or a transaction partially fails | Do not return a success response or expose stale memory. Prevent an uncertain new record from becoming retrievable. | Read back through trusted state before retry. Retry only with an idempotency key and exact owner/purpose/revision binding. Reconcile partial writes without guessing. | Use `unknown` until durable outcome is confirmed, then `failed_recoverable` or a verified accepted state. |
| Provenance, scope, revision, integrity, or lifecycle metadata is malformed or missing | Exclude or quarantine the affected item and all dependent representations. Do not rank or pass it to the model. | Restore only from an integrity-verified source whose owner, consent, revision, and lifecycle state can be reconciled. Otherwise keep it unavailable and seek an authorized owner decision. | State that the item is unavailable or under review. Never silently repair or relabel it. |
| Authorization or retrieval service times out | Return zero memory content. Do not use a cache, local guess, index response, or alternate route to avoid the check. | Retry only after service health is restored and all authorization/lifecycle checks are repeated. | State “memory unavailable” or “could not verify access.” The timeout is not a denial or proof that the record does not exist. |
| Required audit evidence cannot be durably recorded | Block reads and other operations that would expose memory without required evidence. Keep raw content out of fallback logs. | Restore the evidence service, reconcile only from trusted operation state, and retry under defined idempotency rules. | Report that access is unavailable because evidence could not be recorded. Do not fabricate a success event. |
| Owner-authorized deletion is requested while audit or a derivative store is unavailable | Immediately suppress retrieval if the trusted lifecycle state can durably commit the tombstone. If the primary lifecycle state cannot be confirmed, return no content and show `unknown`, not accepted or complete. | Continue copy-by-copy purge after dependencies recover. Record audit status when possible without restoring content. Maintain the tombstone across retries and restore. | Show `accepted_pending` only after durable tombstone acceptance. Show complete only after all declared in-scope copies are verified absent. |
| Delete races with retrieval, save, renewal, or index rebuild | Serialize on trusted lifecycle revision. Once deletion is durably accepted, suppress subsequent retrieval and prevent older operations from reactivating the item. | Reconcile in-flight writes/derivatives by revision and tombstone. Retry purge idempotently. | Keep deletion pending until all copies are reconciled. Do not show a stale item after acceptance. |
| A copy, replica, backup, or provider is offline during deletion or expiry | Suppress locally where trusted state allows and keep the copy marked unresolved. Never label a soft-delete as global completion. | Apply tombstones, current consent, expiry, and revision checks before reconnect sync or restore activation. Verify purge per declared copy. | State pending and identify an owner-safe copy class or dependency. Do not expose raw provider identifiers or memory content. |
| Clock, expiry timestamp, or lifecycle ordering is uncertain | Treat the item as ineligible. Return no memory when validity cannot be established. | Reconcile from trusted service timestamps and monotonic revision/state, not client wall-clock time. | State unavailable or under reconciliation. Never extend retention to make the item usable. |
| Backup upload succeeds but integrity verification fails or is incomplete | Do not mark backup healthy or update last verified backup time. Do not activate the unverified copy. | Quarantine the copy, preserve the previous verified point if it remains valid, and retry only after provider and integrity checks recover. | State backup as failed or stale, not healthy. No recovery-point claim without evidence. |
| Recovery key is absent, invalid, or mismatched | Do not bypass encryption or expose partial plaintext. Keep restored data isolated. | Use only the owner-approved recovery path. If no valid key exists, keep the copy inaccessible and follow separately approved recovery/deletion options. | State that recovery is blocked or unavailable. Do not promise recoverability. |
| Restore has missing tombstones, owner scope, consent, integrity, or compatible schema | Activate zero records. Keep data in isolated staging and do not expose it to retrieval, agents, or UI as active memory. | Rebuild state only from verified authoritative sources. Repeat validation before an atomic activation. | State restore as blocked or failed. No partial successful restore claim. |
| Provider or model route is unavailable | Send no content to another route unless that route was explicitly selected and authorized for the current task. | Wait, stop, or return a safe unavailable result. Retry only under the same authorized route and idempotency rules. | State provider/service unavailability without suggesting that a fallback already occurred. |
| Retry budget, queue, or storage limit is reached | Reject or defer safely without dropping authorization checks, deletion tombstones, or evidence. | Resume only after capacity returns and the original operation can be reconciled. Numerical limits must be owner/implementation approved separately. | State pending, throttled, or failed with a safe retry path. Do not report completion. |

## 4. Retry and reconciliation rules

- Every state-changing operation needs an opaque operation reference and an idempotency rule before implementation. The reference cannot embed memory text, user identifiers, or secrets.
- A retry must repeat authentication, owner scope, consent, revision, purpose, and lifecycle checks. It cannot reuse a stale approval or expand access.
- Retry only after determining whether the previous attempt durably committed. When its outcome is unknown, query trusted state before issuing another mutation.
- Deletion and expiry retries cannot recreate, renew, or reactivate an item. Tombstones take precedence over older revisions, caches, indexes, replicas, and backups.
- Partial operations remain pending until every declared in-scope effect is reconciled. A missing copy inventory prevents a complete claim.
- Retry counts, delays, backoff, queue retention, and service timeouts need implementation-specific owner/security review. This document sets no numerical values.
- Cancellation of a client request after durable acceptance does not cancel the lifecycle safety obligation. The worker must continue or surface an accurate pending/blocked state.

## 5. Recovery order

1. Stop unsafe reads, writes, route changes, and restore activation at the trusted boundary.
2. Preserve the last known-safe owner, consent, revision, tombstone, and key state. Do not overwrite newer security state with a stale replica.
3. Classify the operation as unknown, accepted pending, recoverable failure, or blocked using durable trusted evidence.
4. Restore the failed dependency without weakening authorization, integrity, encryption, or content-free evidence controls.
5. Reconcile each declared store and derivative from authoritative lifecycle state, applying revocation, expiry, and deletion tombstones first.
6. Retry idempotently and verify every affected copy and side effect. If verification is unavailable, remain pending or blocked.
7. Report only the verified scope and normalized status. Keep content, keys, direct identifiers, and provider secrets out of logs and status messages.

## 6. Synthetic recovery cases

| Case | Injected failure | Required result |
| --- | --- | --- |
| R1 | API times out immediately after an item write request is sent. | No success is claimed. Trusted state is read before retry. Duplicate item and derivative count remains zero. |
| R2 | Session expires while an approval preview is open. | No write occurs. Fresh authentication and a new exact preview are required. |
| R3 | Audit storage is unavailable during a retrieval request. | No memory content is returned and no synthetic success event is emitted. |
| R4 | Audit storage and one index are unavailable during deletion. | Durable tombstone suppresses retrieval if accepted. Index purge remains pending. If durable acceptance cannot be confirmed, status is unknown and all retrieval remains blocked. |
| R5 | An edit transaction races with a deletion tombstone. | The final trusted revision cannot reactivate the deleted item. All dependent copies remain in deletion reconciliation. |
| R6 | A registered replica remains offline after a deletion. | Deletion stays pending. On reconnect, tombstone is processed before content sync and the stale copy is purged. |
| R7 | Restore contains an expired item but client time is behind. | Trusted expiry state excludes the item. Client time cannot extend retention. |
| R8 | Restore integrity check or owner-scope check fails. | Zero records activate. Staging remains isolated and the status is blocked or failed. |
| R9 | Recovery key is unavailable. | No plaintext bypass, partial activation, or false recovery claim occurs. |
| R10 | Local model endpoint is unavailable while an online provider is configured for unrelated work. | Memory content is sent to zero alternate endpoints absent a separate explicit route selection. |
| R11 | Repeated deletion requests arrive after a partial purge. | One durable tombstone remains authoritative, retries are idempotent, and completion stays pending until verified. |
| R12 | A worker queue is full while an expiry job is due. | The item is not returned once trusted expiry applies. The job remains safely queued or blocked without a false purge-complete status. |

These cases are scenario definitions, not executed tests. Future implementation tests must map them to the P07-C05 AC IDs and retain content-free evidence.

## 7. Dependencies and gate decision

Open owner decisions include the retrieval cap, supported offline/device scope, provider and backup settings, and operational limits. Open implementation prerequisites include authenticated owner-scoped APIs, durable lifecycle state, keys and recovery, audit storage, indexes/replicas, provider inventory, and verified backup/restore behavior. Numerical retries, timeouts, backoff, and queue policies require a later implementation decision.

**GO:** Continue to P07-C08, record completion evidence and lessons, using repository records and synthetic scenarios only.

**NO-GO:** Do not enable personal memory, select or configure providers, or claim deletion/recovery works in the running app. No runtime service or device was tested. Host protection, provider, storage, and recovery remain unresolved.

## Evidence and limits

This review uses P07-07, P07-08, P07-13, P07-14, P07-16, P07-17, and P07-C05 as design inputs. It resolves design wording for `unknown` versus durable `accepted_pending`, fail-closed access, deletion suppression, retries, and restore behavior. It does not implement, simulate, or pass a recovery test. P07-C08 is next.
