# Phase 2 Privacy Impact Review

## Status

Architecture-stage review of the selected browser-first stack and owner-confirmed online/offline requirement. This is a planning assessment, not a legal review, implementation audit, or provider approval. Revisit when deployment, local inference, a hosted provider, or a service integration is selected.

## Scope and data subjects

Current scope is one project owner using a browser-based web client. v0.1 is limited to active-session conversation and local/online inference routing. It has no persistent personal memory, integrations, multi-agent orchestration, or external actions. Future devices, services, agents, and memory require separate reviews before they are connected or enabled.

## Architecture data-flow review

| Flow | Data involved | Privacy risk | Required design control / status
|---|---|---|---|
| Browser to FastAPI | Prompt, active context, route choice, session/request IDs | Content could be exposed in transit, request logs, browser cache, or another session. | Use secure transport remotely, session checks, content-free logs, no prompt caching, and test session isolation. Deployment still open.
| FastAPI to local runtime | Prompt/context and generated output | Local logs, runtime telemetry, model cache, or device artifacts may retain information. | Inspect and configure local runtime and OS behavior. Ollama is evaluation-only, not yet selected.
| FastAPI to hosted model | Prompt/context, route and request metadata | Content leaves device and is subject to provider processing, retention, and account settings. | Hosted provider is unselected. Do not send real personal context until terms, data controls, region, retention, and cost are reviewed.
| Browser offline cache | Static web assets and possibly model artifacts | Misconfigured service worker/cache might capture conversation bodies or expose model files. | Cache only explicitly allow-listed assets; test that prompts/responses never enter cache.
| Operational diagnostics | Request IDs, timing, status, error classes | Identifiers/logs could become linkable or accidentally include content/secrets. | Minimize fields, define retention, redact, and verify telemetry configuration.
| Future integrations | Messages, calendar, social, health/activity, location/purchase data depending on service | Broader and potentially sensitive personal data, stale cache, unauthorized access, provider sharing. | No integrations selected. Require workflow-specific permission, minimization, retention, offline/cache, and revocation review.
| Future agents/tools | Projected context, delegated capabilities, tool inputs/results | Over-sharing between agents or unauthorized action based on untrusted content. | Agents/tools excluded from v0.1. Later review must enforce scoped delegation and user confirmation.

## Data minimization and retention

- Keep active conversation state ephemeral and scoped to one session.
- Do not introduce persistent conversation history or personal-memory storage in v0.1.
- Send only current context required for the response to the chosen route.
- Keep prompts, responses, and derived conversation summaries out of logs/analytics by default.
- Never silently route local context to a hosted provider.
- Separate A.R.C.H.I.E. storage claims from provider, browser, operating system, and model-runtime retention. Review each separately.
- Define the retention period for operational metadata before production telemetry is enabled.

## User control and transparency

The interface should identify whether the selected route is local or hosted before processing when route choice changes the data boundary. Reset clears A.R.C.H.I.E.-managed active context, while provider-side deletion is not implied. Future account integrations need clear connect/disconnect and scope controls. No current choice of local versus hosted route implies blanket consent for the other route.

## Residual risks and dependencies

1. Full offline feature parity has not been proven. Each capability needs a local data/model design and tests on the supported browser/device.
2. The local browser-to-FastAPI path and protection against malicious-origin requests are not yet implemented or tested.
3. Provider privacy, retention, and cost review cannot be completed until a hosted provider is proposed.
4. Browser cache and model artifact behavior depend on chosen service-worker/runtime implementation.
5. No monthly spending limit is set. This is not approval for unlimited or paid usage.
6. Hardware characteristics, supported browser versions, and user-specific accessibility needs still affect final design.

## Privacy release gates

- Test that local route requests produce no hosted-provider traffic.
- Test no conversation bodies persist in browser, API, or telemetry storage.
- Verify reset and session separation under normal, crash, restart, and concurrent-session conditions.
- Review local runtime logs/model cache and provider data handling separately.
- Review any scope change involving integrations, cross-device sync, persistent memory, voice recordings, or agents before implementation.

## Conclusion

Current design can proceed with privacy-preserving defaults: ephemeral context, deny-by-default integrations, explicit local/hosted route selection, and content-free diagnostics. The hosted boundary, local runtime behavior, and browser-to-local security remain implementation dependencies.
