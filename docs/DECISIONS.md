# Project decisions

This public register summarizes owner-approved direction and current boundaries. Detailed host and verification notes are kept in the local private worktree.

## Product direction

- A.R.C.H.I.E. is a personal assistant project intended to support online and offline workflows over time.
- The first client is a browser-based web application. Additional platforms are deferred until the desktop-browser experience is established.
- Agent orchestration is part of the planned architecture, with tools and external actions subject to separate permission and safety controls.
- Persistent personal memory and real personal-content use remain disabled until their privacy, security, retention, and recovery gates are cleared.

## Phase 9 productivity direction

- Build A.R.C.H.I.E.-managed tasks and reminders first, followed by daily planning and read-only calendar support.
- Keep external account connections out of the current synthetic previews. Review provider, workflow, and minimum permissions before any account connection.
- Show an honest disconnected state when no service is connected. Permission and disconnect guidance remains informational until a real provider integration is approved.
- Validate all calendar data before display. Reject missing or malformed records with a generic error and show an empty state for valid empty data.
- Treat only a definitive trusted provider response as evidence of credential expiry. Treat outages and timeouts as unknown status.

## Current release boundary

The project is not ready for personal-content use. No external account is connected, and external actions are not enabled. Synthetic task, reminder, planning, and calendar examples do not satisfy the separate release gates for security, privacy, recovery, or online/offline verification.

P09-17 is complete for synthetic calendar response validation. P09-18 is complete for a provider-neutral outcome schema and synthetic validation. P09-C01 through P09-C08 are complete within their documented boundaries. `PHASE9_COMPLETION_EVIDENCE_AND_LESSONS.md` records the final task outcomes, test evidence, lessons, and open follow-ups. All 26 planned Phase 9 tasks are complete, while personal-content use and live integrations remain NO-GO. Phase 10 has P10-C01 and P10-01 through P10-11 complete. P10-12 is next.

## Phase 10 automation planning boundary

- **Status:** P10-C01 and P10-01 through P10-14 are complete. P10-15 is next.
- **Decision:** Define allowed automation categories before trigger/action design. Keep event sources, approval thresholds, notification behavior, audit retention, and execution limits open for their planned decision and acceptance reviews.
- **Boundary:** The entry review authorizes planning and synthetic-only validation. It does not authorize personal-content use, connected accounts, paid services, notification delivery, or consequential external actions.
- **Evidence:** `PHASE10_SCOPE_AND_DEPENDENCY_REVIEW.md` records predecessor outputs, scope, open choices, and remaining release gates.

## P10-01 automation categories

- **Status:** Complete as a proposed category and control model.
- **Decision:** Separate informational, prepare-for-review, local low-impact, external read-only, consequential external, and high-impact/destructive automation by permitted effect and minimum control.
- **Boundary:** The model is a design proposal. Runtime automation, real personal-content use, provider access, notifications, and external actions remain disabled or unauthorized.
- **Evidence:** `PHASE10_AUTOMATION_CATEGORIES.md` records current dispositions, safeguards, and decisions reserved for P10-C02.
- **Next:** P10-02 triggers, conditions, and actions.

## P10-02 triggers, conditions, and actions

- **Status:** Complete as a provider-neutral design model.
- **Decision:** A trigger can start evaluation but cannot grant permissions. Conditions can restrict but never expand workflow scope. Each action must map to a defined category and explicit effect.
- **Boundary:** Only design and synthetic examples are in scope. No scheduler, event listener, provider connection, notification system, or action executor was added.
- **Evidence:** `PHASE10_TRIGGER_CONDITION_ACTION_MODEL.md` defines input trust, conditions, action classes, failure states, and related Phase 10 tasks.
- **Next:** P10-03 scheduled workflow schema.

## P10-03 scheduled workflow schema

- **Status:** Complete as a provider-neutral design proposal.
- **Decision:** Keep the schedule definition separate from execution history and derived occurrence timestamps. Require a named IANA time zone, bounded structured recurrence, explicit daylight-saving policies, and safe missed-run handling.
- **Boundary:** Design only. No recurring task/reminder data, personal schedule, scheduler, notification, or workflow execution was added.
- **Evidence:** `PHASE10_SCHEDULED_WORKFLOW_SCHEMA.md` records fields, validation, recurrence, time handling, open choices, and later dependencies.
- **Next:** P10-04 event-driven workflow schema.

