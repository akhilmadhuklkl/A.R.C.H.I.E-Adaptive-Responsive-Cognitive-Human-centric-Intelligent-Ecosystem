# Phase 9 productivity priorities

**Task:** P09-01  
**Status:** Complete as an owner-approved planning decision  
**Owner decision:** 2026-12-29  
**Phase:** Personal productivity

## Approved priority order

The project owner approved this order for Phase 9 productivity planning.

1. **Tasks and reminders first.** Establish the initial task workflow and reminder experience. Define explicit confirmation for changes that create, edit, complete, or remove a task or reminder. The concrete service or storage target is not selected by this task.
2. **Daily planning second.** Use approved task and reminder information to prepare a clear daily plan, explain assumptions, and identify timing conflicts. Any future calendar-derived information must be separately authorized and attributed to its source.
3. **Read-only calendar support third.** Start with viewing or summarizing calendar information. Calendar writes are outside this approved order and require a separate decision and permission design.

## Rationale and boundaries

This order puts the task and reminder workflows ahead of calendar access, then adds planning over those workflows before introducing calendar reads. It is a priority decision only. It does not select Google Calendar or another service, an API, a local storage design, an account, an OAuth scope, a notification channel, or a write-action policy. Those choices remain for the relevant later Phase 9 tasks.

The approved order does not lift the existing personal-content NO-GO gate. No account was connected, no live service was contacted, and no real personal task, reminder, or calendar information was read or stored. Implementation and testing with personal content remain gated by the existing privacy, host-protection, recovery, security, and offline requirements. Synthetic examples may be used for planning and tests. Online/offline behavior must be specified and tested per capability before parity is claimed.

## Acceptance evidence

- The project owner selected the priority order above.
- The order distinguishes task/reminder workflows, daily planning, and read-only calendar support.
- Service, storage, account, API, and permission details remain unselected for follow-up tasks.
- No personal data or external service was used in this planning task.
- P09-02 is next in sequence and should select the first task or calendar integration target consistent with this priority order.

## Completion record

P09-01 is complete as an owner-approved prioritization decision. P09-02 remains backlog. This record does not authorize external account access, personal-content processing, paid services, or calendar/task write actions.
