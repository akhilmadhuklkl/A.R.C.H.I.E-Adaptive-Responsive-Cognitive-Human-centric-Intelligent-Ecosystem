# Phase 2 Scope and Dependency Review

## Status

Review completed against the Phase 1 PRD and current owner confirmations. Phase 2 remains architecture planning. This review does not authorize implementation or spending.

## Confirmed scope carried forward

- All six A.R.C.H.I.E. capability areas remain required in the overall product.
- Initial client is a browser-based web app with a distinctive UI. Streamlit and an initial native Windows app are excluded.
- The selected stack baseline is Next.js/React/TypeScript plus FastAPI/Python.
- All in-scope assistant functionality must work online and offline. This is a requirement, not an implementation result.
- v0.1 uses active conversation context only, has no persistent personal memory, and has no external integrations, agent orchestration, or external actions.
- Gmail, Google Calendar, WhatsApp, Instagram, X, Spotify, Strava, Zomato, and BookMyShow are owner-confirmed tools for later workflow planning. No account connection is approved.
- No monthly spending limit is set for now. This is not unlimited-spending authorization.
- Later delivery order includes mobile, tablet/other gadgets, and Galaxy Watch 7 after the browser-first work.

## Dependency findings

| Dependency | Why it matters | Required evidence before closure |
|---|---|---|
| Minimum v0.1 workflow | Determines the context length, UI, model capabilities, and tests. | Representative owner-approved task and success outcome.
| Offline feature parity | Drives local model/runtime, browser support, local data, hardware, and route design. | Per-feature online/offline capability matrix with tests on supported hardware/browser.
| Local inference choice | Needed for offline responses. | Model/runtime license, quality, latency, memory, disk, stability, and security test results.
| Local browser-to-API security | Browser app must reach local FastAPI/inference safely without leaking to network services. | Origin/loopback security design and malicious-origin testing.
| Hosted provider | Optional online path, not a replacement for local offline capability. | Provider data/retention review, credential design, current cost, and owner approval before real personal content or paid use.
| Authentication/deployment topology | Local-only and remote service modes have different exposure. | Selected topology, session design, authentication, TLS/access controls, and threat review.
| Integration workflows | Named apps have no selected use case or permissions yet. | One concrete owner-approved workflow per service and validated current service/API capabilities.
| Multi-agent orchestration | Required in overall product, but not v0.1. | Agent roles, narrow delegated permissions, evaluations, failure/recovery, and approval controls before implementation.
| Budget | No monthly cap exists yet. | Discuss a limit before enabling paid services or infrastructure.

## Scope and dependency conclusion

The architecture work aligns with the owner-confirmed Phase 1 direction. The main dependency is converting online/offline feature parity into testable per-feature designs and proving the local path on the owner’s hardware. Hosting, provider, model, authentication, and integrations remain open. Do not claim full offline parity or begin paid service use until their stated evidence and approvals exist.

## Dependency classification

**Phase 2 architecture planning can continue.** The open items below are not blockers to the next analysis/design task. They block final architecture commitment, provider use, or implementation in the specific cases noted.

| Item | Blocks next Phase 2 planning task? | Blocks finalization or implementation? | Next action
|---|---|---|
| Offline parity versus local model/device limits | No | Yes, final inference/deployment design cannot be verified yet. | Continue capability matrix and later test on the actual Windows hardware/browser.
| Representative v0.1 workflow | No | Blocks a finalized UX/API acceptance plan, not general architecture analysis. | Keep proposing architecture options; get owner-selected example before implementation.
| Browser-to-local API security | No | Blocks running a local inference service for real use. | Design and threat-test local origin/loopback approach before enabling it.
| Hosted provider and monthly spend | No | Blocks real personal-data submission and paid provider use. | Compare only on paper/fake test adapters until data/cost/owner approval is complete.
| Deployment and authentication topology | No | Blocks remote/public deployment and production auth decisions. | Compare local-only and remote options, then select before project setup.
| Service-specific integration workflows | No | Blocks each relevant adapter and account connection only. | Defer service by service to the increment where its workflow is selected.
| Multi-agent roles and tool permissions | No for current v0.1 architecture tasks | Blocks agent implementation, not present system-context design. | Keep agent runtime out of v0.1; do agent-specific threat/permission design before its phase.

## Go-forward conclusion

There is no current dependency preventing the next Phase 2 documentation/design task. Do not describe architecture as fully ready for implementation until the implementation-blocking evidence above is collected and reviewed.
