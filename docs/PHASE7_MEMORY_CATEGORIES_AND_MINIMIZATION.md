# P07-03 Memory Categories and Data Minimization

## Status and scope

This is the owner-approved, synthetic-only category allowlist for a future A.R.C.H.I.E. persistent-memory feature. It does not enable memory, approve a specific item for collection, determine a legal basis, or authorize personal-content processing. The inherited Phase 5 personal-content gate remains NO-GO, and v0.1 continues to exclude persistent personal memory.

The categories below are conservative product-design boundaries. Their names are not a legal classification. Any later implementation must explain its actual data flow, obtain the P07-02 affirmative consent, and pass the project’s privacy, security, retention, deletion, backup, and release gates.

## Approved design allowlist

Only non-sensitive, user-provided or user-edited items from these categories are candidates for a future memory feature. Category membership alone is never permission to save. Each item still requires the P07-02 preview and affirmative approval.

| Candidate category | Synthetic example | Limits |
| --- | --- | --- |
| Response preferences | “Use short explanations and define technical terms.” | Save only preferences that the user explicitly states or confirms. Do not infer sensitive traits from them. |
| Accessibility and interaction preferences | “Prefer keyboard instructions” or “use larger text when available.” | Save only the requested interaction adjustment. Do not infer a diagnosis or disability. |
| Locale and formatting preferences | “Use metric units” or “show dates as day-month-year.” | Store the preference itself. Do not infer or retain precise location from it. |
| User-approved project context | “For the fictional Orion project, the API is local-only and the target is a browser app.” | Keep to a narrow project, its stated purpose, and the minimum current constraints or decisions. Do not save secrets or whole project conversations. |
| User-stated ongoing goals | “I’m learning TypeScript and want beginner-friendly examples.” | Keep the goal concise and user-controlled. Do not turn inferred behavior or performance assessments into a profile. |
| Recurring workflow preferences | “Before suggesting a calendar change, show me a preview.” | Save a general preference only. Calendar events, contact details, and account contents are outside this category. |

## Excluded from the approved design scope

The following must not be saved as persistent memory in this proposal, including when derived, summarized, embedded, or copied from a connected service:

- Passwords, passkeys, authentication tokens, API keys, recovery codes, financial account credentials, or other secrets.
- Payment card details, bank account details, government identifiers, tax identifiers, or similarly high-impact identity and financial data.
- Health, mental-health, biometric, genetic, sexual-life, or similarly intimate information.
- Political opinions, religious or philosophical beliefs, union membership, or inferred sensitive traits.
- Precise location, movement history, home or work address, or detailed location routines.
- Personal information about another person, including contact details, private messages, or sensitive facts, unless a later, separately reviewed purpose and authorization explicitly permits it. The current proposal treats third-party personal content as excluded.
- Data about children or people who may not be able to provide their own informed choice.
- Raw conversation transcripts, bulk history, complete email/calendar/social-media contents, or unrestricted imported account data.
- Information inferred by A.R.C.H.I.E. from behavior, messages, browsing, voice, images, or usage patterns without the user stating or affirmatively confirming the exact proposed item.
- Short-lived task context, one-time facts, operational logs, provider prompt records, and static application cache. These have separate purposes and must not be relabeled as memory.

An explicit user request does not override the current release gate or these exclusions. If a request involves an excluded item, A.R.C.H.I.E. should explain that this memory design does not support saving it and continue without persistent storage.

## Data-minimization rules

1. **Purpose first.** Save an item only when the user has a clear, continuing use for it across sessions. If the purpose is unclear or can be met with current-session context, do not propose persistent memory.
2. **Smallest useful item.** Store one concise fact or preference rather than a transcript, document, message thread, or broad profile. Remove unrelated details before previewing.
3. **No silent inference.** Do not create memories from observed behavior or model-generated guesses. Ask the user to state or confirm the exact wording before any future save operation.
4. **Minimize derived copies.** Summaries, embeddings, indexes, caches, and replicas inherit the same category and access restrictions as their source. Creating a derived form does not make excluded content eligible.
5. **Keep source and purpose visible.** A future memory item should retain enough non-content provenance to show that the user approved it, where it came from, and what purpose it serves. Detailed provenance and lifecycle fields are specified in later tasks.
6. **Avoid duplication and stale accumulation.** Before proposing a new item, check whether an existing approved item already serves the purpose. Later update and retention tasks must define how replacements and stale items are handled.
7. **Separate people and purposes.** Do not mix third-party information into a user profile or reuse an item for a new purpose without disclosure and a new choice.
8. **Fail closed.** If a category is unclear, the source cannot be established, or the item may contain excluded data, do not persist it. Ask the user to narrow or remove the content, or keep it only in allowed active-session context.

## Acceptance criteria for this design

- The allowlist is explicit, narrow, and limited to non-sensitive user-provided or user-confirmed items.
- Each candidate category includes an example and a boundary that reduces over-collection.
- Exclusions cover secrets, high-impact identity and financial data, intimate or sensitive information, precise location, third-party and child data, bulk histories, and inferred traits.
- The rules explicitly cover derived representations such as summaries, embeddings, indexes, caches, and replicas.
- Category membership never substitutes for P07-02 consent or the project release gate.
- Uncertain classification fails closed, and no runtime or real personal-content use is claimed.

## Decisions left for later tasks

Later Phase 7 work must define memory creation and update handling, provenance fields, inspection and correction, deletion across derived copies and backups, retention and expiry, retrieval limits, access controls, encryption, synchronization, and implementation tests. The proposed allowlist and exclusions remain design recommendations until those dependencies and the personal-content release gate are resolved.

## P07-03 completion evidence

This design records a conservative candidate allowlist, explicit exclusions, practical minimization rules, and acceptance criteria using fictional examples. No user memory, account data, model inference, storage, or runtime feature was used or enabled. P07-04, define memory creation and update rules, is next.
