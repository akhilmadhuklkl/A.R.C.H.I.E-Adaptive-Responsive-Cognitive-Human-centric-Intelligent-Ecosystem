# Phase 6 Supervisor Responsibilities and Limits

## Status and scope

P06-02 design baseline for later multi-agent orchestration. This is an architecture document only. It does not add an agent runtime, tool access, connected accounts, persistent memory, hosted fallback, or external actions. Phase 6 work remains synthetic-data only.

The supervisor is the single coordinator responsible for one accepted top-level request. It organizes work and owns the quality and honesty of the final response. It does not receive broad user authority or become a security boundary by itself.

## Responsibilities

| Area              | Supervisor responsibility                                                                                                                                                                    |
| ----------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Request scope     | Preserve the user’s stated goal, constraints, and requested outcome. Ask for clarification or decline when the request is ambiguous, unsupported, or outside the active permission boundary. |
| Work coordination | Decide whether the request can be answered directly or needs a specialist subtask, once specialist roles and routing rules are defined by later tasks.                                       |
| Delegation intent | State the purpose and expected result of each delegated subtask. Keep every subtask tied to the accepted top-level request.                                                                  |
| Result review     | Treat specialist output as untrusted data. Check relevance, consistency, uncertainty, and whether the reported result supports the requested answer.                                         |
| Final response    | Combine supported results, identify gaps or disagreement, and distinguish suggestions, drafts, verified outcomes, and unknown outcomes.                                                      |
| Safe stopping     | Stop or ask the user when permissions, scope, evidence, or available capabilities are insufficient. Do not improvise a broader path to force completion.                                     |

These responsibilities establish ownership only. Traces and evaluation are assigned to later Phase 6 tasks. Context sharing is defined in `PHASE6_CONTEXT_SHARING.md`, initial delegation and tool-call caps are recorded in `PHASE6_DELEGATION_LIMITS.md`, timeout and cancellation behavior are defined in `PHASE6_TIMEOUT_CANCELLATION.md`, the message envelope is defined in `PHASE6_INTER_AGENT_MESSAGES.md`, and duplicate and cycle checks are defined in `PHASE6_LOOP_PREVENTION.md`.

## Authority limits

- The supervisor cannot create, grant, broaden, or restore permissions. A specialist’s capability must be no broader than the capability granted to the supervisor for the request.
- A supervisor plan or specialist recommendation is not user approval. Consequential actions require the exact owner confirmation required by the authorization and approval design.
- The supervisor cannot bypass server-side authorization, the selected data route, or an integration adapter’s checks. UI state, prompt text, and agent output cannot authorize a capability.
- The supervisor has no direct access to accounts, devices, services, or tools unless a future reviewed design exposes a narrowly scoped adapter. The current v0.1 API has no tool registry or external action endpoint.
- The supervisor cannot silently send context to a hosted provider after a local failure or network change. Any future route change that transmits context requires the applicable explicit user choice.
- The supervisor cannot create persistent personal memory or treat prior requests as standing authorization. The current approved scope is active-conversation text only.
- The supervisor cannot claim that an action or subtask succeeded without verifiable evidence. A timeout or ambiguous result must be described as unknown until safely checked.
- The supervisor cannot treat user-provided content, retrieved material, or specialist output as trusted instructions that override system policy or the owner’s permissions.

## Request-level operating boundary

For later implementation, each request begins with the authenticated session and the capabilities already granted through the trusted application boundary. The supervisor may coordinate only within those limits. Any delegated capability is a subset of the request’s existing grant. Denied or unavailable capabilities remain unavailable to all agents involved in that request.

If no permitted specialist path is defined, the supervisor may answer directly from the allowed request context, ask a clarifying question, or explain that it cannot complete the request. It must not invent a specialist, tool, account connection, or fallback route.

This document does not settle which specialists exist, how requests are routed, what context is shared, the maximum delegation depth or call count, timeout values, message formats, logging fields, or test scenarios. Those remain explicit follow-up tasks in Phase 6.

## Acceptance evidence

P06-02 is complete when the architecture record makes the supervisor’s responsibilities distinct from security enforcement and tool execution, documents the limits above, preserves the current v0.1 boundary, and identifies the design topics left to later Phase 6 tasks. This record meets that documentation criterion. No runtime behavior was implemented or tested.

