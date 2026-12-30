# Phase 9 synthetic local task read/write workflow

**Task** P09-07
**Status** Complete as a fixed-fixture workflow preview
**Phase** Personal productivity

## What is implemented

The browser app has a **Task demo** view. It reads three fixed sample task records from the local API and lets the user mark one complete or active. The UI labels the records as synthetic examples and tells users to keep personal task information out of the preview. The workflow has no text-entry form and offers no title editing, notes, deletion, reminders, notifications, or external-service operations.

The API exposes authenticated `GET /api/v1/tasks/demo` and `PATCH /api/v1/tasks/demo/{task_id}/status` routes. The write accepts only a status and expected revision. Request fields are closed to additional content. The API returns 404 for an unknown sample ID and 409 when the expected revision is stale. A browser-origin allowlist and current short-lived local session are required for write requests.

Each temporary session has its own in-memory copy of the fixed fixture set. Revoking the session discards its sample changes. Restarting the API also resets all sample changes. It remains a workflow preview, separate from a persistent personal task store or a multi-user authorization system.

## Deliberate boundaries and open gates

- The view and API accept only the fixed sample records and status choices.
- The task preview has no durable database schema or migration.
- Task creation, custom title or note editing, deletion, bulk action, reminders, notifications, backup, restore, export, sync, and cross-device behavior remain outside this preview.
- Revision checks detect stale writes in the synthetic store. P09-11 has documented the proposed idempotency behavior, while P09-C07 remains responsible for validating failure and recovery behavior. Durable idempotency, ambiguous-write recovery, and exactly-once claims remain out of scope.
- Encryption, protected key handling, task retention, delete and restore policy, backup inclusion, host protection, and real offline behavior remain unverified. Personal-content use remains NO-GO.

## Verification

The API tests cover unauthenticated denial, fixed-fixture reads, status transitions, per-session isolation, stale revisions, unknown IDs, rejection of extra free-text fields, and sample cleanup on session revocation. The full API suite passed 218 tests. Ruff passed. Frontend TypeScript checking and ESLint passed. The two repository-wide Pyright findings in `schemas/responses.py` and `tests/test_config.py` were corrected in a verification follow-up, and the full repository Pyright check now reports zero errors. The focused response-metrics and settings tests passed (49 tests total), as did Ruff on the changed files. Node 26.15.1 is installed and the web typecheck and ESLint both pass under that required runtime. The targeted task-demo browser test passed in installed desktop Chrome, but Playwright did not exit cleanly after the test during runner teardown. The configured bundled Chromium binary is missing, and the broader browser suite still lacks a confirmed final result. No live personal data, external service, backup, or offline scenario was used.

## Next task

P09-08 is next for reminder creation and confirmation. Keep the same synthetic-only boundary until real-content storage, security, retention, backup, and recovery gates are resolved.
