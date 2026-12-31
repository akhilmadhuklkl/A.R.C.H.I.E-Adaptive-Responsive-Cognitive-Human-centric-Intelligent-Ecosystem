# Phase 10 scheduled workflow schema

**Task:** P10-03  
**Status:** Complete as a provider-neutral design proposal  
**Phase:** Automation engine

## Purpose and boundary

This schema describes what a future scheduled workflow needs to remember so A.R.C.H.I.E. can understand the schedule a user selected. It covers the workflow identity and version, the chosen local time and time zone, a structured recurrence rule, explicit daylight-saving choices, and what to do when the application is unavailable at a scheduled occurrence.

This is a data-design proposal only. There is no scheduled workflow store, timer, notification delivery, or automation executor in this task. No real personal data, external account, provider, or action was used. The proposal follows the time-zone and recurrence design recorded in P09-10 while keeping production implementation behind the existing privacy, storage, recovery, and offline gates.

## Definition fields

| Field                                           | Required content                                                      | Validation or meaning                                                                                                                             |
| ----------------------------------------------- | --------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| `workflow_id`                                   | Opaque stable identifier                                              | Created by a future trusted API. It is not a permission or secret.                                                                                |
| `version`                                       | Positive integer revision                                             | Increases when the definition changes. A stale update must be rejected and reviewed.                                                              |
| `status`                                        | `draft`, `paused`, `enabled`, or `retired`                            | `enabled` is a future state only. The current application does not execute schedules.                                                             |
| `display_name`                                  | User-visible short label                                              | Bounded length. Avoid including sensitive personal details in logs.                                                                               |
| `trigger.type`                                  | `schedule`                                                            | This task describes scheduled triggers. Manual and event triggers have their own workflow path.                                                   |
| `schedule.kind`                                 | `once` or `recurring`                                                 | The fields valid below depend on this value.                                                                                                      |
| `schedule.time_zone`                            | Valid IANA time-zone identifier                                       | Required for both kinds. A machine offset or abbreviation such as `EST` is insufficient as durable identity.                                      |
| `schedule.local_date` and `schedule.local_time` | User-selected calendar date and wall-clock time                       | Required for a one-time schedule and for the first occurrence of a recurrence.                                                                    |
| `schedule.recurrence`                           | Structured recurrence object                                          | Required only for `recurring`. No arbitrary natural-language or unvalidated recurrence string.                                                    |
| `schedule.end`                                  | Explicit end condition                                                | Exactly one finite end date, positive occurrence count, or explicitly confirmed no-end choice. An occurrence count includes the first occurrence. |
| `schedule.dst_gap_policy`                       | `skip` or `shift_forward_by_gap`                                      | Required for recurring schedules when local time does not exist during a clock-forward transition.                                                |
| `schedule.dst_overlap_policy`                   | `first_occurrence` or `second_occurrence`                             | Required for recurring schedules when local time occurs twice during a clock-back transition.                                                     |
| `schedule.invalid_month_day_policy`             | `skip_month` or `use_last_valid_day`                                  | Required only when a monthly recurrence selects a day that is absent in a month.                                                                  |
| `schedule.missed_occurrence_policy`             | `mark_missed_no_catch_up`                                             | Proposed default. A late restart must not create a burst of old notifications or run a missed external action.                                    |
| `schedule.next_occurrence_utc`                  | Optional derived instant                                              | Cache only. Recalculate from the local intent, IANA zone, recurrence, and current time-zone rules. It is not the source of truth.                 |
| `conditions`                                    | Versioned list of P10-02 condition references                         | A condition may restrict the workflow. It cannot expand permissions or action scope.                                                              |
| `action_ref`                                    | Reference to one P10-01 category and an allowlisted action definition | The scheduled trigger cannot change the effect, destination, or approval requirement.                                                             |

The eventual security model must provide owner scoping through the trusted API. This design does not select an authentication system, database, encryption method, or provider.

## Supported recurrence shape

The proposed first recurrence set is deliberately structured and matches the P09-10 design:

