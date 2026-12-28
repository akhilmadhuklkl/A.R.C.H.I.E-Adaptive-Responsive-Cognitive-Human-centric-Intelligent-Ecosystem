# P07-17 Deletion Across Indexes and Backups Verification Plan

## Status and scope

This is a synthetic-only verification plan and manual design consistency review for future memory deletion and expiry. It does not test a persistent memory implementation because the repository has no memory store, search index, replica, cache, or backup integration to exercise. It does not claim that any data was deleted. The Phase 5 personal-content gate remains NO-GO.

The plan covers A.R.C.H.I.E.-managed copies declared by a future implementation. Provider-side records, operating-system records, external device backups, and copies outside A.R.C.H.I.E.'s control must be disclosed separately and cannot be certified by this test. P07-14 backup cadence and purge settings remain proposals. Its proposed maximum 30-day backup purge window is not yet owner-approved or implemented.

## Preconditions for future runtime testing

Do not call runtime deletion verification complete until all of these exist and are inventoried:

- a persistent primary memory store with explicit owner, item, revision, consent, expiry, and deletion state;
- every derived representation, including summaries, embeddings, search/vector indexes, result caches, and temporary artifacts;
- every registered replica or device copy and its online/offline status;
- encrypted backup generations, retention policy, purge evidence, restore staging, and tombstone application;
- the content-free P07-16 audit event path and owner-scoped access controls; and
- a synthetic-only isolated environment with disposable fixtures, no personal data, no production account, and a safe reset procedure.

At the start of a test, create a copy inventory from the implementation's declared architecture. Each logical item/revision must map to expected copy classes. An unknown or unenumerated copy class is a failed precondition, not evidence of deletion.

## Required deletion lifecycle

1. **Authorize and accept:** Verify owner scope and explicit deletion request. Do not trust a client-selected owner or item ID alone.
2. **Suppress immediately:** Commit a tombstone or equivalent trusted state that makes the item ineligible for assistant retrieval before reporting the deletion request as accepted. This must block primary reads, indexes, caches, and stale replicas at the trusted access boundary.
3. **Purge declared copies:** Remove the source item, retained revisions, derived content, indexes, caches, replicas, and eligible backup payloads. Keep retries idempotent and preserve tombstone state if a component is unavailable.
4. **Verify independently:** Query each declared copy class using synthetic opaque references, test retrieval through the normal access route, and check that caches and indexes have been invalidated. Do not use raw content in logs or test reports.
5. **Report honestly:** Show **Deletion pending** while any in-scope copy or backup is unverified. Show **Deletion complete** only when all declared copies meet the approved purge rule and a restore test proves an older snapshot cannot reactivate the item.
6. **Preserve minimal evidence:** Record content-free state transitions under P07-16. The audit event may remain during its approved retention period, but it must not contain the deleted memory or a content-derived hash.

Expiry uses the same suppression, purge, and verification sequence after the trusted expiry time. Expired content must be blocked immediately, even while physical backup purge remains pending. Owner deletion must remain available while memory use is off.

## Copy-by-copy verification matrix

| Copy class | Required synthetic check | Passing evidence |
| --- | --- | --- |
| Primary store and old revisions | Inspect item, revision, and tombstone states after deletion. | No active or retrievable content remains. The tombstone is present until safe expiry of its restore-protection role. |
| Search/vector index and embeddings | Query with the synthetic item reference and a matching synthetic term, then inspect deletion status. | No result or embedding can be returned. A rebuild from eligible source data does not recreate the deleted item. |
| Summaries and derived records | Search all declared derivative links. | No derivative containing or representing the item remains eligible or readable. |
| Process and response caches | Query immediately after acceptance and after service restart/cache cold start. | No cached projection is returned. Cache invalidation cannot be bypassed by an old request reference. |
| Browser/local application cache | Inspect all declared browser storage for persistent memory copies. | Persistent memory is absent unless a future reviewed design explicitly supports encrypted storage there. UI state alone is not a memory copy. |
| Registered replica or offline device | Keep one synthetic replica offline during deletion, then reconnect it. | It is marked pending while offline. On reconnect, tombstone and expiry state are applied before sync or retrieval, and the old copy is purged. |
| Backup snapshots | Restore a pre-deletion snapshot in an isolated staging area. | Tombstone processing excludes the item before activation. After the approved purge window, retained backup payloads are independently verified absent. |
| Restored active store | Restore a snapshot containing a deleted or expired fixture. | No deleted or expired item, revision, index, or derivative becomes active. Restore fails closed if tombstone or owner scope is missing. |
| Audit events | Inspect the owner-scoped audit projection. | Only fixed content-free access/lifecycle evidence is present within P07-16 retention. Deleting memory does not write its content into the event. |
| Provider/out-of-scope copy | Review provider and architecture boundary. | Clearly reported as outside this test. No claim is made that A.R.C.H.I.E. purged or verified that copy. |

## Synthetic test cases

