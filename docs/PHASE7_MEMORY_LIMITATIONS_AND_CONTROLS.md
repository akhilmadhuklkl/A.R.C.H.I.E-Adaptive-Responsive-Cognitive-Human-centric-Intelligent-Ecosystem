# A.R.C.H.I.E. Memory: Current Limits and Planned User Controls

## Current status

**Persistent personal memory is not available in the current A.R.C.H.I.E. application.** Phase 7 defines future behavior using synthetic examples only. There is no implemented memory store, memory index, cross-device sync, memory backup, or owner-facing memory control screen. Do not enter real personal information for persistent-memory testing. The Phase 5 personal-content gate remains NO-GO.

The current v0.1 boundary is active-conversation text context without persistent personal memory, connected accounts, or external actions. A successful synthetic local-inference check does not establish product-wide offline support. Browser, operating-system, model-provider, and network records may have separate behavior outside A.R.C.H.I.E.'s control.

## What the planned controls will mean

| Future control or status | Planned meaning | Current availability |
| --- | --- | --- |
| Memory unavailable | The feature or a required protection is not implemented or cannot be verified. Do not accept a memory write or silently retrieve cached data. | This is the current state. No persistent-memory control is implemented. |
| Memory off | The owner has explicitly left memory disabled. The assistant does not write or retrieve memory. | Owner-approved future design default, not a current application setting. |
| Memory on | The owner completed an informed affirmative enable flow for a declared scope. Each saved item still requires its own eligible preview and approval. | Not implemented or enabled. |
| Needs review | A memory is expired, has uncertain provenance, or conflicts with another value. Keep it out of affected assistant context until safely resolved. | Future state only. |
| Deletion pending | Retrieval is blocked, but one or more declared copies, replicas, or backups have not been verified removed. | Future state only. |
| Deletion complete | All declared in-scope copies meet the approved purge rule and restore checks show that old copies cannot revive the memory. Out-of-scope provider records are disclosed separately. | Cannot currently be claimed. |
| Backup unavailable or stale | The owner is told the last verified backup time and that recovery may not include recent changes. Cloud sync alone is not described as a verified backup. | No memory backup is configured or verified. |

The interface must not show “Memory is off” if the feature is actually unavailable. It should explain which condition applies and what A.R.C.H.I.E. can and cannot safely do.

## Planned owner controls

If the feature is implemented and passes its release gates, the owner should be able to:

1. **See the data boundary before enabling.** Explain what data A.R.C.H.I.E. would save, why it is saved, where it is stored, what backups and providers can retain, and which devices or services are included.
2. **Choose whether to enable memory.** Keep it off by default. Require a deliberate affirmative choice. A provider, device, or sync-scope change requires a fresh explanation and choice.
3. **Approve each item.** Show the exact text, category, purpose, and whether it is new or replaces an existing item. Save nothing before affirmative approval.
4. **Inspect saved items.** Let the authenticated owner review their own stored items without sending the list to the assistant or turning memory on.
5. **Edit or correct an item.** Show the existing and proposed values and require a fresh approval before replacement. A current-session correction does not silently change persistent memory.
6. **Turn memory off.** Immediately stop new writes and assistant retrieval. Explain that turning memory off is different from deleting saved items. Keep authorized inspection and deletion controls available.
7. **Delete one or all items.** Block retrieval immediately. Show deletion as pending until all declared copies meet the purge rule. Do not claim deletion from providers or host records outside A.R.C.H.I.E.'s control.
8. **Review and explicitly renew an item.** Reading or using a memory does not extend its retention. Renewal requires the owner to review that exact item and confirm it.
9. **See safe access history.** Show only protected, content-free records. The owner-approved design keeps ordinary memory audit events for 90 days and allows only relevant events for a documented unresolved security investigation to remain, capped at 180 days from each event.
10. **See backup health.** Show the last verified backup time and any offline or purge-pending limitation. Never imply that an installed cloud client or completed upload proves the data can be safely restored.

## Retention and recovery boundaries

- The owner approved a **365-day maximum for an active memory item**, measured from creation or the latest explicit item-specific confirmation. This is a design decision, not a runtime setting today.
- A generic reminder 30 days before a memory item expires is owner-approved as a design choice. Reading, retrieval, or dismissing a reminder would not renew the item.
- Saved conversation history is a separate feature. Its owner-approved 90-day period and 14-day reminder are not implemented, and history is not automatically available to memory retrieval.
- Memory audit events have an approved 90-day default and an absolute 180-day maximum for narrowly scoped documented investigations. The event system and purge process are not implemented or verified.
- OneDrive direction, daily backup, a 24-hour recovery target, 30-day rolling retention, and a maximum 30-day purge window are owner-approved design choices. No account, key-recovery procedure, configured backup, or restore test has been verified.
- Device-level at-rest protection and safe recovery-key handling are not verified for the current host. Application-level encryption by itself would not protect data from malicious software inside an unlocked session.
- A restore must process deletion and expiry tombstones before any memory is made available. Old backups and offline replicas must never reactivate an item that was deleted or expired.

