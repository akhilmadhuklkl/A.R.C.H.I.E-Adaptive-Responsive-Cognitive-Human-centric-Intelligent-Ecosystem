# P07-09 Conversation History Retention

## Status and scope

This is a proposed, synthetic-only retention design for future saved conversation history. It keeps conversation history separate from persistent memory. It does not enable transcript storage, authorize personal-content use, or select a database. The Phase 5 personal-content gate remains NO-GO, and v0.1 continues to keep conversations ephemeral.

The Phase 2 session policy remains the current behavior. Active turns stay in process memory for one authenticated conversation, expire after 30 minutes of inactivity or the application session’s absolute expiry, and clear on reset, logout/session revocation, or process restart. They are not restored from browser storage, logs, or a database.

## Separate data purposes

- **Active conversation context** supports follow-up within the current session and follows the ephemeral Phase 2 lifecycle.
- **Saved conversation history** is a user-readable record of selected conversation turns retained for later review. It is off by default and requires an explicit per-conversation save action.
- **Persistent memory** is a small, separately approved item that A.R.C.H.I.E. may use to shape a future answer under P07-01 through P07-08. Saving a transcript does not create memory or authorize the assistant to retrieve that history for personalization.
- **Provider data, operational logs, attachments, and static application caches** have separate sources and retention rules. A.R.C.H.I.E. history settings cannot claim to control copies outside the application’s declared scope.

Turning saved history off does not delete already saved conversations unless the owner separately chooses delete. Turning memory off does not alter saved conversation-history settings. These controls must be labeled separately.

## Proposed save and retention behavior

1. Do not save conversations automatically. The owner explicitly saves one conversation through a clear control and confirms that the visible conversation will be retained.
2. Save only the owner-visible user and assistant turns from that selected conversation. Do not include hidden system instructions, tool credentials, raw provider diagnostics, or unselected attachments.
3. Apply a proposed **90-day retention period** from the save time or latest explicit renewal. Full transcripts contain more context than individual memory items, so this proposed period is shorter than the P07-08 memory-item period.
4. Show a generic in-app reminder **14 days before expiry**. Opening, searching, or reading the history record does not renew its retention. Renewal requires an explicit owner action on that conversation.
5. At expiry, immediately make the transcript unavailable to the assistant and start deletion processing for the saved record and declared derived copies. Do not restore an expired conversation as available history after backup recovery.
6. Let the owner request deletion earlier. Mark deletion pending until declared in-scope copies have been verified removed. Follow the P07-07 honest pending/completed principle and disclose backup or replica limitations.

The **90-day period and 14-day reminder are proposed defaults**, not legal standards or owner-approved runtime settings. They need owner approval and verified storage, access, deletion, and backup behavior before saved history can be implemented.

## Assistant access boundary

- Listing, searching, opening, exporting, or saving history for the owner must not automatically place its content into a new assistant request.
- A later feature that uses a prior saved conversation as task context needs an explicit user selection, a clear preview of what will be included, a bounded context projection, and separate retrieval/access rules. That design is outside this task.
- Converting a prior conversation into a persistent-memory item requires a separate eligible item, exact preview, and P07-02/P07-04 approval. No transcript-wide memory import is allowed by this design.
- Keep saved history out of model context unless the owner explicitly invokes a separately approved feature. Reading it in the management view does not refresh its retention.

## Deletion and copy handling

- A saved conversation’s retention applies to its visible turns and any A.R.C.H.I.E.-managed copy created specifically to support the history feature.
- Deletion or expiry must remove the source record and any approved search index, cached copy, or replica. If a store is unavailable, block access immediately and show pending rather than claiming completion.
- Backup retention and purge windows remain unresolved under P07-14. The interface must disclose if a backup copy may remain and must not claim complete deletion until the declared in-scope copies are verified removed.
- Provider-side request retention and external service records are outside this history policy. Do not imply that deleting local saved history deletes provider-side records.
- Operational audit records, if later approved, must be content-free and receive their own retention policy.

## Failure behavior

| Condition | Required behavior |
| --- | --- |
| Save action is not explicitly confirmed | Keep the conversation ephemeral and do not create a saved history record. |
| User session or owner scope cannot be verified | Show no saved transcript and perform no save, renew, export, or deletion operation. |
| History setting is off | Do not create new saved history. Owner inspection and deletion of already saved records remain available through the trusted control surface. |
| Expiry or renewal time is uncertain | Do not expose the transcript to the assistant. Show an honest unavailable or pending state and reconcile the trusted record before renewing. |
| Delete or expiry cannot reach every declared copy | Immediately block access, keep deletion pending, and identify the unresolved copy class without exposing transcript text. |

## Acceptance criteria for this design

- Current conversation context stays ephemeral under the existing Phase 2 30-minute idle/session/process lifecycle.
- Saved history is a separate, off-by-default feature requiring an explicit per-conversation save action.
- Proposed saved-history retention is 90 days, with a 14-day generic in-app reminder and explicit renewal only.
- Reading, searching, or using a history item does not renew retention or automatically provide it as assistant context.
- History and persistent memory settings, records, and deletion flows are clearly separate.
- Expiry and deletion block assistant access immediately and remain pending until declared in-scope copies are verified removed.
- Backup and provider limitations are disclosed. The design claims no implementation or personal-content release readiness.

## Decisions left for later tasks

The proposed 90-day retention and 14-day reminder require owner approval before implementation. P07-13 and P07-14 define access-control and protected-storage/backup requirements, with owner approval and runtime verification still open. P07-16 defines content-free audit evidence, and P07-17 defines the synthetic deletion/expiry verification plan. Runtime testing remains open. P12 history controls must implement user-facing save, list, renew, and delete flows only after these gates. P07-10 keeps saved history outside ordinary memory retrieval. Any future use of saved history as assistant context remains outside that task and requires a separate access/retrieval design plus explicit user invocation.

## P07-09 completion evidence

This design records the current ephemeral conversation lifecycle and a separate proposed lifecycle for user-saved history. It defines a 90-day period, a 14-day reminder, explicit save and renewal, and separation from assistant memory. No transcript or personal information was persisted. P07-10 through P07-13 have since completed. P07-10 keeps saved history outside ordinary memory retrieval, and P07-14 has since proposed backup and purge requirements. Owner approval and runtime verification remain open.
