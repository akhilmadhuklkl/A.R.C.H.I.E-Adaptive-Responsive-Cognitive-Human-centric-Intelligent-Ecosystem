# Phase 9 P09-17 missing and malformed calendar data

**Task** P09-17 · **Status** Complete for synthetic calendar response validation · **Phase** Personal productivity

## Purpose and boundary

The calendar preview consumes a local API response that must be validated before any event is rendered. The current endpoint supplies fixed synthetic events only. No live provider, account, or personal calendar is used by this task.

## Response validation

The browser checks the response envelope, exact synthetic-mode labels, read-only marker, time-zone identifier, and event-list bound. Each event must have a unique bounded identifier, a non-empty bounded title, valid UTC start and end instants, a positive source revision, and the expected time-zone identifier. The end instant must be later than the start instant.

Missing required fields or malformed event records cause the whole response to be rejected before it reaches the event list. The screen shows a generic local-sample error without copying provider or event payload data into the error. A valid empty event list is treated as an empty state rather than malformed data. If a refresh later fails, the existing last valid sample remains unchanged and the UI reports that the latest sample could not be loaded.

## Test scenarios

| Fixture                           | Expected behavior                                                 |
| --------------------------------- | ----------------------------------------------------------------- |
| Missing `events` list             | Reject the response and show the generic sample-load error.       |
| Event with malformed UTC instant  | Reject the response and render none of the invalid event details. |
| Valid empty `events` list         | Show the no-sample-events state without an error.                 |
| Existing valid synthetic calendar | Continue to show its attributed events as read-only.              |

The first three cases are covered in the browser with intercepted synthetic local responses. These tests do not contact an external service.

## Acceptance and completion record

- Missing or malformed calendar data is rejected before rendering.
- Valid empty data is distinguishable from invalid data.
- Error messages do not echo raw event payloads.
- A failed refresh does not replace the last valid view with partial or malformed records.
- No calendar provider, account, token, or personal content is accessed.

P09-17 is complete for the synthetic calendar preview. Missing and malformed responses are rejected, while a valid empty list gets a safe empty state. Existing valid data remains unchanged if a refresh fails. No live provider integration or personal data was involved. P09-18 external action outcome and failure records is next. Personal-content use remains NO-GO.
