# Phase gates and release status

A.R.C.H.I.E. is in development and is not approved for personal-content use. Phase work continues in numerical order. Completion of a planning, design, or synthetic-demo task does not by itself clear a product release gate.

## Phase status

- Phases 1 through 8 have completed their planned work within the documented boundaries. Phase 7's confirmed exit is for design and governance, not persistent personal memory or a production release.
- Phase 9 planned work is complete. P09-01 through P09-18 and P09-C01 through P09-C08 are complete within their documented boundaries. The phase completion record is `PHASE9_COMPLETION_EVIDENCE_AND_LESSONS.md`.
- Phase 10 is in progress with P10-C01 and P10-01 through P10-14 complete within documented design and synthetic-preview boundaries. P10-09's simulated approval gate, P10-10's proposed execution/retry limits, P10-11's in-memory duplicate-key preview, P10-12's fixed schedule edge cases, P10-13's content-minimizing failure-notice preview, and P10-14's untrusted event-data boundary are documented in their corresponding records. No runtime enforcement, durable duplicate prevention, scheduler, or notification delivery exists, and real approval-policy choices remain open under P10-C02. P10-15 is next.
- No external account connection or external action is enabled.

## Release gates that remain open

- Demonstrate suitable data-at-rest protection and reliable backup and recovery before real personal information is used.
- Verify the supported application workflows in both online and offline conditions before making parity claims.
- Complete security, privacy, failure-handling, and recovery reviews for the final implementation.
- Approve each external provider, permission scope, credential lifecycle, and data-handling path before connecting an account.
- Keep external writes and other consequential actions behind clear user review and approval.
- Install the bundled Playwright Chromium browser and run its configured projects before claiming that browser coverage. Chrome desktop and mobile currently pass 38 tests through the isolated E2E runner.

These gates apply across phases and remain tracked as open work. Synthetic examples and preview screens do not satisfy them. Personal-content use remains NO-GO.

## Phase 10 entry review

P10-C01 reviewed the completed Phase 9 outputs and confirmed the scope for Phase 10 planning. P10-01 documented proposed categories and minimum controls. P10-02 separates triggers, conditions, and actions. Event sources, approval requirements, notification behavior, audit retention, and execution limits remain choices for their planned decision and acceptance tasks. This work does not clear release gates or authorize account connections, personal-content processing, notifications, or external actions.

## Phase 10 P10-01 automation categories

P10-01 defines informational, prepare-for-review, local low-impact, external read-only, consequential external, and high-impact/destructive categories. Each has an explicit current disposition and minimum controls. Only design and synthetic examples are in scope now. Owner choices remain open for P10-C02. P10-02 is next.

## Phase 10 P10-02 trigger, condition, and action model

P10-02 defines trigger types, condition groups, action types, evaluation order, and safety invariants in `PHASE10_TRIGGER_CONDITION_ACTION_MODEL.md`. Triggers begin evaluation but do not grant permission. Conditions can restrict but cannot expand scope. Actions remain design-only or synthetic, with actual workflow execution disabled. P10-03 scheduled workflow schema is next.

## Phase 10 P10-03 scheduled workflow schema

P10-03 defines a provider-neutral schedule shape with explicit local date/time, IANA zone, structured recurrence, end condition, daylight-saving policies, and missed-occurrence handling. This is design only. No schedule store, scheduler, notification delivery, or workflow executor is enabled. P10-04 event-driven workflow schema is next.

## Phase 10 P10-04 event-driven workflow schema

P10-04 defines exact event source/type selectors, a minimized normalized event envelope, source trust checks, and duplicate, ordering, and failure boundaries. Provider events remain deferred. No event listener, webhook, persistent event store, or action executor is enabled. P10-05 execution history and audit events is next.

## Phase 10 P10-05 execution history and audit events

P10-05 separates owner-facing run history from restricted content-free security audit events. It defines a fixed event and field allowlist, access and failure boundaries, and a proposed 90-day ordinary retention period with a documented-investigation maximum of 180 days for owner review. The existing P07 policy remains specifically approved for memory-access evidence. No workflow event store or retention behavior is implemented.

## Phase 10 P10-06 user-visible automation inventory

P10-06 added a synthetic, read-only browser inventory preview. At P10-06 completion, it showed three sample designs, zero enabled workflows, unavailable execution history, no controls, and no provider requests. Three unit tests cover sample data and labels. P10-07 later added a temporary pause/resume demonstration without changing workflow state. The current Chrome desktop/mobile suite passes 34 tests. Product release gates remain open.

## Phase 10 P10-07 pause and resume control preview

P10-07 adds local in-page demonstrations that toggle the two synthetic local examples between preview states named ready and paused. Their controls are clearly labeled as simulations. They do not change workflow configuration, persist state, schedule, or execute work. The deferred calendar example has no pause/resume control. Playwright verifies toggling, the accessible pressed state, reset after reload, absence of a deferred-item control, and no provider request. This is not real workflow pause/resume behavior.

## Phase 10 P10-08 dry-run preview

P10-08 adds an expandable, fixture-only dry-run preview to the two local synthetic examples. It shows a simulated trigger, an assumed sample condition, and a proposed result. It does not evaluate live data, execute a workflow, change state, or send a request. The deferred calendar example has no preview because there is no provider or sample event. Unit tests verify the dry-run definitions are restricted to the synthetic local examples, and browser tests verify preview contents and provider isolation. This is not a runtime evaluator and does not clear release gates. P10-09 is next.

