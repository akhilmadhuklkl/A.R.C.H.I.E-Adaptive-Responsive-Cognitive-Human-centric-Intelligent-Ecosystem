# Client and Server Boundary Options

## Status

Phase 2 design comparison. The first client is desktop/web-first, but browser web versus native Windows is not yet selected. This document defines viable responsibility boundaries without choosing that client or deployment.

## Option A: Browser client with hosted application service

- **Client:** Renders the conversation, accepts input, holds the active conversation temporarily, displays source/connection state, and clears session context on reset.
- **Application service:** Validates requests, applies size/rate limits, keeps provider credentials outside the browser, constructs a provider request, and returns a normalized response or error.
- **Model:** Hosted provider, available only when online.
- **Offline:** Can expose cached/static UI and an explicit unavailable state. It does not provide model reasoning offline unless a local inference component is added.
- **Boundary risk:** Prompt content leaves the device. Provider and server retention, access control, TLS, and logging must be reviewed.

## Option B: Native Windows client with local inference

- **Client:** Owns the conversation UI, temporary context, reset behavior, and local request dispatch.
- **Local inference component:** Runs on the device and receives only the active context required for the current answer.
- **Application service:** Optional. Avoid one for offline-only requests. Any online service would require a separately defined route and consent/state indication.
- **Offline:** Can answer locally when the model is installed and compatible with available hardware. Quality, speed, disk space, model delivery, and updates need measurement.
- **Boundary risk:** Local model files, app data, operating-system backups, and device access remain relevant. Local does not automatically mean no persistence.

## Option C: Cross-platform client with local and hosted routes

- **Client:** Provides one interaction model, maintains ephemeral active context, and shows whether a request is routed locally or online.
- **Local inference component:** Provides the agreed offline subset on each supported device. Availability and model capability may differ by hardware.
- **Online service/provider:** Optional route for requests that the owner permits to leave the device. Credentials remain outside browser/mobile-delivered code.
- **Offline:** Local subset remains available. Requests outside the subset return a clear explanation.
- **Boundary risk:** Routing and fallback logic can silently disclose data if not explicit. Cross-device model and behavior differences create additional testing and maintenance.

## Responsibilities common to every option

- Keep v0.1 free of account integrations, external actions, automation, voice, and persistent personal memory.
- Keep credentials out of user-distributed client code.
- Make online versus local processing clear before sending a request across the device boundary.
- Do not silently fall back from local processing to a hosted provider.
- Exclude conversation content from routine logs and diagnostics.
- Show connection, timeout, cancellation, and incomplete-response states accurately.

## Selection status

No option is selected. Selection depends on the owner’s minimum useful offline workflow, web versus native client preference, device resource tolerance, and later mobile/watch plans. A desktop client/server split can be finalized after these inputs and provider/deployment constraints are reviewed.
