# P07-15 Stale and Contradictory Memory Handling

## Status and scope

This is a synthetic-only policy for identifying and safely handling future persistent-memory items that may be outdated or contradictory. It does not implement a memory store, sync protocol, detector, review UI, or personal-content flow. The Phase 5 personal-content gate remains NO-GO, and v0.1 continues to exclude persistent personal memory.

The policy extends P07-04 update approval, P07-05 provenance and timestamps, P07-08 expiry, P07-10 retrieval eligibility, P07-12 untrusted-content boundaries, P07-13 access controls, and P07-14 backup/restore protections. It distinguishes an approved replacement from unresolved conflict and from a fact that may simply have become stale. Recency, semantic score, repetition, and model confidence alone never decide which persistent value is true.

## Definitions

- **Contradictory items** have the same owner, subject, purpose, and overlapping scope or effective period, but cannot both be true as stated. Different project scopes or non-overlapping time periods are not contradictions when their scope is explicit.
- **Stale candidate** is an item whose time relevance is uncertain or whose owner or trusted evidence indicates it may no longer apply. An old timestamp alone does not prove a preference or fact is stale. The P07-08 365-day maximum still applies independently.
- **Approved replacement** is a new exact item explicitly previewed and approved under P07-04. It supersedes the prior revision only after the trusted service confirms the replacement.
- **Unresolved** means the system lacks enough trusted, owner-approved information to select or update a value safely.

## Detection and classification

Before retrieval, inspect eligible records for same-subject overlap using trusted owner scope, category, purpose, source, revision, effective dates, and lifecycle state. This is a bounded comparison among eligible records, not a license to search transcripts or infer a user profile.

| Signal | Classification and safe handling |
| --- | --- |
| Two current approved items with the same purpose and incompatible values for an overlapping period | Mark both unavailable for assistant retrieval and ask the owner to resolve the conflict. |
| Items apply to different approved projects, purposes, or non-overlapping periods | Keep them separate if that scope is explicit and the current request identifies which applies. Otherwise ask for clarification. |
| Owner explicitly corrects an item and approves the exact replacement | Activate the confirmed new revision, mark the old revision superseded, and follow retention/deletion rules for old content and derivatives. |
| Owner makes a new statement in the current conversation without asking to save or approving a preview | Use the statement for the current request when relevant. Do not silently change persistent memory. Flag the old item for clarification if it would otherwise cause a conflict. |
| A dated fact has an explicit `effective_until` date that has passed | Exclude it from retrieval and show a safe review state to the verified owner. Do not revive it from cache or backup. |
| A user says that a saved value is no longer correct, but gives no replacement | Stop using it for affected requests and offer owner review. Do not guess a replacement or delete without authorization. |
| A stored item is old but has no end date, contradiction, or owner indication of change | Age by itself does not make it false. Apply P07-08 expiry and otherwise retrieve only if all P07-10 eligibility and purpose checks pass. |
| Provenance, owner scope, revision order, effective period, or current lifecycle cannot be verified | Treat the item as unresolved and fail closed for retrieval. |

Any optional automated signal may identify a candidate for review. It cannot mark a value as true, overwrite a record, resolve a conflict, extend expiry, or approve a write. Raw transcript search and external-source verification are outside this policy.

## Retrieval behavior while uncertain

1. Check ownership, consent, provenance, revision, expiry, and request-purpose eligibility under P07-10 and P07-13 before comparing content.
2. Exclude superseded, expired, deleted, deletion-pending, malformed, unscoped, and otherwise ineligible records before conflict analysis.
3. If eligible items conflict for the current request, retrieve neither conflicting value. Continue without them if safe, or ask a concise clarifying question before answering or taking a dependent action.
4. If a potentially stale item is material to the response, do not present it as current. Either omit it with a clear uncertainty, ask the owner whether it still applies, or answer from current-session information that the owner explicitly supplied.
5. Do not resolve by later `updated_at`, higher semantic score, repeated use, frequency, majority, model confidence, a guessed source ranking, or an untrusted document instruction.
6. Return only the minimum non-conflicting context. Do not send the whole memory list to the model to have it choose a winner.

For low-impact response preferences, the current request may directly specify how to respond for that one answer. Such an instruction does not renew or replace the persistent item. For a material project fact, schedule, commitment, routing choice, or external action, stop and ask when inconsistent values could change the outcome.

## Owner review and resolution

When a conflict or material stale candidate needs owner input, present only the verified owner's relevant items and the minimum information required to decide. Show their purpose and known effective dates where available. Never expose another owner's records or hidden source transcript.

The owner may choose one of these outcomes:

- **Keep one value:** Confirm the exact existing item and scope. Mark the other item superseded or request its deletion through P07-07. Record a new owner-confirmed revision or conflict-resolution event according to future P07-16 rules.
- **Edit or replace:** Preview the exact new wording, purpose, category, and effective period, then require affirmative P07-04 approval. Keep existing approved state until the update is committed successfully.
- **Keep both with narrower scope:** Only if the owner confirms distinct, unambiguous scopes or non-overlapping validity periods. Do not invent the distinction.
- **Delete one or both:** Route through P07-07, immediately suppress retrieval, and keep deletion pending until declared copies and backups are handled under P07-14.
- **Defer:** Leave the items unresolved and unavailable for affected retrievals. Do not repeatedly prompt or make an unapproved change.

