# Phase 9 P09-11 duplicate and conflict handling

**Task** P09-11 · **Status** Complete as a design proposal · **Design date** 2026-12-30 · **Phase** Personal productivity

## Purpose and boundary

This record defines how a future A.R.C.H.I.E.-managed local task and reminder workflow should distinguish accidental repeated requests, a user intentionally creating a similar item, and an edit based on stale data. It builds on the fixed-fixture task and reminder demos and the time-zone and recurrence proposal in P09-10. It adds no route or runtime behavior. Personal-content use remains NO-GO, and owner review is required before these proposed rules are implemented against persistent personal data.

The task’s key lesson is that a repeated network request and a second similar task are different situations. A retry of one write should not create another record. Two separate user requests that look alike may still be intentional, so A.R.C.H.I.E. should surface a possible duplicate and let the owner decide instead of silently deleting or merging it.

## Current prototype behavior and limits

| Workflow                           | Current protection                                                                                                                                         | Remaining limitation                                                                                                                                                                                                               |
| ---------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Sample task status update          | The API accepts an expected revision. The in-memory store checks the revision while holding a lock and returns 409 when the client is stale.               | If the first request succeeds but its response is lost, repeating the old request receives a stale-revision conflict. The client cannot distinguish its completed request from a different edit using a durable operation receipt. |
| Reminder draft preparation         | The server composes one fixed-choice preview from a session’s current revision.                                                                            | Preparing again creates a new draft identifier, and the session holds only the latest draft. There is no durable request key or recovery record.                                                                                   |
| Reminder confirmation              | Confirmation checks the draft and expected revision under a lock. The draft ID is recorded after success, so the same draft cannot create a second sample. | A repeated confirmation is reported as 409 even though the store has the original sample available. A lost response cannot be safely resolved by replaying a durable operation receipt.                                            |
| Persistence and multiple processes | Samples are temporary and isolated by local session.                                                                                                       | Memory state disappears on API restart and is not shared across processes or devices. The prototype is not proof of durable idempotency, cross-worker consistency, or production recovery.                                         |

These are controls in the synthetic demo only. They do not establish exactly-once operation for real task data or notification delivery.

## Proposed request idempotency

Every state-changing request should have one opaque operation key that the client creates before its first send and reuses only when retrying that same user-approved action. Keep the operation key separate from authentication and authorization. Scope it to the authenticated owner, API operation, and version so a key cannot collide across owners or unrelated actions.

The server should claim the key and apply the record mutation in one durable transaction, with a uniqueness constraint on the scoped key. The server must also bind the key to the canonical operation payload. For personal content, do not save or log raw request bodies as replay evidence. Use a protected-key keyed fingerprint only after the encryption and key-protection design has been implemented and verified. Until that prerequisite is met, do not enable personal-content writes.

The response rules should be:

1. A first valid operation applies once and records its terminal result with the mutation.
2. Repeating the same key with the same canonical payload returns the original operation result and resource identifier without applying another mutation.
3. Reusing a key for a different payload is rejected with a stable conflict response. It never changes the earlier operation.
4. A same-key request that is still being processed is reported as in progress. The client keeps the same key and checks the operation outcome. It must not create a new key merely because a response was delayed.
5. After a process restart, a completed operation remains discoverable for the supported retry/recovery window. The key-record retention period must be decided with P09-C07 and the task/reminder lifecycle design. No arbitrary expiry period is selected here.

The eventual API should expose a content-free operation status or receipt lookup by the scoped key, so a browser can resolve a timeout without repeating an action under a new identity. The exact route and response schema are implementation decisions. If a mutation also causes an external side effect, such as a system notification, that effect needs its own durable outbox/dispatch identifier and deduplication rule. A committed task or reminder row alone does not prove that an external effect was delivered exactly once.

## Similar-item duplicate review

Idempotency handles retries of one operation. It does not decide whether two different user commands should create separate records. A title match by itself is never enough to suppress a task, because people can intentionally make recurring or repeated tasks with the same words.

The proposed behavior is to detect only exact, owner-scoped candidate matches in the fields that define the item. For tasks, compare the canonical title and any supplied due date or instant, zone, and recurrence definition. For reminders, compare the owner scope, task link or label, resolved one-time instant or canonical recurrence definition, and active state. Exclude deleted and cancelled items from active duplicate warnings. Do not use fuzzy or model-generated similarity as an authorization or deletion rule.

