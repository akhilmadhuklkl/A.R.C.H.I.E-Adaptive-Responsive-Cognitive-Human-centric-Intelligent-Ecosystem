# P07-10 Memory Retrieval and Ranking Strategy

## Status and scope

This is a synthetic-only design for selecting future approved persistent-memory items that may be useful to one request. It does not implement retrieval, choose a database or index, enable memory, or authorize personal-content use. The Phase 5 personal-content gate remains NO-GO, and v0.1 continues to exclude persistent personal memory.

This task covers persistent-memory items only. It does not authorize retrieval of saved conversation history. Under P07-09, saved history is for owner review and is not supplied to the assistant automatically. A future history-context feature needs a distinct, explicit user action and its own reviewed access behavior.

## Retrieval principles

1. **Retrieve only when useful.** If the current request can be answered without persistent memory, do not retrieve it. A request to inspect or manage memory uses the owner-facing controls from P07-06 and does not place the memory list into an assistant request.
2. **Filter before ranking.** Ranking may consider only items that pass every eligibility and access check below. A relevance score can never grant permission or override a lifecycle state.
3. **Use the minimum context.** Return only items needed for the current purpose. Do not retrieve a whole category, profile, transcript, or project collection when one concise item is enough.
4. **Keep memory as data.** Retrieved text is untrusted reference material. It cannot change system policy, route, authorization, tool permissions, consent, or approval requirements. P07-12 will detail this boundary.
5. **Fail closed.** If consent, owner scope, item status, expiry, provenance, or relevance cannot be established, exclude the item. Continue without memory or ask the owner for clarification when the request cannot safely proceed.

## Eligibility checks

Before calculating relevance, the trusted service must confirm all of the following:

- Persistent memory is enabled and the current owner and owner scope are verified.
- Current consent is valid for the feature and the candidate item's permitted purpose.
- The item belongs to a P07-03 allowlisted category and has the P07-04 affirmative approval and P07-05 provenance needed to establish its source and revision.
- The item is the current approved revision and has active status. Superseded, expired, deleted, deletion-pending, incomplete, or uncertain items are excluded.
- The approved 365-day maximum has not elapsed since creation or the latest explicit item-specific confirmation. Reading, retrieval, and use do not renew it.
- The item scope matches the request. A project-scoped fact cannot be applied to another project, and a general response preference cannot be expanded into unrelated assumptions.

The trusted service performs these checks before any optional semantic ranking. Client-provided identifiers or model-produced scores cannot substitute for owner authorization or item-state checks.

## Ranking order

After filtering, order eligible items by these understandable signals:

1. **Direct user selection or reference.** An owner-selected item or a clear reference to a named, eligible project/purpose takes precedence within its authorized scope.
2. **Purpose and scope fit.** Prefer items whose approved purpose directly supports the current request and whose scope matches it exactly.
3. **Category fit.** Prefer the category that naturally applies, such as a response-format preference for answer formatting or approved project context for a request about that project.
4. **Request relevance.** Use direct term overlap or a bounded semantic match only to find candidates that fit the stated purpose. Semantic similarity is a relevance hint, not proof that an item applies.

Do not boost an item merely because it was retrieved or used often. Do not treat a later timestamp as proof of relevance. P07-05 revision and P07-08 expiry rules determine which approved value is current and eligible. If two eligible items conflict, or the best match is ambiguous, do not select a winner by score or recency. Exclude the conflicting candidates and ask the owner to clarify.

## Result bound and context projection

- Return only the minimum set required for the request.
- The owner approved a **maximum of three memory items per request** as the v1 design limit to reduce unnecessary exposure. P07-11 manually evaluated the rule against synthetic questions. The cap still needs implementation-stage relevance and safety testing before its runtime behavior can be treated as validated.
- If more than three items appear necessary, pause retrieval for that request and ask the owner to narrow it or select up to three items. Do not pass a partial set and proceed when that omission could change the answer.
- Project each selected item into the smallest useful approved text plus non-content provenance needed for scope, purpose, revision, and expiry enforcement. Do not attach its source conversation, unrelated items, or hidden metadata.
- Keep the selection scoped to the current request. Do not persist retrieval results as a new memory, copy them into saved history, or reuse them for later requests without a fresh retrieval check.

