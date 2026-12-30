# Phase 9 P09-09 synthetic daily planning preview

**Task** P09-09
**Status** Complete as a read-only fixed-fixture preview
**Phase** Personal productivity

## What is implemented

The browser app has a **Plan demo** view backed by authenticated `GET /api/v1/planning/demo/daily`. It reads the current session's fixed sample tasks and confirmed sample reminders, then returns a proposal. Each item includes a source label, record reference, and source revision, which the browser displays beside it. Active tasks appear in a documented fixed sequence: review the sample project outline, check the sample calendar draft, then organize the sample notes. Completed sample tasks are left out and counted separately. No personal priority, deadline, working-hours limit, or due time is inferred.

Confirmed sample reminders appear in a separate reference list. Their relative delay labels are displayed as originally selected. The planner does not calculate a clock time or remaining time. The proposal includes `changes_applied: false`, and refreshing it is another read-only request.

## Deliberate boundaries and open gates

- The planner uses only fixed per-session synthetic tasks and reminders from the task and reminder demos.
- Task and reminder labels identify the exact synthetic source collection. Record references and revisions are shown with each item. These labels do not imply a connected account, external source, timestamp, or durable revision history.
- It does not call an AI model, create or update a task, alter a reminder, invoke an external service, or schedule a notification.
- The fixed order is a demonstration rule, not an intelligent prioritization or calendar-aware schedule.
- Relative reminder labels are references. Timer behavior and notification delivery are not implemented.
- Personal task/reminder storage, encryption and key protection, retention, backup and recovery, time zones, recurrence, and real offline behavior remain unresolved release requirements.
- Personal-content use remains NO-GO.

## Verification

The full API suite passed 226 tests. Ruff and full repository Pyright passed. Web typecheck and ESLint passed under Node 26.15.1. The focused Chrome desktop Playwright test passed and exited cleanly when the local development server was allowed to bind to loopback. The browser test uses mocked synthetic fixtures. No personal data or external service was used.

## Completion record

P09-09 is complete as a read-only synthetic daily planning preview. P09-10 and P09-11 have since completed as design proposals. P09-12 added source labels, record references, and revisions to the synthetic task and reminder items. P09-13 has since completed as a synthetic calendar preview without a provider connection. P09-14 external connection status and reconnect behavior is next in sequence. The personal-content release gate remains NO-GO.
