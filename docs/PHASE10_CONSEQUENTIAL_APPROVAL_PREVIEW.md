# Phase 10 P10-09 consequential-action approval preview

## Outcome

P10-09 adds an approval-gate demonstration using a fully synthetic external-action example. The preview shows one sample message, its synthetic destination, and exact sample content before the user chooses a simulated approval or denial. The result is announced clearly and the preview can be reset.

## Safety and runtime boundary

The example does not contact a provider, send a message, persist an approval, or create a real authorization. Approve, deny, and reset update only in-page preview state. Reloading resets the preview to pending. The interface keeps consequential external actions marked disabled and states that no provider is connected.

This demonstrates action-specific review of the displayed effect, destination, and content. It does not decide the real approval policy. P10-C02 still owns choices such as approval duration, standing authorization, and which consequential actions remain unavailable. Actual approvals and external execution require a future workflow runtime and separate security, privacy, recovery, and release checks.

## Verification

Six unit tests pass, including validation that the approval example uses explicitly synthetic action, destination, and content. The browser test exercises simulated approval, denial, reset, reset-on-reload, and provider-request absence. All 38 Chrome desktop and mobile browser tests pass. Build, typecheck, lint, and formatting checks pass.

## Follow-on

P10-10 is complete as a proposed execution and retry limits preview, documented in `PHASE10_EXECUTION_RETRY_LIMITS_PREVIEW.md`. P10-12 is complete as a fixed schedule edge-case preview. P10-13 is complete as a content-minimizing failure-notice preview. P10-14 is complete as a static event-data security preview. P10-15 is next in numerical order. This preview does not authorize personal-content use, account connections, notifications, or external actions.
