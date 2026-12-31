# Phase 10 P10-08 dry-run preview

## Outcome

P10-08 adds an expandable synthetic dry-run preview for the two local sample workflows. It shows a simulated trigger, an explicitly assumed sample condition, and the result that would be prepared. Only one preview panel is open at a time. The deferred calendar example has no preview button because it has no provider or sample event to review.

## Safety and runtime boundary

The preview reads fixed frontend fixture text. It does not observe a schedule, receive an event, evaluate a real condition, create a real plan, change workflow state, write data, or execute an action. It makes no API or provider request. The result text is an illustrative proposal, not a prediction about a real workflow or personal record.

## Verification

Four unit tests cover the inventory fixture data and ensure dry-run definitions are limited to the two local synthetic examples and use assumed conditions. The browser test opens and closes a dry-run panel, checks the trigger, condition, and proposed result, confirms the no-execution notice, and verifies there is no calendar dry-run control or provider request. All 36 Chrome desktop and mobile browser tests pass. Build, typecheck, lint, and formatting checks also pass.

## Follow-on

P10-09 is complete as a simulated consequential-action approval gate. P10-10 is complete as a proposed execution and retry limits preview. P10-12 is complete as a fixed schedule edge-case preview. P10-13 is complete as a content-minimizing failure-notice preview. P10-14 is complete as a static event-data security preview. P10-15 is next in numerical order. A real dry-run engine would need an approved workflow definition, validated input data, and a trusted evaluator. This preview does not supply those runtime components or authorize personal-content use or external actions.
