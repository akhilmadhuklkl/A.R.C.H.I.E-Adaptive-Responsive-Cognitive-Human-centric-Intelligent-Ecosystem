# P07-07 Memory Editing and Deletion Controls

## Status and scope

This is a synthetic-only design for owner-controlled editing and deletion of future A.R.C.H.I.E. memory items. It does not implement memory, authorize personal-content use, or prove deletion from a storage system. The Phase 5 personal-content gate remains NO-GO, and v0.1 continues to exclude persistent personal memory.

The design uses P07-02 consent and opt-out, P07-03 eligibility, P07-04 creation/update rules, P07-05 provenance and revision semantics, and P07-06 inspection controls. A user’s own management action must remain separate from assistant retrieval.

## Editing a memory

- Only the authenticated owner can request an edit. The trusted service checks owner scope for every detail and update operation. An opaque memory ID is a locator, never an authorization credential.
- To edit, show the current approved item, category, purpose, and proposed change. Let the user edit the exact wording, then preview the final wording and any material difference before approval.
- Require the P07-04 eligibility checks and a fresh affirmative approval. Save one concise replacement and advance the item revision only after the service confirms the update.
- Keep the current approved revision active until the replacement is confirmed. After confirmation, exclude the previous revision from assistant retrieval. Apply the P07-05 provenance rules and show the user the updated timestamp and status.
- If the changed content is excluded, exceeds the allowlist, or changes category or purpose in a material way, stop and ask for a new eligible proposal. Do not save a partial edit.
- While global memory use is off, block edits that would write new memory state until the owner completes the P07-02 enable/consent flow. Editing itself must not change the global setting. Deletion remains available while memory is off.

## Deleting a memory

1. The owner selects a specific item or chooses a clearly labeled delete-all action from the Memory management view.
2. Show a confirmation that identifies the selected item or number of selected items, explains that deletion cannot be undone after completion, and states the known scope of A.R.C.H.I.E.-managed copies.
3. After confirmation, immediately block assistant retrieval for the selected item or items. Mark them **Deletion pending** while the trusted service removes the active content, superseded revisions, and applicable derived copies, indexes, caches, and synchronized replicas.
4. Show **Deletion complete** only after the service verifies removal from every declared in-scope active store and derived copy. If a device, backup, or store is unavailable or not yet verified, keep the status pending and explain what remains. Never label a soft-deleted record as fully deleted.
5. After completion, remove the memory content from the owner’s normal list. A minimal content-free deletion receipt may remain only if a later approved retention and audit policy permits it. The receipt must not reproduce the deleted item.

Deleting one item removes all its revisions, including inactive or superseded versions. Delete all applies to all active and retained memory items in the owner’s scope. It does not change the global memory preference unless the owner separately turns memory off.

Deletion remains available while memory use is off because it is an owner cleanup control. It does not read memories into an assistant request or turn the feature back on.

## Copies outside immediate control

- Deletion must cover every copy A.R.C.H.I.E. declares in scope, including source records and derived representations.
- If a registered device is offline or a backup cannot be reached, locally suppress the item immediately and record the deletion request for safe reconciliation. Do not claim global completion until that copy is verified removed.
- Backup retention, exact purge timing, and recovery behavior must be resolved under P07-08 and P07-17 before implementation. Until then, the product must disclose that deletion completion cannot be guaranteed across backups.
- Provider-side records or other copies outside A.R.C.H.I.E.’s control require a separate disclosed process. An A.R.C.H.I.E. delete action cannot claim those records were erased.
- Do not log deleted content, item text, source transcript, or secrets. Any deletion audit record must be content-free and follow the later P07-16 policy.

## Failure and recovery behavior

| Condition | Required behavior |
| --- | --- |
| Owner or scope cannot be verified | Show no item content and perform no edit or delete operation. |
| Edit conflicts with a newer revision | Reject the stale write, reload the current item, and ask the owner to review the change again. |
| Edit result is uncertain | Do not assume success or retry blindly. Reconcile the trusted service state before offering another attempt. |
| Deletion request is accepted but a store is unavailable | Block local retrieval immediately, show **Deletion pending**, and disclose the unavailable location. |
| Some copies are deleted and others remain unverified | Keep **Deletion pending**. Do not describe the operation as complete. |
| Delete-all target cannot be counted or enumerated reliably | Do not start a partial action presented as complete. Explain that the full selection could not be verified and offer a safe retry after reconciliation. |

## Synthetic examples

| Owner request | Proposed handling |
| --- | --- |
| “Change the fictional Orion project note so it says the API runs on the local network.” | Verify owner scope and consent, preview the exact replacement and purpose, then update only after approval. Keep the old revision active until the service confirms the new revision. |
| “Delete this response preference.” | Show the selected item and deletion scope, ask for confirmation, suppress retrieval immediately, and show pending until all declared in-scope copies are verified removed. |
| “Delete all saved memories.” | Confirm the count and scope, then process all revisions and derived copies. Report pending if any registered store or backup is unavailable. |
| The owner asks to edit a memory while memory use is off. | Explain that editing is unavailable until the owner enables memory again. Deletion remains available without re-enabling. |

## Acceptance criteria for this design

- Edits require owner authorization, eligibility, a preview, fresh approval, revision control, and provenance update.
- Stale or uncertain edits cannot silently overwrite a newer approved value.
- Item deletion and delete-all include retained revisions and declared derived copies.
- Retrieval is blocked as soon as deletion is accepted. **Deletion complete** requires verified removal from declared in-scope stores.
- Offline or unavailable replicas and backups keep the state pending and prevent false completion claims.
- Delete controls remain available when assistant memory use is off, and do not reactivate assistant retrieval.
- Provider-side or out-of-scope copies are disclosed separately.
- The design uses synthetic examples only and makes no runtime or deletion-verification claim.

## Decisions left for later tasks

P07-08 must define retention, backup lifecycle, purge timing, and recovery rules. P07-13 and P07-14 define proposed access enforcement and protected storage requirements. Runtime verification remains open. P07-16 and P07-17 must define content-free audit evidence and tests for source, revision, index, cache, replica, and backup deletion. No retention period, storage engine, backup schedule, endpoint, or physical purge guarantee is selected here.

## P07-07 completion evidence

This document defines synthetic edit, item-delete, and delete-all control flows, including honest pending status when copies cannot be verified. No memory store or personal information was used. P07-08, retention and expiry behavior, is next.
