# Phase 10 P10-07 pause and resume control preview

## Outcome

P10-07 adds visible pause/resume control demonstrations to the two local synthetic workflow cards. A button toggles that card's in-page preview state between ready and paused. Its label and `aria-pressed` value follow the demonstrated state. The deferred calendar example has no control because no provider is connected.

## Safety and runtime boundary

These buttons demonstrate the shape of a future control. They do not pause or resume an automation. The examples remain disabled, the state exists only in the current page session, and it resets when the user leaves or reloads the page. No workflow store, scheduler, executor, API request, provider request, notification, or external action was added.

The interface states these limits beside the controls. A future real pause/resume implementation must use durable workflow state and ensure that pausing prevents new runs, handle already in-flight work safely, report uncertain outcomes honestly, and pass separate security, recovery, and release checks.

## Verification

The Playwright check pauses and resumes a synthetic sample, confirms its visible state and accessible button state, confirms the deferred example has no control, checks that reloading resets the preview, and verifies that no provider request is sent. The three inventory data unit tests remain in place. All 34 Chrome desktop and mobile browser tests pass. This verifies only the browser demonstration, not real workflow control or runtime behavior.

## Follow-on

P10-08 is complete as a separate synthetic dry-run preview. P10-09 is complete as a simulated consequential-action approval gate. P10-10 is complete as a proposed execution and retry limits preview. P10-12 is complete as a fixed schedule edge-case preview. P10-13 is complete as a content-minimizing failure-notice preview. P10-14 is complete as a static event-data security preview. P10-15 is next in numerical order. Personal-content use, live integrations, notifications, and external actions remain disabled or unauthorized.
