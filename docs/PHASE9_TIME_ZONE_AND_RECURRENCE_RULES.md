# Phase 9 P09-10 time-zone and recurrence rules

**Task** P09-10 · **Status** Complete as a design proposal · **Design date** 2026-12-30 · **Phase** Personal productivity

## Purpose and boundary

This record defines how a future local task and reminder workflow should represent calendar dates, one-time reminder instants, time zones, recurring reminder rules, and daylight-saving transitions. It applies to A.R.C.H.I.E.-managed local items. It does not authorize a calendar account, an external service, real personal-content use, notification permission, or product release. The P09-07 through P09-09 demos remain fixed-fixture previews. The current reminder demo does not calculate dates, run timers, or deliver notifications.

The rules below are proposed implementation requirements. They should be reviewed with the owner before persistent task/reminder data or notification delivery is enabled. Until the relevant storage, key protection, backup/recovery, notification, and online/offline gates pass, recurring reminders remain design-only.

## Time representation

| User intent                                                      | Canonical representation                                                                                                                    | Required behavior                                                                                                                                                                                                           |
| ---------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Date-only task due date                                          | Calendar date (`YYYY-MM-DD`) with no UTC offset                                                                                             | Keep the selected calendar date unchanged across time zones. Do not turn a date-only value into midnight UTC.                                                                                                               |
| One-time reminder at a specific instant                          | UTC instant plus the original IANA time-zone identifier and the user-entered local date/time                                                | Show the local date, time, zone, and resolved UTC offset in the confirmation preview. A write is rejected if the date/time cannot be resolved unambiguously.                                                                |
| Repeating reminder intended to stay at the same local clock time | Local wall-clock time, IANA time-zone identifier, recurrence rule, start date, and an explicit end condition or explicit “no end” selection | Calculate each future occurrence using the named zone’s current rules. Do not model “every day at 9 AM” as repeated additions of 24 UTC hours.                                                                              |
| Time with no zone supplied                                       | Unresolved local time                                                                                                                       | Ask the owner to select/confirm a time zone before creating or changing a reminder. The machine’s current zone may be offered as a suggestion only after it is read and displayed, and it must be confirmed before a write. |

Use a validated IANA zone identifier such as `America/New_York` in the data contract. Do not use an abbreviation such as `EST` as the durable zone identity because abbreviations do not uniquely identify the location’s changing rules. Keep UTC for resolved one-time instants and generated occurrences, while preserving the local wall time and zone identity for recurring intent. Date-only due dates remain date-only values.

## Recurrence scope and input

The first production recurrence implementation should support a deliberately small, structured rule set: daily, weekly on explicitly selected weekdays, monthly on an explicitly selected day or the last day of the month, and yearly on an explicitly selected month/day. An interval must be a positive integer. A rule must have an explicit finite end date, a positive occurrence count, or an owner-confirmed unlimited end. Unsupported natural-language patterns, invalid dates, zero/negative intervals, and conflicting rule fields are rejected with a clear explanation. The implementation should not accept arbitrary recurrence strings from the browser as trusted instructions.

For monthly dates that do not exist in a month, require the owner to choose **skip that month** or **use the last valid day of that month** when creating the rule. Do not silently clamp or move an occurrence. The recurrence’s end date is interpreted in its named local time zone, and the final occurrence is included only if it is on or before the selected end date. A count includes the initial occurrence.

## Daylight-saving gaps and repeated times

Some zones move clocks forward past a local time or move clocks backward so a local time occurs twice. The time-zone database is periodically updated when governments change civil-time rules, so offsets cannot safely be hard-coded for future recurrence dates.

