# Phase 9 read and write action boundaries

**Task:** P09-05  
**Status:** Complete as a local task/reminder authorization design  
**Design date:** 2026-12-29  
**Phase:** Personal productivity

## Purpose and current boundary

This record separates information retrieval, planning, and state changes for the owner-approved A.R.C.H.I.E.-managed local task/reminder target. The definitions are design only. No task or reminder store, notification, integration, account connection, external action, or personal-data operation was implemented or tested. Existing personal-content release conditions remain in force.

## Capability categories

| Category | Permitted operation examples | Effect |
| --- | --- | --- |
| `task.read` | List, search, filter, and view task fields already present in the local A.R.C.H.I.E. task source. | No stored state changes.
| `reminder.read` | List or view reminders and their scheduled state. | No stored state changes.
| `plan.prepare` | Draft a daily plan, order supplied tasks, or point out potential timing conflicts. | Return a proposal only. It does not create, update, complete, or delete a task or reminder.
| `task.create` | Add one named task with explicitly supplied fields. | Creates local state.
| `task.update` | Change specified fields on one task. | Changes local state.
| `task.complete` / `task.reopen` | Mark one task complete or active. | Changes local state.
| `task.delete` | Remove one specified task. | Destructive local state change.
| `reminder.create` / `reminder.update` | Add or change one reminder with a clear date/time and action. | Changes local state and may schedule a notification.
| `reminder.snooze` / `reminder.cancel` | Change or cancel one named reminder. | Changes local state and notification schedule.
| `notification.preference.update` | Change local notification preferences. | Changes delivery preferences. OS/browser notification permission remains separately controlled by the platform.
| External service read/write | Read or change data in Google or another connected service. | Separate named integration capability and explicit consent. This is not included in the local task/reminder grants.

Reading never implies writing. Preparing a plan never applies it. Completing a task counts as a write. A connection or token never implies permission for every operation exposed by that service.

## User authorization rules

1. A direct, unambiguous user command can authorize one reversible local create, update, completion, reopen, or reminder change. A.R.C.H.I.E. should state what it changed and offer an undo path where the later implementation supports it.
2. If the target, task fields, date, time, time zone, recurrence, or reminder action is ambiguous, ask a focused clarification before writing. Never infer a specific due time from a date-only request.
3. Before deleting a task, deleting multiple records, applying a bulk change, or changing multiple reminders, show the exact target set and effect and require an explicit confirmation. Do not reuse an approval for a different target or changed payload.
4. Request operating-system or browser notification permission only when the user enables a notification-dependent feature. Explain that platform permission separately from A.R.C.H.I.E.'s local reminder record.
5. Model output, agent proposals, scheduled planning, or a previous read grant cannot authorize a write. Trusted application code must validate the active user request, target, fields, capability, and current state immediately before mutation.
6. Any future external write requires its own service, operation, target, scope, and payload preview and explicit approval. Current P09-02 authorizes no Google account, calendar write, or remote task operation.
7. A missing, expired, ambiguous, or revoked capability denies the operation. Do not queue an external write for later execution while offline.

## Capability enforcement and audit boundary

Use separate allow-listed route/service methods for reads and writes. Validate identifier ownership, field bounds, due-date/time-zone representation, and operation-specific permissions on the server. The model can return a proposal but cannot provide credentials, access a database directly, set permission flags, or invoke arbitrary network calls.

For operation metadata, record the capability name, outcome, and a non-content operation identifier only where a retention and privacy design permits it. Do not log task titles, reminder text, OAuth tokens, or full request/response bodies in routine diagnostics. P09-07 and P09-C07 should define and test duplicate prevention and ambiguous write recovery before implementation claims.

## Phase 9 sequencing correction

The approved P09-01 order is local tasks/reminders first, daily planning second, and read-only calendar third. To keep subsequent tracker tasks aligned, the proposed implementation order is now: P09-06 local task/reminder data and offline design, P09-07 local task read/write workflow, P09-08 reminder workflow and confirmation, P09-09 daily planning from local items, P09-10 time-zone/recurrence rules, P09-11 duplicate/conflict handling, P09-12 source attribution, and P09-13 read-only calendar if separately approved. P09-14 through P09-18 retain connection-state and external-integration checks for that later calendar work. No task after P09-05 is marked complete by this plan alignment.

## Acceptance evidence

- Read, prepare, and write capabilities are distinct.
- Task, reminder, notification-preference, and external-service operations are named separately.
- Destructive, bulk, ambiguous, and external changes have explicit preview/confirmation rules.
- A model or agent proposal cannot grant or execute authority.
- The remaining task order matches the approved productivity priorities.
- No application code, personal data, account, notification, or external service was used.

## Completion record

P09-05 is complete as an authorization and planning design. The tracker remains the source of task status and dependencies. P09-06 is next.