## Phase 10 P10-09 consequential-action approval preview

P10-09 demonstrates an action-specific approval gate with an exact synthetic action, destination, and content. Local preview buttons simulate approval or denial and show that neither result sends the sample action. Reload resets the simulated choice. No provider or external effect is involved. P10-C02 still owns approval duration, standing authorization, and the allowed-action policy, so real approvals remain unavailable. Six unit tests and 38 browser tests passed at that task. P10-10 is next.

## Phase 10 P10-10 execution and retry limits

P10-10 records proposed bounds of 60 seconds per run, one concurrent run per workflow, up to three total read-only attempts with short delays, and one attempt with no automatic retry for consequential actions. Missed runs are marked without catch-up. Ambiguous outcomes stop for owner review. These limits are displayed in a synthetic, non-enforced preview. A future trusted runtime needs server-side enforcement, durable deduplication, and outcome reconciliation. Seven unit tests and 40 browser tests passed at that task. P10-11 is next.

## Phase 9 P09-18 external action outcome records

P09-18 is complete as a provider-neutral schema and synthetic validation. The record distinguishes confirmed success, definitive failure, cancellation, and unknown outcome without storing action payloads or raw responses. No external action was performed, and no durable event store or retry mechanism was added. P09-C01 through P09-C03 are complete within their documented boundaries. P09-C04 security review is complete. P09-C05 measurable acceptance checks is next. Personal-content use remains NO-GO.

## Phase 9 P09-C01 scope and dependency review

P09-C01 confirms P09-01 through P09-18 are complete within their documented boundaries and preserves the owner-approved local-first, browser-first scope. P09-C02 decisions and open questions and P09-C03 privacy impact review are complete. P09-C04 security review is complete. P09-C05 measurable acceptance checks is next. The reviews do not clear protected persistence, recovery, offline, notification, connected-account, or external-action release gates. Personal-content use remains NO-GO.

## Phase 9 P09-C02 decisions and open questions

P09-C02 records confirmed choices separately from open questions and identifies decision owners and close conditions. It does not approve new providers, paid use, personal-content processing, persistent storage, notification guarantees, or external actions. P09-C03 privacy impact review is complete as a source-and-document review. P09-C04 security review is complete. P09-C05 measurable acceptance checks is next. Existing release gates remain open.

## Phase 9 P09-C03 privacy impact review

P09-C03 inventories the synthetic Phase 9 browser and local API data flows, session handling, operational logging, and residual privacy risks from source and project records. It does not verify a production deployment, clear any release gate, or approve personal-content processing. Personal-content use, live provider access, and external actions remain NO-GO. P09-C04 security review is complete and P09-C05 measurable acceptance checks is next.

## Phase 9 P09-C04 security threat review

P09-C04 reviewed the browser, local API, process, session, logging, repository, and future integration trust boundaries from source and project records. It identified current development controls and residual threats. Session expiry and revocation now clear associated conversation, task, and reminder state when detected, with automated coverage. There is no periodic expiry sweep, so idle-process memory cleanup remains a release follow-up. Other findings include browser-token exposure, local-process access, resource limits, and unverified deployment and supply-chain controls. This review does not constitute a penetration test or clear release gates. Personal-content use, provider access, and external actions remain NO-GO. P09-C05 measurable acceptance checks is next.

## Phase 9 planned-task completion

P09-C08 is complete. The Phase 9 tracker now shows 26 of 26 planned Phase 9 tasks complete. This closes the planned phase task list only. Protected persistence and recovery, product-wide online/offline verification, provider access, notifications, external actions, and other release gates remain open. No Phase 10 task was started as part of this completion record.

## Phase 10 P10-11 duplicate action prevention

P10-11 demonstrates acceptance of the first synthetic delivery key and suppression of an identical duplicate key in one in-memory preview. The preview resets and cannot protect real actions. A future runner needs a durable owner-scoped unique claim and must reconcile unknown provider outcomes before retrying. Exactly-once or at-most-once execution is not claimed. Nine unit tests and 42 browser tests pass. P10-12 is next.

## Phase 10 P10-12 missed schedules and time zones

P10-12 presents fixed examples for a missed occurrence, a daylight-saving gap, and a daylight-saving overlap in America/New_York. The preview says to mark missed occurrences without automatic catch-up and offers explicit skip/shift or first/second occurrence choices for daylight-saving ambiguity. It uses static text, not time-zone calculations or saved owner choices, and does not run a scheduler. Ten unit tests and 44 browser tests pass. P10-13 is next.

## Phase 10 P10-13 failure notification behavior

P10-13 previews concise in-app wording for a confirmed failure and an unknown outcome. Candidate behavior is to alert only for final states, suppress duplicate notices for the same terminal transition, and exclude payloads, destinations, raw errors, and provider responses. Unknown outcomes require reconciliation before retry. Email, push, SMS, and social channels remain undecided. No notification is sent. Eleven unit tests and 46 browser tests pass. P10-14 is next.

## Phase 10 P10-14 prompt injection through event data

P10-14 uses a fixed instruction-like event string to illustrate that event content is data, not authority. It cannot change instructions, tool permissions, or approved actions. The preview is not an injection detector or model/tool test. Real source authentication, schema validation, server-side authorization, and adversarial tests remain future work. Twelve unit tests and 48 browser tests pass. P10-15 is next.
