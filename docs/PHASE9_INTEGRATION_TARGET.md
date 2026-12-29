# Phase 9 first integration target

**Task:** P09-02  
**Status:** Complete as an owner-approved scope decision  
**Owner decision:** 2026-12-29  
**Phase:** Personal productivity

## Decision

The project owner selected A.R.C.H.I.E.-managed local tasks and reminders as the first productivity target. Connecting a Google account or another external task/calendar service is deferred. The approved Phase 9 order remains tasks and reminders first, daily planning second, and read-only calendar support third.

## What this decision means

The initial task/reminder experience should be designed around A.R.C.H.I.E. managing its own task and reminder records in the desktop browser app. It should be designed with offline use in mind. This decision does not yet choose a database, encryption or backup implementation, sync behavior, notification delivery mechanism, reminder scheduling rules, or retention policy. Those details require their own design and verification. Offline operation is a product requirement, not a verified capability at this point.

Google Tasks remains a possible later integration. Its official API provides separate read-only and full task-management OAuth scopes. Google documents that the task `due` field keeps date information and discards the time portion. A.R.C.H.I.E. would therefore need its own reminder-time behavior if that API were selected later. Google also says public applications using scopes that access user data must complete verification. These are reasons to defer account connection until the relevant API and permission review, not evidence that a Google account has been accessed.

## Safety and release boundary

No Google or other external account was connected, no service was contacted, and no personal task or reminder data was read or stored. The Phase 7 personal-content NO-GO gate remains in force. Future implementation and integration tests must use synthetic examples until the relevant host protection, privacy, recovery, security, and offline gates are cleared. This decision does not authorize external writes, paid use, or account access.

## Acceptance evidence

- The owner selected A.R.C.H.I.E.-managed local tasks and reminders as the first productivity target.
- External Google or other accounts are deferred.
- The next priorities remain daily planning and then read-only calendar support.
- No account, live service, or personal content was used.
- P09-03 is next and should review relevant future-service APIs and permission scopes without connecting an account.

## Official references reviewed

- [Google Tasks API authorization scopes](https://developers.google.com/workspace/tasks/auth)
- [Google Tasks API task resource](https://developers.google.com/workspace/tasks/reference/rest/v1/tasks)
- [Google Workspace developer release notes](https://developers.google.com/workspace/release-notes.html)