## P10-04 event-driven workflow schema

- **Status:** Complete as a provider-neutral design proposal.
- **Decision:** Match only an approved source, exact event type, and supported schema version. Validate and minimize event data before conditions run. Event contents cannot grant permissions or select broader actions.
- **Boundary:** Synthetic design only. External sources remain deferred. No listener, webhook receiver, provider, personal event, or action executor was enabled.
- **Evidence:** `PHASE10_EVENT_DRIVEN_WORKFLOW_SCHEMA.md` defines workflow selectors, event envelope, trust boundaries, duplicate/order assumptions, and failure behavior.
- **Next:** P10-05 execution history and audit events.

## P10-05 execution history and audit events

- **Status:** Complete as a content-minimizing design proposal.
- **Decision:** Separate owner-facing workflow run history from security audit evidence. Use fixed event and field allowlists and keep content out of both records.
- **Boundary:** The 90-day ordinary and 180-day documented-investigation limits are an owner-approved policy for memory-access evidence. Applying them to workflow events is a proposal that P10-C02 must confirm. No store or retention behavior was implemented.
- **Evidence:** `PHASE10_EXECUTION_HISTORY_AND_AUDIT_EVENTS.md` records event families, fields, access and failure rules, and retention scope.
- **Next:** P10-06 user-visible automation inventory.

## P10-06 user-visible automation inventory

- **Status:** Complete as a synthetic, read-only browser preview.
- **Decision:** Make workflow fields and current status visible while reporting zero enabled workflows and unavailable execution history.
- **Boundary:** Three static examples are shown as samples or deferred. No workflow storage, execution control, provider request, notification, or external action was added.
- **Evidence:** `PHASE10_AUTOMATION_INVENTORY_PREVIEW.md` records the three passing unit tests and responsive browser verification for the preview boundary.
- **Follow-on:** P10-07 is complete as a temporary, synthetic pause/resume control preview.

## P10-07 pause and resume controls

- **Status:** Complete as a synthetic, temporary browser control preview.
- **Decision:** Demonstrate pause/resume state changes only for sample local workflows. Keep the calendar example without controls because no provider is connected.
- **Boundary:** Controls change only in-page preview state and reset on navigation or reload. They do not alter, save, or execute a workflow. Durable pause/resume behavior requires a future runtime implementation and separate review.
- **Evidence:** `PHASE10_PAUSE_RESUME_CONTROL_PREVIEW.md` and the browser test for simulation, reset, and provider isolation.
- **Follow-on:** P10-08 is complete as a fixture-only dry-run preview.

## P10-08 dry-run preview

- **Status:** Complete as a synthetic, fixture-only browser preview.
- **Decision:** Show assumed triggers and conditions and a proposed result for the two local sample workflows. Omit a dry-run control for the deferred provider example.
- **Boundary:** No live event, condition evaluation, state change, API request, provider request, notification, or action execution occurs. The preview uses only static fixture text.
- **Evidence:** `PHASE10_DRY_RUN_PREVIEW.md`, four unit tests, and the 36-test Chrome desktop/mobile browser suite.
- **Follow-on:** P10-09 is complete as a synthetic approval-gate preview.

## P10-09 consequential-action approval preview

- **Status:** Complete as a simulated, synthetic-only browser preview.
- **Decision:** Demonstrate action-specific approval or denial against one exact sample action and destination. Do not execute or persist the sample action or choice.
- **Boundary:** Real approval duration, standing authorization, permitted consequential actions, and external execution remain unresolved or disabled. P10-C02 owns the real approval policy choices.
- **Evidence:** `PHASE10_CONSEQUENTIAL_APPROVAL_PREVIEW.md`, six unit tests, and the 38-test Chrome desktop/mobile browser suite.
- **Next:** P10-10.

## P10-10 execution and retry limits