When an exact candidate exists, show the matching item and its material schedule details before saving. Offer the owner a clear choice to keep the existing item, cancel, or intentionally create a separate item. Do not automatically merge, overwrite, delete, or hide either record. If the user chooses a separate item, record that as a new confirmed operation with its own operation key. The exact canonical field normalization remains a detail to verify in the data-model implementation and must follow P09-10’s date, zone, and recurrence semantics.

## Stale edits and conflicting changes

Every update, completion, reopen, cancel, or delete request must include a current revision or an equivalent strong conditional validator. The server checks it atomically with the mutation. A stale revision causes no write and returns a conflict. The client refreshes the item, explains that it changed, and asks the owner to review the current and requested values before submitting a new operation. Never retry a stale edit automatically, silently combine two values, or use last-write-wins.

For an HTTP representation-based API, a strong `ETag` with `If-Match` is a standards-based option for preventing lost updates. The current synthetic API uses `expected_revision` and 409. The implementation may keep that contract or adopt HTTP conditional requests, but it must choose one documented mapping and test it consistently. A stale conflict response should reveal only the owner’s current authorized item and revision, not another owner’s data.

If an edit races with a delete or cancellation, do not resurrect the deleted item from a stale client. Return a conflict or not-found result according to the item lifecycle contract, refresh the authorized view, and require a new explicit action. Multi-device synchronization and offline merge behavior are outside the current local-first scope. Any future sync feature needs a separate policy for concurrent edits, tombstones, and duplicate operations before it can merge data.

## Privacy, recovery, and observability

- Keep idempotency receipts and duplicate checks inside the authenticated owner scope.
- Store only the operation identifier, operation kind, terminal result reference, revision, timestamps, and protected payload fingerprint needed for recovery. Do not copy task titles, reminder labels, credentials, or full response bodies into routine audit logs.
- Make receipt retention long enough to cover the supported retry and recovery window, and coordinate it with deletion, backup, restore, and expiry rules. Exact duration is deliberately not chosen until those lifecycle rules are approved.
- On an unknown outcome, explain that A.R.C.H.I.E. cannot yet confirm whether the change was saved. Preserve the same operation identity while checking its receipt. Do not claim success, offer a second new write as a retry, or fall back to a hosted service.
- A restore must preserve the relationship between a business mutation and its operation receipt, or block replay until the restored state is reconciled. Backup and ambiguous-restore behavior remain P09-C07 follow-up work.

## Acceptance evidence

- The document separates transport retries, similar-item candidates, and stale concurrent edits.
- Repeating the same scoped key and payload cannot create a second local mutation, while key reuse with changed content is rejected.
- Candidate duplicates are review prompts, not automatic deletion or deduplication.
- Stale writes fail atomically and require refresh and owner review. No last-write-wins or automatic merge is allowed.
- The document states what current task and reminder demos already enforce and what remains unimplemented.
- Durable keys, receipt retention, content-safe fingerprints, process-restart recovery, backup/restore, and notification side effects remain gated before personal use.
- No code, persistent personal data, account, notification, external service, or offline scenario was used.

## References

- [RFC 9110, HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html), including `If-Match` and `412 Precondition Failed` for conditional state-changing requests that prevent lost updates.
- [IETF Idempotency-Key HTTP Header Field draft](https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/), an active Internet-Draft used as design guidance only. A.R.C.H.I.E. does not claim conformance to a finalized standard for this field.

## Completion record

P09-11 is complete as a design proposal. No idempotency key, persistent operation receipt, duplicate detector, or conflict route was implemented. P09-12, P09-13, and P09-14 have since completed within their synthetic/provider-neutral boundaries. P09-15 permission review and disconnect controls is complete as a provider-neutral preview; P09-16 expired-token behavior is complete as a synthetic preview; P09-17 missing and malformed calendar data is complete for synthetic calendar responses; P09-18 external action outcome records is complete as a provider-neutral schema and synthetic validation; P09-C01 and P09-C02 are complete. P09-C03 privacy impact review is complete. P09-C04 security review is complete. P09-C05 measurable acceptance checks is next. P09-C07 remains responsible for validating failure, restore, and ambiguous-outcome behavior before production claims. Personal-content use remains NO-GO.
