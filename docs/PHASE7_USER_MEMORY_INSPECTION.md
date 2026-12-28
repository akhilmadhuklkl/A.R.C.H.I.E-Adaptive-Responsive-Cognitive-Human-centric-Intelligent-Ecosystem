# P07-06 User Inspection of Stored Memories

## Status and scope

This is a synthetic-only design for how an owner can inspect future A.R.C.H.I.E. memory records. It does not enable persistent memory, authorize personal-content use, or implement a management screen. The Phase 5 personal-content gate remains NO-GO, and v0.1 continues to exclude persistent personal memory.

Inspection is a user-initiated management action. It is separate from assistant retrieval for personalization. Turning memory off stops assistant reads and writes, while an authenticated owner must still be able to inspect retained memory items and use the separate controls defined by later tasks.

## User-facing view

Provide a clear **Memory** management view in settings. It should show the owner’s memory records in a readable list and allow opening one item for details. Each item view should display only user-relevant fields:

- The saved memory text, exactly as the approved active or retained revision is stored.
- Its category and the purpose for which it was saved.
- A plain-language source explanation based on `origin_kind`, such as “You asked A.R.C.H.I.E. to remember this” or “You approved this wording.”
- When it was saved and last approved for change, shown in the user’s selected time zone. If the service has an uncertain time or a user-provided date-only value, preserve and label that precision honestly.
- Its current state, such as active, superseded, or pending deletion, with a clear explanation of whether the assistant may use it. Do not show deleted content as if it were still present.
- A clear route to the existing memory on/off control and, when available, to separate edit and delete controls. P07-06 does not define the behavior of those later controls.

Do not show raw opaque IDs, internal owner-scope values, consent references, tokens, database paths, internal error details, or a source conversation transcript. If a source conversation is no longer retained, show the safe origin explanation and date without trying to reconstruct the conversation.

## View states

| State | Required behavior |
| --- | --- |
| Memory is off, with retained records | State clearly that the assistant is not using memories. Still allow the authenticated owner to inspect retained records. Do not reactivate assistant retrieval as a side effect of opening the view. |
| Memory is on, with active records | Show the approved active records and explain that they may be used according to the consented purpose. Inspection itself does not alter or refresh an item. |
| No records exist | Show an honest empty state that says no saved memories are available. Do not fabricate examples from the user’s current conversation. |
| Inactive or superseded records are retained | Make their inactive state visible in a separate section or clear status label, and explain that the assistant does not use them. Their retention and deletion remain governed by later policies. |
| Owner authentication or scope cannot be verified | Show no memory content. Ask the owner to restore the trusted session or report that the view is unavailable. An opaque item ID alone cannot authorize access. |
| Provenance or timestamp is incomplete | Show the available information and label what is unknown. Do not infer a source, approval event, or precise date. |
| Data cannot be loaded or the result is partial | State the limitation, distinguish loaded records from unavailable ones, and do not claim the list is complete. Do not place memory content in error logs. |

## Access and privacy requirements

- The trusted service must verify the authenticated owner and owner scope on every list and detail request. The browser must not decide access from a supplied memory ID.
- Return only records within the owner’s authorized scope and only fields needed for inspection. Apply the same access restrictions to active, superseded, and pending-deletion records.
- A management-view read while memory is off must not make content available to the assistant, another agent, or a new inference request.
- Do not send the full memory list to a model merely to render the screen. The interface should display the authorized service response directly.
- Keep memory text, category, purpose, and source detail out of ordinary operational logs, analytics, crash reports, and URL query strings. Log only allowlisted, content-free outcome metadata if later approved.
- Provide accessible labels, keyboard operation, clear loading/empty/error states, and an understandable time-zone display. Do not use color as the only indicator of state.
- If export or delete controls are added later, they must follow their assigned Phase 7 policy and cannot be represented as completed by this view-design task.

## Synthetic example

A fictional owner opens Memory while the feature is off. The page says that assistant use is off, then lists a retained item with its approved text, category “Response preference,” purpose “Personalize response format,” source explanation “You approved this wording,” saved date, and state “Inactive — not used in answers.” The page offers an item-management route but does not turn memory back on. It does not show the original conversation or any internal IDs.

## Acceptance criteria for this design

- The owner has a clear way to inspect saved records independently of assistant memory use.
- The view shows saved text, category, purpose, safe provenance, timestamps, and lifecycle status with honest uncertainty.
- Off, empty, unauthenticated, incomplete-data, loading, and failure states are defined.
- Owner scope is checked by the trusted service for both list and item-detail requests.
- Opening the view does not enable memory, personalize a response, refresh item confirmation, or expose content to a model.
- Internal identifiers, source transcripts, secrets, and raw service errors are not presented to the user or leaked through logs and URLs.
- The design remains synthetic-only and makes no implementation or release-readiness claim.

## Decisions left for later tasks

P07-07 defines edit and delete controls and their interaction with superseded revisions. Later tasks must establish retention and expiry, backup and deletion semantics, retrieval and access enforcement, audit events, storage and encryption, cross-device behavior, and runtime verification. This task selects no endpoint, storage layout, pagination scheme, export format, or retention period.

## P07-06 completion evidence

This design defines an owner-facing inspection view, data minimization, access requirements, and honest UI states using fictional records. No personal data or memory store was used or enabled. P07-07, user editing and deletion of memories, is next.

