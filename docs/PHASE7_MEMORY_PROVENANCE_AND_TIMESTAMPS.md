# P07-05 Memory Provenance and Timestamps

## Status and scope

This is a synthetic-only design for provenance and timestamps on a future A.R.C.H.I.E. memory item. It does not enable memory, approve personal-content use, or select a database or implementation. The Phase 5 personal-content gate remains NO-GO, and v0.1 continues to exclude persistent personal memory.

The policy builds on P07-01 through P07-04. Provenance must show how an item entered memory, why it exists, and which user-approved revision is active without copying a conversation or storing unnecessary content.

## Provenance information to retain

| Field | Meaning and handling |
| --- | --- |
| `memory_id` | Opaque, non-semantic identifier for one logical memory item. It must not encode a name, email address, category content, or other personal information. |
| `owner_scope_id` | Internal scope that prevents an item from being used by another owner or account. Do not use a raw email address or expose this identifier to the model or browser as authority. |
| `category_id` | Identifier for the P07-03 allowlisted category. A category label does not grant permission to save or retrieve the item. |
| `purpose_id` | Narrow purpose for the item, such as response preference or approved project context. Do not put a transcript or unrelated personal details in this field. |
| `origin_kind` | How the exact wording was supplied, such as directly stated by the user, confirmed from a proposed item, or edited and approved by the user. Model inference and tool output alone are not valid origins. |
| `source_ref` | Optional opaque reference to the user action or event that supplied the approved item. It must not contain the source text. If the source is unavailable, record that limitation instead of reconstructing it. |
| `consent_ref` | Opaque reference to the applicable affirmative consent record and scope. Keep the consent record separate and apply its own access and retention rules. |
| `revision` | Monotonically increasing revision for the logical item. Use it to distinguish approved replacements and prevent stale writes from silently becoming current. |
| `item_status` | Minimal lifecycle state, such as active, superseded, or pending deletion. Only an active approved revision may be considered for retrieval. Detailed deletion state and semantics are deferred to P07-07 and P07-08. |

These fields describe provenance. They do not replace the separately protected memory content, consent record, authorization check, or user controls. Provenance itself can reveal user activity and must receive least-privilege access and a defined retention period before implementation.

## Timestamp semantics

| Timestamp | Meaning |
| --- | --- |
| `created_at` | Time the approved first revision was committed to the trusted memory service. |
| `updated_at` | Time the current revision was committed after an approved replacement. It equals `created_at` for the first revision. |
| `user_asserted_at` | Optional time or date the user explicitly says a fact became true or should take effect. Keep the precision and time zone the user provided. Do not infer it from the conversation timestamp. |
| `last_confirmed_at` | Optional time the user explicitly re-confirmed the current item. Do not refresh this timestamp just because the item was retrieved or used. |
| `superseded_at` | Time an approved replacement caused a prior revision to become inactive. The prior revision must no longer be eligible for retrieval. |

Record service timestamps as UTC in a standard, timezone-aware format such as RFC 3339. Show times to the user in the selected display time zone, and preserve date-only values as date-only. Keep event time, when the user says a fact is effective, separate from record time, when A.R.C.H.I.E. saves or changes it.

The trusted memory service supplies record timestamps. Client-provided timestamps are input data and cannot establish write order or approval time. If the service cannot determine a reliable timestamp or revision order, it must not claim a precise ordering. It should defer the write or preserve an explicit uncertainty that prevents unsafe conflict resolution. Offline timestamp and synchronization behavior requires separate design before an offline memory store is enabled.

## Revision and provenance rules

- Create provenance only after the user approves the exact item under P07-04. Do not persist provenance for declined candidates if it contains or points to their content.
- Bind each approved revision to its category, purpose, origin kind, applicable consent reference, and service-recorded timestamps.
- Keep the old approved revision active until a replacement is approved. Then mark the previous revision superseded and exclude it from retrieval. Retention and deletion of the old content and derived copies follow later Phase 7 policies.
- Do not overwrite provenance fields to make an inferred or unapproved change appear user-approved. If the origin or consent reference cannot be verified, the revision is ineligible for use.
- Store only opaque references and fields needed for user-visible source explanation, conflict handling, consent checks, and lifecycle management. Do not duplicate prompts, responses, raw tool output, or account content in provenance.
- A correction to provenance must itself be attributable and must preserve a truthful distinction between the prior record and the correction. Exact audit-event design is deferred to P07-16.

## Synthetic example

For a fictional response preference, “Use concise explanations,” an approved record could conceptually contain an opaque item ID, the owner scope, the `response_preference` category, a narrow purpose, `direct_user_statement` origin, an opaque source-event reference, a consent reference, revision `1`, active status, and service-recorded creation and update timestamps. The preference text is the memory content and is not repeated in logs or unrelated provenance fields. If the user later approves “Use concise explanations with a short example,” revision `2` becomes active, the first revision is marked superseded and no longer retrieved, and the replacement time is recorded separately from any user-stated effective date.

## Acceptance criteria for this design

- Each approved item has a minimal provenance record for owner scope, category, purpose, origin, consent reference, and revision.
- Provenance contains no raw source transcript, prompt, response, secret, or unrelated personal content.
- Creation, replacement, user-asserted effective time, and explicit re-confirmation have distinct timestamp meanings.
- Service timestamps are timezone-aware UTC. User-supplied date precision and time zone are preserved without invented precision.
- Client clocks cannot silently set approval order, and uncertain write ordering does not produce a false precision claim.
- Only an active, approved, consent-valid revision is eligible for later retrieval.
- Provenance access and retention are identified as unresolved implementation controls, and no runtime or personal-content claim is made.

## Decisions left for later tasks

Later Phase 7 tasks must define inspection and correction controls, retention and expiry for both content and provenance, deletion across revisions and backups, audit-event details, storage and encryption, access enforcement, retrieval behavior, cross-device sync, and runtime verification. No database schema, clock service, synchronization protocol, or retention period is selected here.

## P07-05 completion evidence

This design defines minimal provenance fields and timestamp meanings for fictional memory records. No personal data, storage, or runtime behavior was used or enabled. P07-06, user inspection of stored memories, is next.