- For a one-time local time that does not exist or occurs twice, show the conflict and ask the owner to choose a valid time or select which repeated occurrence they mean. Do not silently shift it.
- For a recurring rule, require an explicit gap policy and repeated-time policy at rule creation. Supported choices should be **skip the nonexistent occurrence** or **move it forward by the transition gap** for a gap, and **first occurrence** or **second occurrence** for a repeated time.
- Show the selected transition policies in the confirmation preview and in later reminder details. Editing a recurrence’s zone, time, or transition policies requires a preview of the changed future occurrences and an explicit save action.
- Preserve historical delivered/cancelled occurrence records. Recompute only future occurrence instants when updated time-zone data becomes available. If an update changes upcoming instants, surface the affected occurrences for owner review before changing notification schedules.

Do not silently reinterpret an existing rule when the computer’s display time zone changes. The rule remains bound to its saved IANA zone until the owner edits it. The interface may display a secondary “shown in this device’s time” value, clearly labeled as a display conversion.

## Storage, missed occurrences, and offline limits

When implementation is authorized, persist the recurrence definition and its zone as the source of truth. Store a bounded set of upcoming resolved occurrence instants as derived scheduling data only if needed by the notification subsystem. Recompute derived future instants after a recurrence edit or time-zone database update. Do not create an unbounded row for every future occurrence.

If the local API or device is unavailable at an occurrence time, do not claim the notification was delivered. On resume, show the item as missed/overdue and offer the owner a clear next action. Do not send a burst of old notifications or silently advance a one-time reminder. For recurring reminders, preserve the next future occurrence under the saved rule and show the missed occurrence status separately. These are design expectations, not current tested behavior.

## Confirmation and safety

Before creating a one-time or recurring reminder, the preview should show the exact task or label, local date/time, IANA zone, UTC offset for the next occurrence, recurrence summary, end condition, selected month-end policy when relevant, and daylight-saving policies. For a recurring rule, show at least the next three resolved occurrences when those dates can be calculated. Require an explicit confirmation to create or change the rule. If any occurrence cannot be resolved, block save and ask for a choice.

Reading or planning never authorizes a reminder write. Model output cannot choose missing time-zone or recurrence details. Each edit uses the current record revision and is scoped to the authenticated local owner. Errors must not fall back to plaintext persistence, hosted services, or an alternate time-zone interpretation.

## Acceptance evidence

- Date-only task dates, one-time instants, and recurring local-time intent are represented separately.
- A durable IANA zone identifier is required for scheduled local times; missing or ambiguous input is clarified before a write.
- Daily, weekly, monthly, and yearly recurrence rules have explicit bounds and edge behavior.
- Month-end, daylight-saving gap/fold, device-zone changes, and time-zone database updates have explicit policies.
- Missed occurrences and unavailable local runtime behavior are stated without claiming delivery.
- The document identifies persistence, encryption/key protection, recovery, notification, and real offline testing as implementation prerequisites.
- No code, real task/reminder content, account, permission, notification, or external service was used.

## References

- [IANA Time Zone Database](https://www.iana.org/time-zones) for the periodically updated civil-time rules used to map local times to UTC.
- [RFC 5545, Internet Calendaring and Scheduling Core Object Specification](https://www.rfc-editor.org/rfc/rfc5545.html) for date/date-time representations and recurrence-rule terminology. A.R.C.H.I.E.’s proposed confirmation and ambiguity rules are application safety requirements, not a claim of full RFC 5545 interoperability.

## Completion record

P09-10 is complete as a design proposal. No recurrence implementation, persistent data, timer, notification, account connection, or live/offline test was performed. P09-11 through P09-14 have since completed within their documented synthetic/provider-neutral boundaries. P09-15 permission review and disconnect controls is complete as a provider-neutral preview; P09-16 expired-token behavior is complete as a synthetic preview; P09-17 missing and malformed calendar data is complete for synthetic calendar responses; P09-18 external action outcome records is complete as a provider-neutral schema and synthetic validation; P09-C01 and P09-C02 are complete. P09-C03 privacy impact review is complete. P09-C04 security review is complete. P09-C05 measurable acceptance checks is next. Personal-content use remains NO-GO.
