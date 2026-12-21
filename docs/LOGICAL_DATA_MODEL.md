# Logical Data Model

## Status and storage boundary

Phase 2 logical model for the browser-first app and FastAPI API. It is storage-neutral and does not select a database. v0.1 stores no persistent conversation history or personal memory. Entities marked ephemeral exist only as needed for the active request/session.

## v0.1 logical entities

| Entity | Key fields | Lifetime | Sensitive fields and handling |
|---|---|---|---|
| ApplicationSession | Random session ID, auth state/reference if needed, created/expiry timestamps | Ephemeral or secure session cookie according to deployment | No prompt or response. Keep tokens out of URLs and browser local storage.
| ConversationSession | Random conversation ID, application session ID, created timestamp, selected route mode | In-memory only; reset, logout, expiry, or restart ends it | Identifier is not authorization by itself. No cross-session lookup or persistent record.
| ConversationTurn | Turn ID, conversation ID, role, sequence, content, state | In-memory only in v0.1 | Content is sensitive. Never write to logs, telemetry, analytics, browser persistent storage, or cache.
| InferenceRequest | Random request ID, conversation/session IDs, route, state, timestamps, cancellation state | Request lifecycle only; content-free diagnostic summary may follow a future retention decision | Prompt/context passed transiently to one adapter. Do not persist content.
| InferenceResult | Request ID, response content/chunks, terminal state, optional accurate usage metadata | In-memory and appended to active conversation only | Response is sensitive. Partial output must remain labeled incomplete.
| RouteCapability | Route ID, local/hosted kind, readiness, supported capabilities, context limits | Runtime configuration/status | No credential material in client-visible state. Hosted route only after approval.
| OperationalEvent | Random request ID, category, duration, outcome, route kind | Retention TBD | Content-free only. No prompt, response, token, secret, or provider raw error.

## Relationships

```mermaid
erDiagram
  APPLICATION_SESSION ||--o{ CONVERSATION_SESSION : contains_ephemeral
  CONVERSATION_SESSION ||--o{ CONVERSATION_TURN : holds_in_memory
  CONVERSATION_SESSION ||--o{ INFERENCE_REQUEST : submits
  INFERENCE_REQUEST ||--o| INFERENCE_RESULT : produces
  ROUTE_CAPABILITY ||--o{ INFERENCE_REQUEST : serves
  INFERENCE_REQUEST ||--o| OPERATIONAL_EVENT : summarizes
```

The relationships describe runtime ownership. They do not imply persistent tables. Request and response content remains in transient memory only for the active operation/session.

## Future entities requiring separate approval

| Future entity | Possible purpose | Gate before adding
|---|---|
| UserMemoryItem | Explicitly approved facts/preferences retained across sessions | Owner-approved use case, consent, source/provenance, inspect/correct/delete/export, retention, encryption, backup/deletion, and access tests.
| IntegrationGrant | Scope and status for a particular service connection | Named workflow, least-privilege scopes, revocation behavior, provider terms, and owner grant.
| ToolAction/Approval | Preview, approval, execution, and outcome metadata | Action-specific confirmation, idempotency, audit/privacy rules, and failure handling.
| AgentTask/Delegation | Bounded task context, agent identity, delegated capabilities, status | Multi-agent threat review, narrow scopes, expiry, provenance, and human approval rules.
| DeviceSyncRecord | Cross-device state or sync cursor | Explicit cross-device need, user consent, conflict behavior, encryption, offline sync, and retention decision.

None of these future entities are part of v0.1 storage. A future model migration must not silently make them persistent.

## Validation and invariants

- Every turn/request belongs to exactly one active conversation and application session.
- A request cannot retrieve context belonging to another session.
- Route changes create a new route-bound request and require policy checks from `REQUEST_ROUTING.md`.
- Reset invalidates the conversation ID and clears its in-memory turn collection.
- Logs and metrics refer to random request IDs and content-free outcomes only.
- No database migration for conversation or memory content is created for v0.1.
