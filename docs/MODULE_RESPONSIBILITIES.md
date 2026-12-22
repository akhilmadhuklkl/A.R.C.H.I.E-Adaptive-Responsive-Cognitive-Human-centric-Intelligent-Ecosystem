# Service and Module Responsibilities

## Status

Phase 2 logical design for the selected Next.js/React/TypeScript browser client and FastAPI/Python API. P04-14 now verifies the first concrete API service seam: the response route owns HTTP validation and normalized status mapping. The request schema owns input shape validation, and the response service owns execution availability. The default service remains unconfigured. This does not select hosting, a model provider, local inference runtime, or storage technology.

## Proposed module boundaries

| Module                                                         | Responsibility                                                                                                                                                                                                 | Data it may handle                                                                                                              | Phase boundary                                                                                               |
| -------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| Browser experience (Next.js/React)                             | Render the custom chat UI, collect user input, show request/connection status, support cancellation/reset, and present responses accessibly.                                                                   | Current view and active conversation state required for the interaction.                                                        | v0.1 client. Do not place provider secrets here.                                                             |
| API boundary (FastAPI)                                         | Validate requests, enforce request size and session boundaries, normalize errors, and route to an explicitly selected inference path.                                                                          | Only the request context necessary for the answer and content-free operational metadata.                                        | v0.1 API. May be local or hosted after deployment is chosen.                                                 |
| Response application service (`archie_api.services.responses`) | Own the application boundary for response execution and report unavailable inference without coupling route handlers to a runtime.                                                                             | A validated `ResponseRequest` passed transiently; no persistence or forwarding is performed by the unconfigured implementation. | Implemented as an explicit unconfigured service. Runtime adapters await approved provider/runtime decisions. |
| Local inference adapter                                        | Implement the normalized contract in `docs/INFERENCE_PROVIDER_ABSTRACTION.md`, invoke a selected local model/runtime for offline requests, and return a normalized response.                                   | Prompt context and temporary inference state on the device.                                                                     | Required design candidate for offline parity. Runtime/model not selected.                                    |
| Hosted provider adapter                                        | Implement the normalized contract in `docs/INFERENCE_PROVIDER_ABSTRACTION.md`, invoke an approved hosted provider when online routing is enabled, keep credentials server-side, and translate provider errors. | Minimum required prompt/context and provider request metadata.                                                                  | Optional, only after privacy/cost review. Not required by the current v0.1 scope.                            |
| Conversation coordinator                                       | Keep request lifecycle, turn ordering, cancellation, reset, and model-route state consistent.                                                                                                                  | Ephemeral current-session turns.                                                                                                | v0.1 behavior, implemented in the appropriate client/API boundary after architecture selection.              |
| Agent orchestrator                                             | In later phases, plan and coordinate specialized agents, delegate approved tasks, validate outputs, and return a traceable result.                                                                             | Only task-specific context and explicitly granted tool data.                                                                    | Future capability. v0.1 has no agents or tools.                                                              |
| Tool adapters and approval service                             | In later phases, expose individual integrations with least-privilege access, previews, and action confirmation.                                                                                                | Service-specific data under individually defined permissions.                                                                   | Excluded from v0.1; design only when a workflow is selected.                                                 |
| Telemetry/error reporting                                      | Record operational health without conversation content or secrets by default.                                                                                                                                  | Request ID, timing, status class, and technical error category.                                                                 | Cross-cutting. Verify actual logging configuration before release.                                           |

## Request sequence

1. The browser submits a prompt plus only the active context required to answer.
2. The API validates the request and records a content-free request identifier.
3. The coordinator selects an explicitly available local or online route according to the approved policy. It must not silently switch from local to hosted processing.
4. The selected adapter returns a response or typed recoverable error.
5. The API returns a normalized result and status. The client renders it and allows the owner to continue or reset.

For offline requests, local route availability and local model readiness must be checked before submission. If no local route is ready, the client must explain that the request cannot be completed offline rather than silently sending it online.

## Responsibilities explicitly excluded from v0.1

- Multi-agent planning, delegation, or autonomous tool selection.
- Gmail, calendar, messaging, social, music, fitness, restaurant, ticketing, GitHub, or device integrations.
- Persistent personal memory or cross-session conversation storage.
- Scheduled automation, sending, booking, purchasing, or other external actions.

Multi-agent orchestration remains part of the overall product direction, but requires separate trust, permission, failure, and evaluation design before implementation.

## Open implementation questions

- Whether the FastAPI process runs locally, remotely, or in both modes.
- How a browser client securely discovers and communicates with a local API while offline.
- Which local inference runtime and model can meet the owner’s offline quality and hardware expectations.
- How cancellation reaches the selected local or hosted inference engine.
- What authentication is needed for local and remote deployment modes.
