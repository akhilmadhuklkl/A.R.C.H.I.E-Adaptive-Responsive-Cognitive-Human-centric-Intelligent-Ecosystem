# Phase 10 P10-12 schedule and time-zone edge-case preview

## Outcome

P10-12 adds a synthetic browser preview for three schedule edge cases: an occurrence missed while the app is unavailable, a local time that does not exist during a daylight-saving clock-forward change, and a local time that occurs twice during a clock-back change. The examples preserve an IANA time-zone name and display explicit handling choices.

## Example rules

| Scenario           | Synthetic local time                   | Handling shown                                                                                                           |
| ------------------ | -------------------------------------- | ------------------------------------------------------------------------------------------------------------------------ |
| Missed occurrence  | 2030-04-08 09:00 in `America/New_York` | Mark the old occurrence missed, do not catch up, and calculate the next future occurrence from the saved local schedule. |
| Clock-forward gap  | 2025-03-09 02:30 in `America/New_York` | Ask for `skip` or `shift_forward_by_gap`. The example shift moves the wall time to 03:30.                                |
| Clock-back overlap | 2025-11-02 01:30 in `America/New_York` | Ask for the first 01:30 occurrence at UTC−04:00 or the second at UTC−05:00.                                              |

The examples are fixed illustrative strings. The app does not resolve time zones or calculate UTC instants. A real schedule must use a maintained time-zone database, retain local wall-time intent and the IANA zone, require an explicit gap/overlap choice, and recalculate future instants when time-zone rules change.

## Missed-run behavior

When the scheduler resumes after an outage, it should record the old occurrence as missed and compute the next future occurrence from the saved recurrence and named zone. It should not replay missed external actions or produce a burst of catch-up work. The existing Phase 10 execution-limit proposal also says not to catch up automatically, but neither preview is an active scheduler policy.

## Current application boundary

Scenario buttons only change local browser state. No scheduler, background worker, time-zone calculation, persistence, notification, provider, or external action is present. Choices are displayed for discussion and are not saved as owner decisions. P10-C02 and the product reliability, privacy, security, recovery, and offline gates remain open.

## Verification

Unit tests check that all three scenarios include the expected IANA zone and explicit daylight-saving alternatives. Browser tests switch among the fixed examples and verify missed-run, gap, and overlap wording without provider requests. The tracker records the full local suite.

## Follow-on

P10-13 is complete as a content-minimizing failure-notice preview. P10-14 is complete as a static event-data security preview. P10-15 is next in numerical order. This preview does not authorize personal-content use, live schedules, notifications, connected accounts, or external actions.
