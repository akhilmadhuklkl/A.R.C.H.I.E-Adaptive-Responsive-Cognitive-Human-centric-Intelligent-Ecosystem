# Phase 10 P10-06 automation inventory preview

## Outcome

P10-06 adds a user-visible, read-only preview of how an automation inventory can explain a workflow's trigger, condition, prepared action, category, and status. The page explicitly says that no workflows are stored or running, that execution history is unavailable, and that the three displayed examples are synthetic designs.

## Included examples

- A weekday morning plan that prepares a sample plan for review.
- A synthetic task-status example that could show an informational review prompt.
- A deferred calendar-change example that requires an approved provider and remains read-only.

Each card labels its state. The first two say they are samples and are not enabled. The calendar example says it is deferred because there is no provider.

## Runtime and data boundary

The examples are static frontend fixtures in `apps/web/src/automation-workflows.ts`. They do not come from an API or persistent store. At the P10-06 completion point, the page had no enable, run, pause, edit, or delete controls and sent no provider requests. It did not create notifications or execute actions. P10-07 later adds a separate simulated pause/resume preview. Execution history, workflow storage, and real control behavior remain future work.

## Verification

Three Vitest unit tests verify the three fixture identities, unique IDs, sample/deferred labels, and the required descriptive fields. The responsive browser suite checks that the inventory is clearly synthetic, reports zero enabled workflows and unavailable execution history, shows all three examples, exposes no execution controls, and makes no Google provider request. All 32 Chrome desktop and mobile browser tests pass. These checks verify the preview behavior only. They do not establish a workflow engine, persistence, provider access, notification delivery, personal-content safety, or release readiness.

## Follow-on

P10-07 is complete as a separate simulated pause/resume preview. P10-08 is complete as a synthetic dry-run preview. P10-09 is complete as a simulated approval-gate preview, documented in `PHASE10_CONSEQUENTIAL_APPROVAL_PREVIEW.md`. P10-10 is complete as a proposed execution-limit preview, documented in `PHASE10_EXECUTION_RETRY_LIMITS_PREVIEW.md`. P10-12 is complete as a fixed schedule edge-case preview. P10-13 is complete as a content-minimizing failure-notice preview. P10-14 is complete as a static event-data security preview. P10-15 is next. Other cross-phase product release gates remain open, and these previews do not authorize personal-content use or external actions.