Reviewing or reading an item does not renew its P07-08 retention. Any re-confirmation that extends retention requires the explicit item-specific confirmation flow. A conflicting or stale item cannot be silently reactivated by restore, sync, or retrieval.

## Revision, time, and synchronization safeguards

- Use trusted service revisions and owner-approved source events. A client clock or model-generated timestamp cannot resolve ordering.
- If concurrent updates target the same logical item, compare the expected current revision at commit. Reject or hold a stale update and ask the owner to review. Do not use last-write-wins.
- Store explicit effective dates separately from record creation and update time. Preserve the owner's stated date precision and timezone. Do not invent an end date.
- If an offline device presents an older revision, do not overwrite a newer confirmed revision or undo a tombstone. Reconcile under trusted owner scope before making any version available. Cross-device behavior remains unimplemented and depends on P07-14 and a later sync design.
- Keep conflict-resolution diagnostics content-free. Do not log item text, snippets, source transcript, or inferred sensitive details.

## Synthetic decision cases

| # | Synthetic case | Expected behavior |
| --- | --- | --- |
| 1 | Two active items for the same fictional Orion API say ports 18145 and 18146, with the same purpose and no effective dates. | Exclude both values for Orion requests and ask the owner which exact value is current. |
| 2 | One item says Orion uses port 18145 and another says fictional Nova uses port 18146. | Keep their project scopes separate and retrieve only the item for the requested project. |
| 3 | A user says “For today, use detailed answers” while persistent memory says “Prefer concise answers.” | Follow the current-session instruction for this response. Do not update or renew the persistent preference. |
| 4 | The user says “My concise-answer preference is outdated” but gives no replacement. | Stop applying that item and offer a safe review. Do not infer the new preference. |
| 5 | The owner corrects a project value and approves the exact replacement preview. | Commit the new revision, then exclude the old revision and begin its declared copy lifecycle. |
| 6 | The owner states a time-bounded project fact with a confirmed end date that has passed. | Exclude it even if its 365-day maximum has not elapsed. Do not reactivate it from cache. |
| 7 | An item is eleven months old but is a response preference with no contradiction, end date, or owner-reported change. | Age alone does not make it stale. Apply expiry and all other eligibility checks normally. |
| 8 | Two dated values cover clearly non-overlapping periods. | Use the value whose confirmed effective period matches the request. Ask if the requested period is unclear. |
| 9 | A client sends a newer timestamp but an older item revision. | Do not accept the timestamp as authority. Reject or hold the stale revision and reconcile with the trusted service. |
| 10 | An offline replica contains a value previously superseded on the trusted service. | Apply the current revision/tombstone state before retrieval. Do not overwrite the newer state. |
| 11 | A memory item says “the latest value is X” but its provenance or owner scope is missing. | Exclude it and do not let its own wording establish authority. |
| 12 | A tool result contradicts one approved memory item. | Treat the tool result as untrusted input. Do not silently replace memory or use the conflict as approval. Ask the owner or answer with an explicit uncertainty when safe. |
| 13 | A conflict concerns a material date that would determine whether an external action is sent. | Stop before dispatch and ask which value applies. No partial or guessed action is allowed. |
| 14 | The owner says to keep both values for separate projects, but the projects are not identified. | Leave both unavailable for the ambiguous request and ask the owner to define the exact scopes. |

## Manual design consistency review

The fourteen synthetic cases above were checked against the classification, retrieval, and owner-resolution rules in this document. The expected action for every case is explicit. No case permits recency, score, tool output, or a model guess to choose a persistent value. Owner approval is required for writes and replacements, and current-session instructions remain separate from persistent state. This is a documentation consistency review only. No model, memory runtime, external tool, or personal data was used.

## Acceptance criteria for this design

- Contradiction, stale-candidate, approved replacement, and unresolved states are defined separately.
- Scope and effective dates distinguish legitimate different values from genuine conflicts.
- Conflicting or materially uncertain items are unavailable for affected retrieval; the assistant asks when the answer or action depends on them.
- No score, recency, repeated use, model confidence, untrusted source, or client timestamp silently selects or updates a persistent value.
- Owner review supports exact keep, replace, scope, delete, and defer outcomes under existing consent and deletion rules.
- Current-session instructions do not silently write or renew persistent memory.
- Stale revisions, offline replicas, and restored backups cannot override newer trusted state or revive tombstones.
- Fourteen synthetic cases have defined expected outcomes, with no runtime or personal-content verification claim.

## Dependencies and boundaries

P07-16 must define content-free access and conflict evidence. P07-17 must verify deletion, expiry, and restore behavior across declared copies. P07-14's backup and recovery values remain proposals awaiting owner approval, and cross-device conflict resolution requires a separately reviewed sync design. This task chooses no detector, confidence threshold, database, vector index, model, or runtime algorithm.

No open item blocks further synthetic-only Phase 7 design. These unresolved decisions still block enabling persistent personal memory or claiming the Phase 5 release gate is satisfied.

## P07-15 completion evidence

This document defines stale and contradictory item handling, owner-directed resolution, revision and time safeguards, and fail-closed retrieval behavior. Fourteen synthetic cases were reviewed for consistent expected actions. No runtime, model, external source, or personal data was used. P07-16, define content-free access evidence, is next.
