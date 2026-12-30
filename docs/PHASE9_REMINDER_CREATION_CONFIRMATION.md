# Phase 9 P09-08 synthetic reminder creation and confirmation

**Task** P09-08
**Status** Complete as a fixed-fixture workflow preview
**Phase** Personal productivity

## What is implemented

The browser app has a separate **Reminder demo** view. A user can select one of three fixed sample tasks and one of three relative-delay options, review the exact reminder assembled by the API, and press a separate confirmation button. The options are about 15 minutes, one hour, or one day. The server accepts only those fixed identifiers and does not accept a reminder label, custom date, time, note, recurrence rule, or other free text.

The authenticated local API exposes `GET /api/v1/reminders/demo`, `POST /api/v1/reminders/demo/drafts`, and `POST /api/v1/reminders/demo/confirm`. Preparing a draft does not create a reminder. Confirmation creates one temporary sample record only after the user reviews and confirms its draft. The write is scoped to a short-lived local session and uses an expected revision. Unknown drafts return 404, stale revisions return 409, and a repeat confirmation returns 409 without creating a duplicate sample.

## Deliberate boundaries and open gates

- Drafts and confirmed sample records exist only in process memory, are isolated per session, and are discarded when the session is revoked or the API restarts.
- The relative-delay values are examples. This preview does not run a timer, create a browser or operating-system notification, or claim delivery.
- Time zones, calendar dates, recurrence, notification permission, notification delivery, and suspension behavior are not implemented.
- There is no persistent schema, encryption/key protection, retention, delete/restore process, backup, sync, or external-service access.
- Real personal task and reminder content remains NO-GO until the previously recorded privacy, security, storage, backup, retention, recovery, and offline gates are satisfied.
- P09-11 records the proposed duplicate and idempotency behavior. P09-C07 remains responsible for validating failure and recovery behavior. The current in-memory confirmation operation does not provide durable replay receipts or production recovery guarantees.

## Verification

The full API suite passed 223 tests. Ruff and full repository Pyright passed. Web typecheck and ESLint passed under Node 26.15.1. The focused Chrome desktop Playwright test for preview and confirmation passed. The Playwright process did not exit cleanly after reporting the pass during teardown, so its final process exit and broader browser-suite result remain unconfirmed. No personal content, account, notification permission, external service, or offline parity claim was used.

## Completion record

P09-08 is complete as a synthetic fixed-choice preview and explicit confirmation flow. P09-09, daily planning from local items, is next in sequence. The personal-content release gate remains NO-GO.
