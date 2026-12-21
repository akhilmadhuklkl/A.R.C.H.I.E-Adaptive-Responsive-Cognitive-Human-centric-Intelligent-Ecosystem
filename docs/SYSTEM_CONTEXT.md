# A.R.C.H.I.E. System Context and Trust Boundaries

## Status

Phase 2 architecture draft for the confirmed browser-first Next.js/React client and FastAPI/Python API. Hosting and inference implementation remain unselected. A combined component and request-flow view is in [`ARCHITECTURE_DIAGRAMS.md`](ARCHITECTURE_DIAGRAMS.md).

## Context diagram

```mermaid
flowchart LR
  Owner[Project owner]
  Client[A.R.C.H.I.E. browser web client\nNext.js + React + TypeScript]
  Local[Local conversation/model capability\nOffline option, scope open]
  Service[Optional online application service\nDeployment open]
  Model[Optional hosted model provider\nProvider not selected]
  Owner -->|Prompt and corrections| Client
  Client -->|Offline request| Local
  Local -->|Response| Client
  Client -->|Online request, if configured| Service
  Service -->|Required context only| Model
  Model -->|Generated response| Service
  Service -->|Response or recoverable error| Client
  Client -->|Answer and status| Owner
```

The local and online paths are explicitly selected per request and are not interchangeable without owner choice. The local runtime remains unselected and full offline feature parity remains unverified.

## Trust boundaries

| Boundary | Data crossing it | Risks to address |
|---|---|---|
| Owner to client | Prompts, corrections, and conversation context | Misunderstood intent, sensitive input, unsafe display of returned content. |
| Client to local capability | Current conversation context and generated output | Local model files, process isolation, device access, and unintended local persistence. |
| Client to optional application service | Prompt and the context required for the answer | Transport security, session isolation, request limits, exposure to other users, and server-side logging. |
| Application service to hosted provider | Selected prompt/context and request metadata | Provider processing and retention, credentials, cost, and provider-specific API behavior. |
| Build and operations environment | Source, dependencies, configuration, logs, and deployment credentials | Supply-chain compromise, secret exposure, and accidental content logging. |

## Confirmed v0.1 boundary

- One owner-facing text conversation client on the desktop/web-first path.
- Conversation context is used only for the active session in the A.R.C.H.I.E. application.
- No persistent personal-memory store, external service connectors, automation, voice, or external action tools.
- Online and offline operation are required for A.R.C.H.I.E. overall. The specific offline behavior for v0.1 is not yet defined.
- Hosted provider, server, authentication, and final client remain undecided.

## Data-flow rules for option evaluation

1. Route a request to a local model only if the selected architecture supports it and make the local processing state clear.
2. Route a request to an online provider only when connectivity is available and the chosen provider/data policy has been reviewed.
3. Send only the context necessary for the current response. Do not silently switch from local to hosted processing.
4. Treat all prompt and model output as untrusted data. Do not allow it to change permissions or activate nonexistent v0.1 tools.
5. Keep app-managed conversation state ephemeral. Exclude prompt and response text from routine telemetry and diagnostics.
6. If neither path is available, explain that clearly and preserve the user's ability to retry or reset.

## Excluded entities in v0.1

Gmail, Google Calendar, WhatsApp, Instagram, X, Spotify, Strava, Zomato, BookMyShow, GitHub APIs, and device companion services are not connected by this context model. Their use as owner-confirmed apps does not authorize account access or data flow.

## Open architecture questions

- What is the minimum useful offline assistant workflow?
- Is local processing required for all offline prompts, or may some functions be explicitly unavailable offline?
- Which client and deployment boundaries best support later Android and Galaxy Watch experiences?
- What session authentication and isolation are needed for local-only and remotely hosted operation?
- Which privacy and cost conditions must hold before online model routing is enabled?