- **Status:** Complete as a documented candidate policy and synthetic, non-enforced preview.
- **Decision:** Propose a 60-second run limit, one concurrent run per workflow, at most three total attempts for allowlisted read-only work, and one attempt with no automatic retry for consequential actions. Mark missed scheduled runs without catch-up and stop for owner review after an ambiguous outcome.
- **Boundary:** These values are proposals and are not enforced by a runtime. Durable deduplication, outcome reconciliation, server-side deadline enforcement, and production reliability review remain required before real workflows.
- **Evidence:** `PHASE10_EXECUTION_RETRY_LIMITS_PREVIEW.md`, seven unit tests, and the 40-test Chrome desktop/mobile browser suite.
- **Next:** P10-11.

## P10-11 duplicate action prevention

- **Status:** Complete as a synthetic in-memory duplicate-key preview and future-service design note.
- **Decision:** Demonstrate first-key acceptance and duplicate-key suppression. A future service must use a durable owner-scoped unique claim and reconcile unknown external outcomes before any retry.
- **Boundary:** Browser memory resets on reload and cannot prevent real duplicate actions. Exactly-once or at-most-once execution is not claimed. No provider or external action is involved.
- **Evidence:** `PHASE10_DUPLICATE_ACTION_PREVENTION_PREVIEW.md`, nine unit tests, and the 42-test Chrome desktop/mobile browser suite.
- **Next:** P10-12.

## P10-12 missed schedules and time zones

- **Status:** Complete as a fixed-example browser preview grounded in the P10-03 schedule schema.
- **Decision:** Show a missed run as missed with no automatic catch-up. Show daylight-saving gaps and overlaps with explicit alternatives, and retain a named IANA zone with the original local wall time.
- **Boundary:** The examples are static strings, not time-zone calculations. No schedule, saved user choice, notification, provider, or external action exists.
- **Evidence:** `PHASE10_SCHEDULE_TIMEZONE_EDGE_CASES_PREVIEW.md`, ten unit tests, and the 44-test Chrome desktop/mobile browser suite.
- **Next:** P10-13.

## P10-13 failure notification behavior

- **Status:** Complete as a synthetic content-minimizing notice preview and candidate behavior proposal.
- **Decision:** Show a proposed in-app notice after a final confirmed failure or unknown outcome, not on each transient retry. Keep external channels and delivery guarantees undecided. Unknown outcomes must be reconciled before retry.
- **Boundary:** No notice is stored or delivered. Copy excludes action content, destinations, raw errors, and provider response details. No notification channel is owner-approved by this preview.
- **Evidence:** `PHASE10_FAILURE_NOTIFICATION_PREVIEW.md`, eleven unit tests, and the 46-test Chrome desktop/mobile browser suite.
- **Next:** P10-14.

## P10-14 prompt injection through event data

- **Status:** Complete as a static security-boundary illustration and design note.
- **Decision:** Treat event text as untrusted data. It cannot change instructions, permissions, tool access, or the approved action. Require trusted source validation, structured fields, server-side action policy, and adversarial tests before a real model/tool boundary is enabled.
- **Boundary:** The fixture is not a detector or security test. No event, model, tool, provider, personal content, or external action was used.
- **Evidence:** `PHASE10_PROMPT_INJECTION_EVENT_DATA_PREVIEW.md`, twelve unit tests, and the 48-test Chrome desktop/mobile browser suite.
- **Next:** P10-15.

## P09-18 external action outcome records

- **Status:** Complete as a provider-neutral schema and synthetic validation only.
- **Decision:** Keep outcome records content-minimizing and distinguish definitive failure from an unknown outcome. Timeouts must not be reported as success or definitive failure.
- **Boundary:** No external action, provider, account, persistence, or personal content was used.
- **Next:** P09-C01 scope and dependencies review.

## P09-C01 scope and dependency review

- **Status:** Complete as a scope and dependency review.
- **Decision:** Preserve the owner-approved local-first productivity order and browser-first initial client. Confirm P09-01 through P09-18 are complete within their documented boundaries.
- **Boundary:** Synthetic previews do not establish persistent personal-data handling, online/offline parity, provider access, or external-action readiness. The remaining release gates stay open.
- **Next:** P09-C02 decisions and open questions.

## P09-C02 decisions and open questions

