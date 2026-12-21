# A.R.C.H.I.E. Architecture and Data-Flow Diagrams

## Status

Phase 2 logical diagrams for the confirmed browser-first stack. They show selected framework boundaries and optional paths, not a completed or deployed system. Hosting, local inference implementation, hosted provider, authentication mechanism, and storage remain open.

## Container and trust-boundary view

```mermaid
flowchart LR
  U[Owner] -->|Prompt, correction| B[Browser UI
Next.js + React + TypeScript]
  B -->|Versioned API request
explicit route mode| A[FastAPI API boundary]
  A --> C[Conversation coordinator
active session only]
  C --> P{Approved route?}
  P -->|Offline/local| L[Local inference adapter]
  L --> LM[Local model runtime
Ollama candidate only]
  P -->|Explicit online route| H[Hosted provider adapter
provider not selected]
  H --> X[Hosted model provider
optional, not selected]
  L --> C
  X --> H --> C
  C -->|Normalized response/error| A --> B -->|Answer/status| U
  C -. future only .-> AG[Agent orchestrator]
  AG -. future, scoped grant .-> TA[Tool adapters + approval]
  TA -. future, approved integration .-> EXT[External services]
  A -. content-free metadata .-> TEL[Operational telemetry]
```

**Trust boundaries:** Browser-to-API; API-to-local runtime; API-to-hosted provider; future tool adapters-to-external services. Prompt/context content can cross the hosted boundary only when the owner explicitly selects an approved online route. No route switch is implicit.

## Request sequence

```mermaid
sequenceDiagram
  actor Owner
  participant Browser as Next.js browser client
  participant API as FastAPI
  participant Coord as Conversation coordinator
  participant Local as Local inference adapter
  participant Hosted as Optional hosted adapter
  Owner->>Browser: Enter prompt and choose route mode
  Browser->>API: POST response request
  API->>API: Authenticate/authorize and validate limits
  API->>Coord: Build active-session context, bind request route
  alt Offline/local route selected
    Coord->>Local: Inference request
    Local-->>Coord: Response or normalized failure
  else Online hosted route explicitly selected and approved
    Coord->>Hosted: Minimum required context
    Hosted-->>Coord: Response or normalized failure
  end
  Coord-->>API: Terminal state, route, response/error
  API-->>Browser: Normalized API response or stream
  Browser-->>Owner: Answer, route/status, or recoverable error
  Owner->>Browser: Reset conversation
  Browser->>API: DELETE active conversation
  API->>Coord: Clear and invalidate ephemeral context
  API-->>Browser: Reset result
```

## Offline rule

Offline mode can call only a local route and local data. If that route is unavailable, the system returns an error. It does not call the hosted adapter. The local runtime is a candidate and is not installed/validated yet. Full offline feature parity remains unverified.

## v0.1 exclusions shown in the diagram

The future agent orchestrator, tool adapters, integrations, persistent memory, voice, and external actions are not present in the v0.1 execution path. Dotted boxes indicate later architecture only.

## Diagram validation checklist

- Browser assets contain no hosted credentials.
- Context is session-scoped and ephemeral.
- Every request is bound to one explicit route.
- Hosted transfer requires explicit route selection and provider approval.
- No external service call occurs in offline mode.
- Future agents/tools remain behind authorization and approval boundaries.
- Telemetry carries only content-free operational metadata.
