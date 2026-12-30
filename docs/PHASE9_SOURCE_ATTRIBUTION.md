# Phase 9 P09-12 productivity source attribution

**Task** P09-12 · **Status** Complete for the synthetic daily planning demo · **Scope** Synthetic daily planning only · **Phase** Personal productivity

## Purpose and boundary

This task makes it clear where each task and reminder shown in the daily plan came from. The current view reads session-scoped synthetic task and reminder samples from the local API. Attribution identifies those sources and the source record revision. It does not claim that a fixed sample is a real personal record, a calendar event, or an external fact.

The current implementation has no model-generated answer and no external source. Attribution must be supplied by the API from its known data source. The browser displays the label, record identifier, and revision returned by the API. It must not invent a provider, account, file, or web citation.

## Attribution contract

| Output             | Source label                           | Record reference                      | Revision                         | Separate explanation                                                                                      |
| ------------------ | -------------------------------------- | ------------------------------------- | -------------------------------- | --------------------------------------------------------------------------------------------------------- |
| Planned task       | `A.R.C.H.I.E. synthetic task list`     | The task's existing `task_id`         | The task's `source_revision`     | The `reason` field explains fixed sample ordering and explicitly says no personal priority was inferred.  |
| Reminder reference | `A.R.C.H.I.E. synthetic reminder list` | The reminder's existing `reminder_id` | The reminder's `source_revision` | The schedule label is shown as selected. It is not a delivery time or proof that a notification was sent. |

Attribution is rendered beside the item it supports. The displayed revision identifies the observed in-memory sample state. It is not a timestamp or a durable version guarantee. The response remains marked `synthetic_demo`, uses `fixed_sample_order`, and declares `changes_applied: false`.

## Rules for future productivity answers

- Keep source and reasoning separate. A source says where a fact or record came from. A rationale says how A.R.C.H.I.E. used that fact to produce an order or summary.
- Attribute factual task, reminder, or calendar details to the exact authorized source record. For a future calendar integration, show the connected provider and calendar/source name, a stable event reference only when safe, and the observed or updated time when available.
- For derived statements, identify the supporting records and describe the transformation. Do not imply a source directly stated a conclusion that A.R.C.H.I.E. calculated.
- Never fabricate a citation or mark a source as current when freshness is unknown. If a source is unavailable, stale, partial, or permission-filtered, disclose that limitation next to the affected answer and omit unsupported claims.
- Keep attribution within the same owner and permission scope as the data. Do not expose another user's record identifiers or source existence.
- Do not put task titles, reminder text, event content, tokens, or full answer bodies into routine diagnostic logs just to support visible attribution. Any audit trail needs a separately approved content-minimizing retention design.
- A model or agent cannot assert source provenance by itself. Trusted application code must attach provenance from the authorized read result and preserve it through summarization.

## Verification

- API tests verify that task and reminder entries include the correct synthetic source labels, record identifiers, and source revisions.
- The browser test verifies that the attribution is visible beside each sample item.
- Source records before and after the planning request remain unchanged.
- The feature uses synthetic data only and makes no external request, account connection, model call, or notification.

## Open boundaries

This implementation does not establish attribution for real personal data, model-generated summaries, connected calendar data, or remote sources. Account identity, source freshness, durable revision history, cross-device references, and content-safe provenance retention require decisions and tests before those sources are used. Personal-content use remains NO-GO.

## Completion record

P09-12 is complete for the synthetic daily planning demo. The API returns the source label with each task and reminder. The browser shows the label beside the item with its record reference and revision. The fixed-order explanation remains separate from source provenance. No real personal data, account, model, or external source was used. P09-13 and P09-14 have since completed within their synthetic/provider-neutral boundaries. P09-15 permission review and disconnect controls is complete as a provider-neutral preview; P09-16 expired-token behavior is complete as a synthetic preview; P09-17 missing and malformed calendar data is complete for synthetic calendar responses; P09-18 external action outcome records is complete as a provider-neutral schema and synthetic validation; P09-C01 and P09-C02 are complete. P09-C03 privacy impact review is complete. P09-C04 security review is complete. P09-C05 measurable acceptance checks is next. Personal-content use remains NO-GO.
