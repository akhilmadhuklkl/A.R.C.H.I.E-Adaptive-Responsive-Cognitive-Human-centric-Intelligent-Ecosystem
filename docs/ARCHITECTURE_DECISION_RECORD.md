# Architecture Decision Record and Alternatives

## Status

Phase 2 decision register. Records confirmed choices and recommended evaluation candidates without treating undecided deployment details as settled. Update this file when a decision changes.

## Confirmed architecture decisions

| ID | Decision | Alternatives considered | Rationale | Consequence / follow-up |
|---|---|---|---|---|
| ADR-001 | First client is a browser-based web app. Later platforms are considered after desktop/web. | Native Windows desktop first; cross-platform clients immediately. | Owner selected browser-first direction and wants a distinct custom web UI. | Design for responsive browser use. Mobile/tablet/watch remain later platform work.
| ADR-002 | Next.js with React/TypeScript is the frontend baseline. | SvelteKit; lighter React build plus separately selected server. | Current ecosystem/release activity and custom UI flexibility; works with selected full-stack web conventions. | Recheck exact stable patches and compatibility at implementation start. This choice alone does not solve offline model inference.
| ADR-003 | FastAPI/Python is the backend API/local-orchestration baseline. | Next.js-only server routes; Node API service. | Separate API boundary and Python ecosystem are useful to evaluate for local model tooling. | Hosting and local service discovery remain open. API must not expose secrets or silently reroute prompts.
| ADR-004 | Streamlit is excluded. | Streamlit prototype or UI. | Owner explicitly requested a custom, creative browser interface and no Streamlit. | Do not add Streamlit as a runtime or production UI dependency.
| ADR-005 | A.R.C.H.I.E. must support online and offline operation with feature parity as a product requirement. | Online-only; UI shell offline with AI unavailable. | Owner explicitly requires all functionality in both modes. | Local model/data capability and service-specific offline behavior require design and testing. Do not claim the requirement is implemented yet.
| ADR-006 | Evaluate Ollama first as a local inference runtime. | Browser-only Transformers.js/WebLLM; another local runtime; no local runtime. | Windows local API and integration candidate for FastAPI. | Evaluation only. Confirm hardware, browser-to-local security, model license, quality, latency, and outbound network behavior before production selection.
| ADR-007 | Keep v0.1 tool-free, with ephemeral conversation context. | Persistent memory, integrations, actions, or agent orchestration in the first release. | Approved v0.1 scope is active conversation only, with no external actions or persistent personal memory. | Multi-agent orchestration remains a later required capability and needs separate design.

## Rejected or deferred options

- **Native Windows app as the initial client:** Not chosen because the owner selected browser-based web first. Native apps may be reconsidered for later platform-specific needs.
- **Streamlit:** Excluded by owner direction.
- **Hosted-only inference:** Not accepted as a complete solution because it cannot provide assistant reasoning when the device is offline.
- **Automatic local-to-hosted fallback:** Rejected due to silent data transfer and route/consent risk. A route change must be explicit.
- **Immediate selection of a hosted model provider:** Deferred because privacy terms, costs, use cases, and spending controls need review.
- **Production selection of Ollama or a model:** Deferred until local hardware and representative tests establish suitability.
- **Persistent conversation database in v0.1:** Excluded by the no-persistent-memory boundary.

## Open architecture decisions

| Decision | Current owner/input | Close when |
|---|---|---|
| Minimum useful offline capability and per-feature parity | Owner defines required outcomes; architecture validates local feasibility | Before finalizing the component/deployment design.
| Local inference runtime and model | Architecture evaluation with owner acceptance of quality, hardware, licensing, and latency | Before local inference implementation.
| Hosted provider and data handling | Owner after current privacy/cost review | Before sending real personal context to the provider.
| Local versus hosted FastAPI deployment topology | Architecture based on browser reachability, access control, offline behavior, and cost | Before project setup.
| Authentication and browser-to-local API protection | Architecture after local/remote deployment choice | Before implementation of the API boundary.
| Streaming transport and request/context limits | Implementation tests on selected client/runtime | Before API contract is frozen.
| Acceptance thresholds and spending limit | Owner after test baseline and cost review | Before release/paid use, respectively.
| Multi-agent orchestration design | Future architecture work including delegated permissions and evaluations | Before agent implementation.

## Change control

A future stack upgrade or architecture change should record the trigger, alternatives, compatibility/security evidence, migration and rollback plan, and effect on offline parity. Recheck current stable releases and advisories before adopting upgrades.


## Dependency status

Phase 2 option analysis and documentation can proceed without further owner confirmation. Offline parity feasibility, local runtime testing, local API security, deployment/authentication, hosted-provider privacy/cost, and the concrete v0.1 workflow remain dependencies for final design or implementation, as classified in [`PHASE2_SCOPE_REVIEW.md`](PHASE2_SCOPE_REVIEW.md).
