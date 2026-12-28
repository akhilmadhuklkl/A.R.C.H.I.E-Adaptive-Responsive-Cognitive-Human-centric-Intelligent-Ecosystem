# P07-02 Explicit Consent and Opt-Out Behavior

## Status and scope

This document defines a proposed consent and opt-out experience for a future A.R.C.H.I.E. persistent-memory feature. It is a synthetic-only design. It does not enable memory, authorize personal-content use, select a storage or inference provider, or establish a legal basis for processing. The inherited Phase 5 personal-content gate remains NO-GO.

The proposal follows the existing v0.1 rule that conversation context is temporary and persistent personal memory is excluded. Implementation must wait until later Phase 7 work defines eligible categories, data flows, retention, deletion, protection, and the approved release gate.

## Recommended user-facing behavior

1. **Off by default.** Installing or using A.R.C.H.I.E., signing in, using a local model, or asking for a personal assistant does not enable persistent memory or count as consent.
2. **Explain before asking.** Before an enable control is offered, A.R.C.H.I.E. must explain in plain language what kinds of information the feature may save, why it would save them, how later answers may use them, where they would be stored or processed, and how to inspect, correct, disable, or delete them. The actual storage and route details must be known first.
3. **Require an affirmative action.** Consent must come from a clear user action on a control that says memory will be enabled. Silence, a preselected checkbox, continued app use, or a general request to remember the user is not enough to enable broad ongoing collection.
4. **Show each proposed item.** Before a new memory item is saved, show its exact proposed wording and purpose with clear **Save**, **Edit**, and **Don’t save** choices. Do not write the item or a derived representation before approval. A request such as “remember this” may start this review, but it does not silently bypass the preview.
5. **Allow an always-available opt-out.** Settings must provide a clear way to turn memory off. A supported plain-language request such as “stop using my saved memories” should reach the same control, with clarification if the request is ambiguous.

## Behavior by state

| State or action | Required behavior |
| --- | --- |
| Memory is off or has never been enabled | Do not create, retrieve, or supply persistent memory to assistant requests. Continue using only the active conversation context allowed by the existing session rules. |
| User reviews an item and chooses **Save** | Save only the displayed, approved item and only for the disclosed purpose. Keep provenance so the user can see where it came from. |
| User chooses **Edit** | Let the user edit the proposed wording. Save only after the user approves the edited version. |
| User chooses **Don’t save** | Do not save the item or a derivative of it. Do not keep the refused content in a consent or diagnostic log. |
| User turns memory off | Immediately stop new memory writes and stop retrieving or supplying existing memories to responses. Explain that turning the feature off stops use and creation, while deletion is a separate action. Provide a direct path to inspect and delete saved items. |
| User turns memory on again | Ask for an affirmative action after showing the current explanation. Do not silently restore use of existing items. If items remain, explain that they are stored but inactive and ask whether to reactivate their use or review/delete them. |
| Consent state is missing, invalid, or cannot be checked | Fail closed. Do not create or retrieve persistent memory. Explain that memory is unavailable until its state can be confirmed. |
| User changes route or device | Do not assume consent covers a different provider, storage location, or cross-device sync. Explain the changed data flow and obtain a separate affirmative choice before enabling that path. |

## Consent record and privacy boundaries

The future implementation should keep only the minimum non-content record needed to establish the user’s choice, such as the enabled/disabled state, the explanation version shown, the time of the choice, and the scope the user accepted. Do not copy saved memory text, prompts, or responses into consent logs. The record itself needs access, retention, and deletion rules, which later tasks must define.

Consent is specific to persistent memory. It does not approve hosted inference, account integrations, device synchronization, conversation-history retention, or other data uses. Those require their own disclosures and controls. A.R.C.H.I.E. must not imply that local inference means no operating-system, runtime, backup, or device-level retention.

## Acceptance criteria for the design

- The default state is clearly off and is not changed by ordinary use.
- The design identifies an informed, affirmative enable action and the information that must be disclosed before it.
- A proposed memory item is previewed and approved before either the item or its derivative is persisted.
- Declining an item leaves no saved copy or content-bearing refusal record.
- Turning memory off immediately prevents future writes and retrieval, and the interface explains that off is not the same as deletion.
- Re-enabling requires a new affirmative action and does not silently resume prior retrieval.
- Missing or uncertain consent state prevents memory operations.
- Provider, storage-location, or cross-device scope changes require a new explanation and choice.
- The proposal remains consistent with the current no-memory v0.1 rule and the NO-GO personal-content gate.

## Decisions intentionally left open

Later Phase 7 tasks must define eligible memory categories and sensitive-data exclusions, the exact consent screen and wording, retention and consent-record lifecycle, deletion of source and derived copies, backup handling, storage and encryption, multi-device behavior, and the release evidence needed to lift the personal-content gate. No product runtime behavior is claimed as implemented or verified here.

## P07-02 completion evidence

This design supplies a default-off, affirmative-consent proposal, item-level review, immediate opt-out behavior, recovery when consent state is uncertain, and acceptance criteria. It uses fictional examples and makes no changes to application behavior. P07-03, allowed memory categories and exclusions, is next.

