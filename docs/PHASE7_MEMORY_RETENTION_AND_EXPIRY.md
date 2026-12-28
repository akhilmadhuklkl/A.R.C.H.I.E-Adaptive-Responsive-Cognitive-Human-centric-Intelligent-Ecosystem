# P07-08 Memory Retention and Expiry

## Status and scope

This is a proposed retention policy for a future A.R.C.H.I.E. memory feature, using fictional records only. It does not enable memory or approve personal-content use. The Phase 5 personal-content gate remains NO-GO, and v0.1 continues to exclude persistent personal memory.

The policy applies to approved memory content and derived representations. Consent records, content-free audit events, conversation history, operational logs, provider-side data, and application caches have separate purposes and need separate retention rules.

## Proposed retention period for active memory

- Every active memory item has an expiry. No memory item is retained indefinitely by default.
- Proposed maximum active period is **365 days from creation or the user’s most recent explicit confirmation, whichever is later**.
- The product should show an in-app review reminder **30 days before expiry**. The reminder should not include memory text in a push notification, email, or lock-screen preview.
- The owner may keep an item by reviewing its exact text and purpose and explicitly confirming it before expiry. Confirmation refreshes `last_confirmed_at` and sets a new 365-day expiry.
- If memory use is off, the owner must complete the P07-02 enable/consent flow before confirming an item for continued assistant use. The reminder never re-enables memory by itself.
- Reading, retrieving, displaying, or using an item does not refresh its expiry. Opening the inspection screen also does not count as confirmation.
- If the owner does not confirm the item by its expiry, it immediately becomes ineligible for assistant retrieval and enters deletion processing. It must not remain available merely because an app, model, or device still has a cache.
- The same proposed period applies to all P07-03 eligible categories for a simple v1 rule. Category-specific durations can be considered only through an explicit later owner-approved change.

The owner has approved the **365-day maximum active-item period** described above. This is a product decision, not a legal standard or runtime authorization. The 30-day reminder remains a proposed design detail and has not been separately approved. Verified expiry/deletion implementation is required before persistent memory can be enabled.

## Other lifecycle events

| Event | Retention and expiry behavior |
| --- | --- |
| Owner deletes an item or turns memory off | Deletion is available immediately. Turning memory off blocks assistant use and new writes but does not pause the item’s expiry clock. User-requested deletion follows P07-07. |
| Approved replacement | The old revision is excluded from retrieval when the replacement is committed. Its content and derived copies enter deletion processing rather than receiving a fresh retention period. Keep only content-free provenance if later approved rules require it. |
| Expiry | Mark the item expired, block all assistant retrieval, and start deletion processing across the source and declared derived copies. Do not describe expiry as complete deletion until P07-07 verification conditions are met. |
| Memory re-enabled after expiry | Do not reactivate the expired item or a cached copy. If the owner still wants it, create a fresh candidate through P07-04 with a new preview, eligibility check, consent, and approval. |
| Consent is revoked or cannot be verified | Block writes and assistant retrieval immediately. The existing expiry clock continues. Deletion and inspection controls remain available under P07-06 and P07-07. |
| Owner account or owner scope is removed | Block access and retrieval immediately, then apply the same deletion process to the owner’s records and copies. Exact account-erasure rules require the later access and deletion tasks. |

## Copies, backups, and offline devices

- Expiry applies to the original item, all revisions no longer active, and all summaries, embeddings, indexes, caches, replicas, and other A.R.C.H.I.E.-managed copies.
- At expiry, make the item unusable for retrieval even if a physical copy is awaiting purge. A future runtime must track purge status and prevent expired data from being restored as active during backup recovery.
- A disconnected registered device or unavailable backup keeps deletion status pending until the service can verify removal. Reconnect must process expiry/deletion state before making memory available to the assistant.
- Provider-side or other out-of-scope copies are not covered by an A.R.C.H.I.E. expiry action. Disclose their separate retention controls and never claim they were purged by this policy.
- The backup retention window and maximum purge delay cannot be set safely until the storage and backup design is chosen in P07-14. That value is a release dependency. The user-facing product must not claim fully completed expiry/deletion while backup copies remain unverified.

## Timestamps and user controls

- Compute `expires_at` from service-recorded `created_at` or the latest explicit `last_confirmed_at` defined in P07-05. Do not use a client clock or access time.
- Display the expiry date in the owner’s selected time zone and identify the 30-day review window.
- Allow the owner to inspect the item, confirm it, or delete it from the reminder. Do not make renewal the default or treat dismissing the reminder as approval.
- If the trusted service cannot determine whether an item is expired, fail closed for assistant retrieval and show an honest unavailable or pending state.

## Synthetic example

A fictional preference, “Use concise explanations,” is approved on 2027-01-10. Its proposed expiry is 2028-01-10. A generic in-app review reminder appears 30 days earlier. If the owner explicitly confirms the exact preference on 2027-12-20, the service updates `last_confirmed_at` and the proposed expiry becomes 2028-12-20. Simply using the preference in answers does not change its expiry. If it is not confirmed, the item stops being available to the assistant at expiry and enters deletion processing. A backup copy that cannot yet be checked keeps deletion pending.

## Acceptance criteria for this design

- Active memory has a finite proposed expiry and no silent indefinite retention.
- The proposed default is 365 days from creation or explicit confirmation, with a generic in-app reminder 30 days before expiry.
- Use, retrieval, inspection, and dismissed reminders do not extend retention.
- Expired, deleted, superseded, and consent-invalid items are immediately ineligible for assistant retrieval.
- Expiry triggers deletion processing for source content and all declared derived copies, with honest pending status while copies are unverified.
- Backup and offline-device limitations are explicitly disclosed, and expired content cannot be restored as active.
- The 365-day maximum is owner-approved. The 30-day reminder remains proposed and needs a separate decision before implementation. No personal data or runtime behavior is claimed as tested.

## Decisions left for later tasks

P07-14 proposes backup retention and a maximum purge window, pending owner approval and runtime verification, before full expiry or deletion completion can be promised. P07-16 and P07-17 must specify content-free lifecycle evidence and test expiry/deletion across stores and copies. P07-13 defines access controls. Separate retention rules remain necessary for consent records, operational events, conversation history, provider records, and static application caches. The 365-day maximum is owner-approved, while the 30-day reminder remains proposed. Neither decision enables runtime memory or personal-content use.

## P07-08 completion evidence

This document defines a finite retention proposal, confirmation and reminder behavior, expiry effects, and copy/backup handling using fictional examples. The owner approved the 365-day maximum after the initial design task. The 30-day reminder and backup purge window remain unresolved. No memory store or personal information was used. P07-09, conversation-history retention, is next.