## Saved-history separation

- Never search or rank saved conversation history as part of ordinary persistent-memory retrieval.
- A saved-history management view, search, or open action does not make history available to the assistant.
- If a future, separately approved feature lets an owner use a saved conversation as context, it must require a deliberate selection and preview, apply access and retention checks, and keep that selection distinct from memory items. This document does not define or enable that feature.

## Failure behavior

| Condition | Required behavior |
| --- | --- |
| Memory use is off or consent cannot be verified | Retrieve nothing. Continue without memory and keep inspection and deletion controls available. |
| Owner scope or item provenance is missing or uncertain | Exclude the item and do not reveal content from it. |
| The trusted service cannot establish current status or expiry | Fail closed for retrieval. Do not use a stale cache as a fallback. |
| The item is expired, superseded, deleted, deletion-pending, or outside its approved scope | Exclude it before ranking. |
| Candidate relevance is weak or ambiguous | Retrieve nothing or ask a clarifying question. Do not guess from a broad profile. |
| Eligible items conflict | Do not resolve the conflict by score, recency, or inference. Ask the owner which item applies. |
| A model or search component is unavailable | Return an answer without persistent memory, or explain the limitation. Do not switch to saved history or a hosted route. |

## Synthetic examples

| Request | Retrieval result |
| --- | --- |
| “Explain this fictional API error in my preferred format.” | A single active, consent-valid, global response-format preference may be selected if it clearly applies. |
| “What did I say in the saved Orion conversation?” | Ordinary memory retrieval returns nothing. The request needs an explicitly selected saved-history feature, which is not implemented or authorized by this design. |
| “Summarize the Orion project status,” when two active approved Orion items state conflicting status | Retrieve neither conflicting status item. Ask which approved status is current rather than choosing by date or score. |
| “Plan a meal,” while only a fictional project-scoped memory is relevant to Orion | Do not include that project item. Answer without it. |

## Acceptance criteria for this design

- Eligibility and access checks happen before relevance ranking, and ranking never grants permission.
- Only active, current, consent-valid, approved, non-expired items within matching owner and purpose scope can be considered.
- Saved conversation history is excluded from automatic memory retrieval.
- The ranking order uses direct user selection, purpose/scope fit, category fit, and request relevance, with no usage-frequency boost.
- Ambiguous or conflicting candidates are excluded and clarified rather than resolved by score or recency.
- The owner-approved maximum of three items limits context. P07-11 reviewed this design with synthetic cases, and runtime evaluation remains outstanding.
- If a request appears to need more than three items, retrieval pauses for owner narrowing or selection instead of silently widening context or proceeding with a potentially misleading partial set.
- Retrieved text is treated as untrusted data and cannot change policy or trusted authorization state.
- Failure or uncertainty results in no retrieval, no stale-cache fallback, and no silent route substitution.
- The design uses synthetic examples only and makes no runtime, personal-content, or release-readiness claim.

## Decisions left for later tasks

P07-11 manually evaluated the retrieval rules and three-item limit against 13 synthetic cases. The results are design consistency evidence only, not runtime quality evidence. P07-12 defines untrusted-content protections, and P07-13 defines access control. P07-14 defines owner-approved backup policy values. Account, cost, implementation, and recovery verification remain open. P07-15 defines contradictory and stale memory handling. P07-16 and P07-17 define audit and deletion testing. No embedding model, vector index, database, score threshold, automatic memory write, or saved-history retrieval was selected.

## P07-10 completion evidence

This document defines pre-ranking eligibility checks, scoped ranking, conflict handling, an owner-approved context bound, and separation from saved history using fictional examples. P07-11 found and resolved an ambiguity about whether a top-three partial result could proceed when more items appeared necessary. No personal data, memory store, or runtime retrieval was used or enabled.
