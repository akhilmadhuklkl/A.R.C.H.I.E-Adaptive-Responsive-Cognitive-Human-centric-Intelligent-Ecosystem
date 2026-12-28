# P07-04 Memory Creation and Update Policy

## Status and scope

This document defines a proposed creation and update policy for a future A.R.C.H.I.E. persistent-memory feature. It uses fictional examples only. It does not enable a memory store, authorize personal-content use, or select an implementation. The Phase 5 personal-content gate remains NO-GO, and v0.1 continues to exclude persistent personal memory.

This policy builds on the P07-01 memory boundary, P07-02 affirmative consent and item preview, and P07-03 candidate categories and exclusions. A qualifying item must pass all three before it may be persisted.

## Preconditions for any write

A memory creation or update may proceed only when all of these conditions are true:

1. Persistent memory is enabled through the affirmative P07-02 consent flow, and the consent state can be verified.
2. The exact item is within the P07-03 allowlist and contains no excluded or uncertain content.
3. The item has a clear continuing purpose that benefits future conversations. Current-session context is sufficient for one-time details.
4. The user has stated or confirmed the exact proposed wording. Model inference, repeated behavior, or a tool result alone cannot establish a memory.
5. A.R.C.H.I.E. has displayed the exact item, its purpose, and whether it is new or will replace an existing item. The user has affirmatively selected **Save** after any edits.

If any precondition is false or uncertain, do not write the item or any derivative. Keep eligible content only in the active conversation context under existing session rules, ask a clarifying question, or explain that persistent memory is unavailable.

## Creation policy

- A direct request such as “remember that the fictional Orion project uses a local API” may open an item preview. The request does not bypass the preview or eligibility check.
- A.R.C.H.I.E. must not silently create memories from conversational patterns, account content, browsing, voice, images, or repeated requests. If a candidate is presented for consideration, the user must state or confirm its exact wording.
- Preview one concise fact or preference at a time. Remove unrelated details and do not save the surrounding turn, transcript, attachment, message, or whole document.
- The preview identifies the item’s category and purpose in plain language. The user can save it, edit it, or decline it. Only the approved final wording may be persisted.
- A decline creates no memory and no content-bearing refusal record. If the user’s request is one-time or temporary, answer it in the current session without proposing persistence.
- Store no duplicate active item for the same user, category, and purpose. If a matching item may already exist but cannot be safely identified, stop and ask rather than creating a second copy.

## Update policy

- Consider an update only when the user explicitly corrects or changes an existing item, or asks A.R.C.H.I.E. to update it. A model’s belief that an item is stale is not sufficient to change it.
- Show the current item, proposed replacement, category, and purpose. For a material change, make the difference easy to see. Require a fresh affirmative approval before replacing the active item.
- Keep the approved existing item active until the replacement is approved. On approval, make the new version the one active item for that purpose, exclude the previous version from retrieval, and handle its retained copy under the later retention and provenance rules.
- If the new statement conflicts with an existing item and the intended value is unclear, ask the user which value is current. Do not merge, choose by recency, or keep both as active memories without confirmation.
- A temporary instruction such as “give me a detailed answer today” applies only to the current session unless the user explicitly asks to make it a continuing preference and approves the preview.
- A request to stop using memory follows P07-02 opt-out behavior. A request to forget or delete an item follows the later P07-07 inspection, editing, and deletion controls. Do not treat deletion as an update.

## Safe processing and failure behavior

- Do not persist the candidate, a draft, or a derived representation while waiting for approval.
- Do not use an item while memory is off, while consent is uncertain, or before an approved write is confirmed.
- Apply the same eligibility and user-approval rules to any later summary, embedding, search index, cache, replica, or synchronized copy.
- If a write or replacement has an uncertain outcome, do not assume it succeeded, create a duplicate, or retrieve the uncertain version. Report the uncertainty and require the trusted memory service to reconcile its state before another attempt.
- Keep prompts, proposed content, rejected items, and saved content out of operational logs. Future provenance and audit records must follow their own minimized schemas and retention rules.

## Synthetic examples

| User input | Proposed handling |
| --- | --- |
| “Remember for the fictional Orion project that the API runs locally.” | Check consent and category eligibility, show the concise item and project purpose, then save only after the user approves. |
| The user repeatedly asks for shorter replies without asking to save a preference. | Continue responding to the current requests. Do not infer or save a long-term preference. |
| “Actually, change my preference to detailed answers.” | Show the current preference and proposed replacement. Replace it only after the user confirms the exact new wording. |
| “Use detailed answers for this one.” | Apply the instruction to the current response only. Do not propose a persistent update. |
| The user gives two conflicting values for the same fictional project setting. | Ask which value is current. Keep the previously approved item active until the user approves a clear replacement. |
| A candidate includes an API token alongside a project preference. | Exclude the secret. Do not persist it or a representation containing it. Ask the user to provide a safe, redacted preference if appropriate. |

## Acceptance criteria for this design

- Every write requires verified enablement, allowlist eligibility, a continuing purpose, user-stated or user-confirmed wording, an exact preview, and affirmative approval.
- No candidate or derived form is stored before approval, and declines leave no content-bearing refusal record.
- New items are concise and avoid duplicate active items for the same purpose.
- Updates show the existing and proposed values, preserve the existing active value until approval, and require clarification for unresolved conflicts.
- One-time instructions do not become persistent preferences.
- Opt-out and deletion requests route to their separate controls.
- Uncertain consent, eligibility, write outcome, or conflict prevents use or creation until resolved.
- The design remains synthetic-only and makes no runtime, storage, or release-readiness claim.

## Decisions left for later tasks

Later Phase 7 tasks must define provenance and timestamps, user inspection and correction, deletion of prior and derived versions, retention and expiry, retrieval behavior, access controls, encryption and backup, audit events, synchronization, and runtime verification. No data schema, storage engine, conflict-resolution algorithm, or account integration is selected here.

## P07-04 completion evidence

This policy defines proposed preconditions for writing, creation and update flows, conflict handling, and safe failure behavior with fictional examples. No personal content or runtime behavior was used or enabled. P07-05, memory provenance and timestamps, is next.