- **Status:** Complete as a decision register update.
- **Decision:** Preserve existing owner-confirmed direction and make remaining product, data-lifecycle, provider, action, and release choices explicit with owners and close conditions.
- **Boundary:** No new owner approval, provider, paid use, storage policy, notification guarantee, or external action was introduced.
- **Evidence:** `PHASE9_DECISIONS_AND_OPEN_QUESTIONS.md` records closed decisions and unresolved items.
- **Next:** P09-C03 privacy impact review.

## P09-C03 privacy impact review

- **Status:** Complete as a source-and-document review.
- **Decision:** Keep the existing synthetic-only and local-first scope. Record the reviewed data flows, current safeguards, residual risks, and work required before personal-content use.
- **Boundary:** This review is not a production security test or legal determination. Personal-content use, live providers, and external actions remain NO-GO.
- **Evidence:** `PHASE9_PRIVACY_IMPACT_REVIEW.md`.
- **Next:** P09-C04 security review.

## P09-C04 security threat review

- **Status:** Complete as a source-and-document review.
- **Decision:** Preserve the synthetic-only boundary, record current controls and residual threats, and keep follow-up implementation separate from the review result.
- **Boundary:** No penetration test, live deployment assessment, account connection, or personal-content workflow was performed. Personal-content use, provider access, and external actions remain NO-GO.
- **Evidence:** `PHASE9_SECURITY_THREAT_REVIEW.md` records the expiry/revocation cleanup fix, automated evidence, and remaining periodic-sweep and pre-release follow-up.
- **Follow-on:** P09-C05 measurable acceptance checks is complete within its documented boundary.

## P09-C05 measurable acceptance checks

- **Decision:** Define observable pass conditions for synthetic task, reminder, planning, and calendar previews, and keep future personal-content and integration gates separate.
- **Evidence:** `PHASE9_ACCEPTANCE_CRITERIA.md` records 18 criteria, current evidence states, and follow-up conditions. Runtime-dependent and release checks remain unrun where stated.
- **Boundary:** This task does not authorize personal content, account connection, hosted processing, paid use, notifications, or external actions.
- **Follow-on:** P09-C06 implementation notes and references is complete within its documented boundary.

## P09-C06 implementation notes and references

- **Decision:** Map the current API, browser, database, session, and safety foundations to their source files and design references. Keep synthetic implementations separate from future durable or connected capabilities.
- **Evidence:** `PHASE9_IMPLEMENTATION_NOTES_AND_REFERENCES.md` records current behavior, limitations, and a guarded future implementation sequence.
- **Boundary:** Documentation only. No code, schema, dependency, provider, account, notification, personal data, or external action was added.
- **Next:** P09-C07 failure and recovery review.

## P09-C07 failure and recovery review

- **Decision:** Treat a cancelled browser response as an unknown outcome. The affected conversation is locked against another send and the draft remains available for an intentional retry in a new conversation.
- **Evidence:** `PHASE9_FAILURE_AND_RECOVERY_REVIEW.md` maps current failure and recovery behavior, source references, test evidence, and remaining gaps. API tests passed 242 cases. All 30 Chrome desktop and mobile browser tests passed with the isolated E2E runner. Bundled Chromium projects await their browser install. Pyright passed through pnpm with 0 errors.
- **Boundary:** Synthetic review only. No personal content, connected account, hosted provider, notification, paid request, or external action was used. Durable receipts, persistence, backup/restore, and online/offline parity remain unimplemented. Personal-content use and live integrations remain NO-GO.
- **Next:** P09-C08.

## P09-C08 completion evidence and lessons

- **Decision:** Close the planned Phase 9 task list at 26 of 26, while keeping product release gates separate and open.
- **Evidence:** `PHASE9_COMPLETION_EVIDENCE_AND_LESSONS.md` consolidates task outcomes, synthetic and API evidence, 30 clean Chrome desktop/mobile browser tests, Pyright, quality checks, GitHub workflow results, lessons, and follow-ups. The workbook Overview and Progress Report are updated to 235 of 391 overall and 26 of 26 for Phase 9.
- **Boundary:** No real personal content, account, hosted model, paid request, notification, or external action was used. Phase 10 has not started.