## Suggested user-facing wording

### Current version

> Persistent memory is not available in this version of A.R.C.H.I.E. Nothing is being saved as long-term memory. Use synthetic or non-sensitive information while memory, backup, and device-protection work remains under development.

### Future memory-off state

> Memory is off. A.R.C.H.I.E. will not save new memory or use saved memory in answers. Existing saved items are not deleted by turning memory off. You can inspect or delete them separately.

### Future deletion-pending state

> A.R.C.H.I.E. stopped using this memory. Deletion is still pending because one or more declared copies or backups have not been verified. We will show completion only after the required checks pass.

### Future backup warning

> Your latest verified backup is older than the recommended interval. Changes made since that backup may not be recoverable. A successful sync or upload is not yet confirmed as a completed restore test.

These examples are proposed copy, not current interface text. The application must use the actual feature state and must not present a future control as available today.

## Synthetic user-journey review

| # | User question or action | Required explanation or result |
| --- | --- | --- |
| 1 | “Can I use memory now?” | Say it is unavailable in the current version and that persistent personal memory is not implemented. |
| 2 | Owner attempts to enable a future feature while consent service is unavailable. | Do not enable it. Explain that consent could not be verified. |
| 3 | Owner asks whether turning memory off deletes items. | Explain that off stops writing and retrieval, while deletion is a separate action. |
| 4 | Owner wants to inspect an item while memory is off. | Future authenticated owner view may show the item without sending it to the assistant or re-enabling retrieval. |
| 5 | Owner requests deletion while one backup is offline. | Block retrieval immediately and show deletion pending, naming only a safe broad copy class. |
| 6 | Owner sees a memory item nearing its expiry. | The 30-day reminder is approved as a design choice but not implemented. Renewal requires review and explicit confirmation. |
| 7 | Owner wants to find an old preference. | Explain that memory content, not audit events, is what could support future recall. The approved item maximum is 365 days with explicit item-specific confirmation to renew. |
| 8 | Owner asks whether a 90-day audit event can restore old memory text. | Explain that audit events are content-free and cannot reconstruct the item. |
| 9 | Owner sees the 90-day audit period and asks about 180 days. | Explain that 180 days is only an absolute cap for relevant events under a documented unresolved security investigation, not the ordinary retention period. |
| 10 | Owner asks whether OneDrive is backing up memory. | Do not claim it is configured or verified. State that OneDrive direction and policy values are approved, while account setup and restore checks remain unresolved. |
| 11 | Owner is offline and requests a saved item. | Do not promise offline memory support. Use no memory unless a future local store, key, consent, expiry, and deletion state are verified. |
| 12 | Owner asks whether deleting memory removes provider or operating-system records. | State the boundary honestly. A.R.C.H.I.E. cannot claim deletion outside declared and verified application-managed copies. |

The twelve journeys were checked against the consent, access, retention, backup, audit, and deletion designs. This is a wording and policy consistency review only. No interface, memory runtime, account, device, provider, or personal data was used.

## Acceptance criteria

- Current documentation states clearly that persistent personal memory is unavailable and the Phase 5 personal-content gate is NO-GO.
- Proposed controls are distinguished from currently implemented controls and do not imply a toggle or management screen exists.
- Owner controls cover consent, item preview, inspection, edit, off, delete, renewal, audit review, and backup health.
- Approved 365-day item retention, 90-day/180-day audit retention, saved-history behavior, and backup policy are distinguished from runtime behavior that has not been implemented or verified.
- Offline, provider, device, backup, and deletion limits are explained without overclaiming.
- Twelve synthetic user journeys have explicit expected explanations or outcomes.
- No runtime, storage, backup, interface, or personal-content feature is claimed as implemented or verified.

## P07-18 completion evidence

This document explains current memory unavailability, planned owner controls, owner-approved design choices, backup and offline limitations, and truthful user-facing status wording. Twelve synthetic user journeys were reviewed. No application feature or personal-content flow was enabled. Later Phase 7 work and owner decisions are recorded in the completion and exit reconciliation documents.