- `daily` with a positive integer interval
- `weekly` with a positive integer interval and one or more explicitly selected weekdays
- `monthly` with a positive integer interval and either a specific day or the last day
- `yearly` with a positive integer interval and an explicit month/day

Unsupported frequency shapes, zero or negative intervals, contradictory fields, invalid dates, and unknown time-zone identifiers must be rejected with a clear explanation. Do not silently normalize a requested schedule into a different one.

For an annual February 29 schedule, define an explicit non-leap-year policy before implementation. Do not silently skip it or move it to a different date.

## Synthetic example

This example is a schema illustration only. It is not a real reminder and will not run.

```json
{
  "workflow_id": "example-workflow-id",
  "version": 1,
  "status": "draft",
  "display_name": "Example weekday review",
  "trigger": {
    "type": "schedule"
  },
  "schedule": {
    "kind": "recurring",
    "time_zone": "America/Toronto",
    "local_date": "2030-01-07",
    "local_time": "09:00",
    "recurrence": {
      "frequency": "weekly",
      "interval": 1,
      "weekdays": ["MO", "WE", "FR"]
    },
    "end": {
      "type": "count",
      "count": 12
    },
    "dst_gap_policy": "skip",
    "dst_overlap_policy": "first_occurrence",
    "missed_occurrence_policy": "mark_missed_no_catch_up",
    "next_occurrence_utc": null
  },
  "conditions": [],
  "action_ref": "synthetic-preview-only"
}
```

## Time, daylight-saving, and recurrence rules

- Keep a date-only value as a calendar date without converting it to midnight UTC.
- For a one-time local date and time, resolve and show the UTC instant, the original local intent, the selected IANA zone, and the resulting offset in the preview. Ask for a choice when the local time does not exist or occurs twice.
- For recurring intent, preserve local wall time and the named zone. Calculate each occurrence using current time-zone database rules instead of repeatedly adding a fixed UTC duration.
- Require explicit daylight-saving gap and overlap policies when creating a recurrence. Show these policies in the preview and later workflow details.
- Require a monthly missing-day choice. Do not silently skip or clamp a day without the selected policy.
- Treat any derived upcoming UTC instant as a cache. Recompute future instants after rule edits or time-zone database changes. If the changed rules materially move future occurrences, surface the proposed changes for owner review before an eventual scheduler is altered.
- On resume after an unavailable period, record the missed occurrence separately and calculate the next valid future occurrence from the saved rule. Do not replay old runs automatically.

## Validation and lifecycle

1. Validate the full shape, enums, date/time values, recurrence fields, and IANA zone at a trusted API boundary.
2. Reject missing or conflicting time-zone choices. Do not silently use the host device zone.
3. Require an explicit end choice and the recurrence-specific policies before a recurring definition can be saved in a future implementation.
4. Tie any user confirmation to the exact version, action reference, schedule, time zone, and recurrence preview. A material edit requires a fresh review.
5. A paused, retired, revoked, or stale-version definition must not start evaluation.
6. Keep execution history and content-minimizing audit records separate from the schedule definition. P10-05 defines event records in `PHASE10_EXECUTION_HISTORY_AND_AUDIT_EVENTS.md`, and P10-11 will define duplicate/run identity behavior.
7. If a future schedule run times out, is cancelled, or loses its response, record an unknown outcome until reconciled. Do not treat uncertainty as permission to retry a side effect.

## Open design choices

P10-C02 still owns product decisions such as whether any workflow may use a standing authorization, which user-selected time-zone interface is required, how users inspect or remove schedule definitions, and how an annual February 29 recurrence behaves in non-leap years. P10-C05 will turn the workflow’s pass conditions into measurable criteria. P10-12 will further define missed schedules and time-zone behavior before any scheduler implementation.

The schema deliberately leaves database column types, storage encryption, authentication identifiers, scheduler technology, and notification delivery to later approved design and implementation tasks.

## Completion evidence

P10-03 is complete as a documented scheduled-workflow schema with a bounded recurrence shape, explicit time-zone and daylight-saving semantics, validation rules, safe missed-run behavior, and links to later work. No schedule was stored or executed. Formatting and repository whitespace checks passed.
