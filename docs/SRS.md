# Software Requirements Specification

## Status and scope

This is the draft specification for the owner-confirmed v0.1 desktop or web assistant. It is limited to everyday questions and context supplied in the active conversation. It does not include persistent memory, service integrations, voice, automation, or external actions. The browser-based client direction and Next.js/React/TypeScript plus FastAPI/Python stack are selected for the Phase 2 architecture baseline. Hosting, local inference runtime, model provider, authentication, and exact deployment model remain open.

## Functional requirements

| ID | Requirement | Acceptance check |
|---|---|---|
| FR-001 | The user can start a text conversation and submit a question. | Submit a representative question and receive a response or a clear recoverable error. |
| FR-002 | The assistant can use information supplied earlier in the active conversation to answer a follow-up. | Provide a fact, ask a relevant follow-up, and confirm the response uses the active context correctly. |
| FR-003 | The user can correct or add context during the active conversation. | Give a correction and confirm subsequent responses reflect the corrected information. |
| FR-004 | The assistant must make uncertainty or missing information clear. | Test an underspecified request and confirm the assistant asks for detail or states the limit rather than inventing facts. |
| FR-005 | The user can stop a response and start a new conversation context. | Stop a response and start a new context that does not rely on the previous conversation. |
| FR-006 | The v0.1 application must not create persistent personal memory or conversation history. | Close the session and verify the application does not restore prior conversation content. Provider-side processing and retention must be reviewed before selecting a provider. |
| FR-007 | The v0.1 application must not connect external services or perform external actions. | Confirm the release exposes no calendar, email, messaging, GitHub, automation, or other external action path. |
| FR-008 | Errors, timeouts, and unavailable services must be presented clearly. | Simulate a failed request and confirm the user can retry or continue without a false success message. |

## Quality requirements

| ID | Requirement | Target status |
|---|---|---|
| QR-001 | The user can stop a response and begin a new conversation context. | Required for v0.1 |
| QR-002 | The interface supports keyboard operation, logical focus order, screen-reader labels, readable scaling, and status cues that do not rely only on color. | Required baseline. Verify during implementation. |
| QR-003 | The application does not store conversation text or create long-term memory after the active session. | Required for v0.1. Provider behavior still needs review. |
| QR-004 | The application does not expose secrets in source control, client code, logs, or user-visible errors. | Required for v0.1 |
| QR-005 | Failed requests do not appear as successful responses. Errors and retries are visible to the user. | Required for v0.1 |
| QR-006 | Response-time and availability targets are measured before numeric limits are selected. | Numeric targets open |
| QR-007 | The supported browsers or desktop runtime are stated before release. | Open pending client choice |

Active context lifecycle, route isolation, reset, and overflow behavior are designed in [`CONVERSATION_CONTEXT.md`](CONVERSATION_CONTEXT.md).

## Data requirements

- The application may use the current conversation content to answer within the active session.
- Do not persist the user’s conversation or create long-term personal memory in v0.1.
- Before selecting a hosted model provider, document what is sent to it, how it is processed, and its applicable data handling and retention behavior.
- Keep API keys and credentials out of source control and client-side application code.
- Do not add analytics that contain conversation, personal, calendar, or message content without a separately approved need.

## Interfaces and integrations

The first release has one user-facing desktop or web conversation interface. External service integrations are excluded. The exact browser, desktop runtime, provider API, authentication model, and deployment location remain open architecture decisions.

## Failure behavior

Detailed v0.1 request states, timeout, retry, cancellation, reset, and diagnostic requirements are recorded in `docs/FAILURE_RECOVERY.md`.

## Constraints and open decisions

Draft measurable release checks and proposed thresholds are recorded in `docs/ACCEPTANCE.md`. The owner must review sample sizes and pass thresholds before they become release gates.

- Confirm whether v0.1 is a browser-based web app or a native desktop app.
- Select the model provider after reviewing capability, cost, privacy, and retention terms.
- Decide whether the single-user application needs authentication in its chosen deployment model.
- Define which v0.1 functions must work offline and how transitions behave. The owner confirmed both modes are required.
- Set response-time and availability targets after measuring a working baseline.
- Discuss a spending limit before enabling paid providers or infrastructure. No monthly limit is set for now.
- Confirm supported browsers and operating-system versions.
