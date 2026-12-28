# P07-01 Definition of Persistent Memory

## Status and scope

P07-01 defines when information counts as persistent memory in A.R.C.H.I.E. This is a design record using fictional examples. It does not authorize collection, storage, retrieval, account access, or implementation of personal information. Phase 7 remains synthetic-only while the inherited Phase 5 personal-content gate is NO-GO.

## Definition

**Persistent memory is information or a derived representation that A.R.C.H.I.E. intentionally retains beyond the active conversation session and can retrieve or make available to a later assistant request to influence its response, decisions, or personalization.**

The definition applies regardless of storage format or location. A saved text item, profile field, summary, embedding, search index, extracted preference, or other representation qualifies when it can be used by A.R.C.H.I.E. in a later session. Compressing, summarizing, or transforming information does not remove it from this definition.

Qualification describes the kind of data and later use. It does not grant permission to collect or retain the data. Consent, categories, minimization, creation rules, access, retention, deletion, encryption, and backup are handled by their own Phase 7 tasks.

## Boundary test

For a data item or derived representation, ask two questions.

1. Does A.R.C.H.I.E. retain it after the active conversation session ends?
2. Can a later A.R.C.H.I.E. request retrieve it or receive it as context to shape a response or decision?

If both answers are yes, it is persistent memory. If information is retained but is never made available to later assistant requests, it is still stored data and needs an explicit purpose, access boundary, and retention rule. It does not become a memory feature solely because it exists in a log or database.

## Examples

| Example | Classification | Reason |
| --- | --- | --- |
| A fictional preference such as “use concise explanations” is saved and supplied to later conversations. | Persistent memory | It survives the session and can personalize a later response. |
| A summary of a fictional project is saved so a later session can continue the work. | Persistent memory | A derived summary can carry forward information even when the original conversation is absent. |
| An embedding or search index of fictional notes is queried during a future conversation. | Persistent memory | The stored representation makes earlier content available to influence a later response. |
| Turns held only in the current session’s temporary memory and cleared at reset or expiry. | Active conversation context | The content is limited to the current session and is not carried into a later session. |
| Static web application files cached to open the interface offline. | Application cache | They support the interface and do not carry user content into a later answer. |
| A retained request identifier, timing value, or fixed status code that is never used to personalize or answer. | Operational metadata | It may still need privacy and retention controls, but it is not assistant memory under this definition. |
| A model provider retains a request under its own service controls, and A.R.C.H.I.E. cannot retrieve it in later sessions. | Provider-side retention | It is outside A.R.C.H.I.E.’s memory store, though the data flow still requires separate review. |
| Conversation history is saved for a history screen but is not supplied to later assistant requests. | Stored conversation content | It is not yet a memory feature under this definition. Any later retrieval for assistant context is persistent memory and must be reviewed as such. |

## Design rules that follow

- Apply this definition to content and derived forms, including summaries and indexes.
- Do not treat storage format, encryption, or compression as a reason to exclude an item from memory review.
- Keep conversation history, operational metadata, application cache, and provider-side retention visible as separate data purposes.
- Do not infer permission to store an item from a user asking for a personal assistant or from the item being useful.
- Require later tasks to define consent and opt-out, allowed categories, creation and update rules, provenance, inspection, correction, deletion, retention, access controls, and protection before implementation.
- Use only fictional data in Phase 7 design examples until the personal-content gate is resolved.

## P07-01 completion evidence

P07-01 is complete when persistent memory has a clear definition, the boundary from active conversation context and other retained data is explicit, and synthetic examples cover both stored content and derived representations. This document records that baseline. It does not select a memory category, storage technology, consent behavior, retention period, or implementation. P07-02 explicit consent and opt-out behavior is next.

