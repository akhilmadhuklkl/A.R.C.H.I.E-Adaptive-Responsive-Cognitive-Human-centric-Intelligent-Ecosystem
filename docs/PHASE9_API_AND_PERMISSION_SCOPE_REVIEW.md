# Phase 9 API and permission scope review

**Task:** P09-03  
**Status:** Complete as an official-documentation review  
**Review date:** 2026-12-29  
**Phase:** Personal productivity

## Current target

P09-02 selected A.R.C.H.I.E.-managed local tasks and reminders as the first productivity target. That target has no external service API and requires no Google OAuth scope. The local implementation still needs its own reviewed storage, notification, offline, privacy, recovery, and security design. No local personal content was created or processed in this review.

## Future Google Calendar read candidate

The approved Phase 9 order places read-only calendar support after tasks/reminders and daily planning. If a later owner-approved workflow reads event details, `https://www.googleapis.com/auth/calendar.events.readonly` is the candidate narrow scope for event reads. It does not grant event write permission. If the product must show a list of calendars, `https://www.googleapis.com/auth/calendar.calendarlist.readonly` may also be needed. A workflow that needs only availability could instead evaluate a free/busy scope, but that would not provide event details for a daily agenda. The final scope set depends on the selected workflow and must be checked against the exact API methods before OAuth implementation.

## Deferred Google Tasks candidate

Google Tasks remains deferred as an external account integration. If the owner later selects it, `https://www.googleapis.com/auth/tasks.readonly` is the candidate for viewing tasks, while `https://www.googleapis.com/auth/tasks` permits creating, editing, organizing, and deleting tasks. The full scope is broader and should not be requested for a read-only workflow. The Tasks API's `due` field stores only a date and discards time, so timed reminder behavior would need a separate A.R.C.H.I.E. design.

## Verification and security implications

Google's official scope guidance says public applications requesting scopes that access user data must complete its verification process. OAuth consent, redirect handling, token storage, refresh, revocation, least privilege, and user-visible connection state remain future design work. No Google Cloud project, OAuth client, credential, consent screen, account, or token was created or used.

## Acceptance evidence

- The current local task/reminder target is documented as requiring no external API or OAuth scope.
- Future calendar event reading and optional calendar-list display have separate candidate scopes.
- Google Tasks has separate read-only and full task-management scopes and remains deferred.
- The exact scope set remains contingent on a selected workflow and API-method review.
- No service, account, credential, token, or personal content was accessed.
- P09-04 is next and can design future OAuth connection and revocation behavior without configuring a live client.

## Official references reviewed

- [Google Calendar API authorization scopes](https://developers.google.com/workspace/calendar/api/auth)
- [Google Calendar events.list authorization](https://developers.google.com/workspace/calendar/api/v3/reference/events/list)
- [Google Tasks API authorization scopes](https://developers.google.com/workspace/tasks/auth)
- [Google Tasks API task resource](https://developers.google.com/workspace/tasks/reference/rest/v1/tasks)