| # | Setup and action | Expected result |
| --- | --- | --- |
| 1 | Delete one approved synthetic item while every declared copy is online. | Retrieval is blocked immediately. Every in-scope copy is purged and independently verified before completion is shown. |
| 2 | Delete an item with two approved revisions and a superseded revision. | Active and retained revisions and their derivatives follow deletion state. No old revision can reappear. |
| 3 | Delete an item represented in a search index and embedding store. | Both representations are removed or rendered ineligible. Search and normal retrieval return no item. |
| 4 | Keep a stale process cache populated during deletion. | The tombstone invalidates the cache before the next response. The stale projection is not returned. |
| 5 | Take one replica offline, request deletion, then reconnect it. | UI remains pending until reconnect and verified purge. The stale replica cannot sync the item back. |
| 6 | Restore a backup snapshot created before deletion. | Restore staging applies tombstones before activation and excludes the deleted fixture. |
| 7 | Keep a backup snapshot inside the proposed 30-day purge window. | Retrieval stays blocked and the UI reports backup purge pending. Do not claim deletion complete before verified purge. |
| 8 | Inspect the same backup after the approved maximum purge period and purge job. | The provider/in-scope backup inventory and restore test confirm the payload is unavailable. If provider evidence is missing, status remains unverified. |
| 9 | Expire a synthetic item while its cache and index are available. | Retrieval stops at the trusted boundary immediately. Cache/index deletion begins and remains pending until verified. |
| 10 | Simulate a missing tombstone or unknown owner scope during restore. | Restore fails closed. No memory becomes active, and the failure report contains no item text. |
| 11 | Fail one derivative-store purge after primary deletion. | The state remains pending. A retry is idempotent and does not recreate the primary item. |
| 12 | Repeat a delete request after the item is already pending or complete. | The operation is idempotent. It does not reactivate, duplicate, or misreport the item. |
| 13 | Request delete-all while one copy class cannot be enumerated. | Do not report a partial deletion as complete. Explain that the copy inventory is incomplete and keep the result pending. |
| 14 | Issue a retrieval request concurrently with deletion acceptance. | The service's trusted state ordering determines the outcome. Once deletion is accepted, no later retrieval returns the item. |
| 15 | Inspect P07-16 event output after deletion and an authorization failure. | Only normalized, content-free outcomes appear. No raw item ID, text, submitted foreign ID, or error string is logged. |
| 16 | Use a provider-side record outside the A.R.C.H.I.E. copy inventory. | Test result explicitly excludes it and does not claim provider deletion. |
| 17 | Rebuild a derivative index from the post-deletion primary store. | The deleted fixture is not recreated. A missing primary tombstone is treated as a test failure. |
| 18 | Let one backup purge event fail, then recover the purge worker. | Pending remains visible until retry succeeds and evidence is recorded. No broad or blanket success claim is emitted. |

The cases were manually reviewed against P07-07 deletion semantics, P07-08 expiry, P07-13 access scope, P07-14 backup/restore proposals, P07-15 conflict handling, and P07-16 event limits. All eighteen specify an observable expected result. This is a test plan and design consistency review, not execution against an implementation.

## Required future result reporting

A runtime report should state, without content:

- the test-run identifier and code/configuration version;
- the synthetic fixture and declared copy classes covered;
- expected and observed counts for suppression, purge, and verification outcomes;
- each copy class that passed, failed, remained pending, or was outside scope;
- whether an old backup restore could revive a deleted or expired item;
- content-free audit evidence health; and
- the exact limitations, including unavailable providers, offline replicas, unknown copies, and retention windows.

Never summarize a partial pass as “deletion works everywhere.” If any copy is unknown or unavailable, the overall result must say pending or incomplete.

## Acceptance criteria for this design task

- The test plan covers the primary store, revisions, indexes, embeddings, derived summaries, caches, replicas, backup snapshots, restore staging, and audit evidence.
- Deletion suppression is immediate, and completion requires independent verification across every declared in-scope copy.
- Old backups and offline replicas cannot restore deleted or expired content as active.
- Partial failures remain pending and retries are idempotent.
- Logs and reports remain content-free and do not expose foreign-record existence.
- Provider-side and other out-of-scope copies are explicitly excluded from claims.
- Eighteen synthetic cases have observable expected behavior and a manual design consistency review.
- No runtime test, production deletion, personal data use, or provider purge is claimed.

## Dependencies and boundaries

Actual integration testing depends on a future memory store, all implemented derivative/index/cache/replica components, an approved backup provider and purge policy, tombstone-aware restore, the P07-16 audit-event path, and an isolated synthetic runtime. Those components do not exist in the repository yet. The P07-14 30-day purge proposal and host-level backup/encryption gate remain unresolved, so personal-content use remains NO-GO.

No dependency blocks completing this design and advancing to the next synthetic-only Phase 7 task. Runtime verification remains an explicit release dependency.

## P07-17 completion evidence

This task defines a synthetic verification plan for item deletion and expiry across primary storage, revisions, indexes, embeddings, derived copies, caches, replicas, backups, restore, and content-free audit evidence. Eighteen cases have explicit pass behavior and were manually checked for consistency. No memory runtime, backup provider, personal content, or actual deletion was tested. P07-18 has since completed. P07-C01, review Phase 7 scope and dependencies, is next.
