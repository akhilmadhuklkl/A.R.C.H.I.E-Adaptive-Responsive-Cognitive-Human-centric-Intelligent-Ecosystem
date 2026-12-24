# P06-C06 Implementation Notes and References

## Status and purpose

This is a design-stage implementation guide for the multi-agent architecture documented in Phase 6. It connects project decisions to relevant standards and official framework documentation so later implementation work can start from established guidance. It does not add a runtime, choose a new dependency, select a provider, approve an integration, or close a release gate. Phase 6 remains synthetic-only. The future-runtime checks in `PHASE6_ACCEPTANCE_CRITERIA.md` have not been executed.

## Project baseline to preserve

The current architecture records Next.js with React and TypeScript for the browser application and FastAPI with Python for the API and future local orchestration. See `ARCHITECTURE_DECISION_RECORD.md`, `STACK_DECISION.md`, `API_CONVENTIONS.md`, and `IMPLEMENTATION_NOTES.md` for the project-specific baseline and version pins. Re-check official documentation against those pins when implementation begins. This reference review does not update versions or dependencies.

Keep the browser responsible for presentation and user interaction. Keep request validation, route selection, capability checks, context projection, budget reservation, approval validation, dispatch, and final outcome reporting behind trusted API/application services. A schema can reject malformed structure, but it cannot establish identity, authority, or owner approval.

## Suggested implementation order

1. Define versioned task-input, specialist-result, and inter-agent message contracts from `PHASE6_AGENT_IO_SCHEMAS.md` and `PHASE6_INTER_AGENT_MESSAGES.md`. Publish a JSON Schema for each externally serialized contract only after the project fixes the exact contract version.
2. Implement a single trusted supervisor/orchestrator service with deny-by-default task validation and explicit route and capability references. Keep model output, specialist results, errors, and supplied content untrusted.
3. Add minimum-context projection, centrally reserved budgets, deadline/cancellation state, duplicate detection, and the loop rules before allowing any specialist dispatch.
4. Add adapters only behind the existing capability and approval controls. The adapter must re-check the exact action, target, selected route, grant, budget, and approval immediately before a consequential operation.
5. Add allowlisted traces and logs under `PHASE6_TRACE_IDENTIFIERS.md` and `PHASE6_CONTENT_MINIMIZING_LOGS.md`. Keep the existing no-persistent-sink-by-default rule. Do not forward trace metadata or request content to a provider unless separately reviewed and approved.
6. Run the synthetic safety cases from `PHASE6_AGENT_BEHAVIOR_SCENARIOS.md`, `PHASE6_PROMPT_INJECTION_REVIEW.md`, and `PHASE6_ACCEPTANCE_CRITERIA.md` against a named build. Keep runtime results separate from manual design review and set product-quality targets only after an owner-approved benchmark is defined.

This sequence is a dependency-oriented guide. It is not a task authorization or a commitment to start implementation during Phase 6.

## Reference map

| Area | Project records | External reference | How to use it |
| --- | --- | --- | --- |
| Structured contracts | `PHASE6_AGENT_IO_SCHEMAS.md`, `PHASE6_INTER_AGENT_MESSAGES.md` | [JSON Schema specification](https://json-schema.org/specification), [Draft 2020-12](https://json-schema.org/draft/2020-12) | Use a declared dialect for serialized contracts. Enforce semantic authorization, lifecycle, budget, and approval rules in trusted application code as well. |
| API request and response validation | `API_CONVENTIONS.md`, `PHASE6_AGENT_IO_SCHEMAS.md` | [FastAPI request bodies](https://fastapi.tiangolo.com/tutorial/body/), [Pydantic models](https://docs.pydantic.dev/latest/concepts/models/) | Keep HTTP request validation at the API boundary and map accepted values into internal task types. Check behavior against pinned versions. |
| Browser/server boundary | `CLIENT_SERVER_BOUNDARIES.md`, `IMPLEMENTATION_NOTES.md` | [Next.js App Router](https://nextjs.org/docs/app), [Server and Client Components](https://nextjs.org/docs/app/getting-started/server-and-client-components) | Keep secrets and trusted policy out of browser-delivered code. Browser interactions request an operation; they do not authorize it. |
| Inter-agent interoperability | `PHASE6_INTER_AGENT_MESSAGES.md`, `PHASE6_AGENT_PERMISSION_BOUNDARIES.md` | [Agent2Agent protocol v1.0 documentation](https://a2a-protocol.org/v1.0.0/specification/) | Treat A2A as a future comparison point if independent agents need network interoperability. Do not replace the current supervisor, grant, approval, context, or cancellation rules by adopting a wire protocol. |
| Trace propagation and API failures | `PHASE6_TRACE_IDENTIFIERS.md`, `PHASE6_CONTENT_MINIMIZING_LOGS.md`, `API_CONVENTIONS.md` | [W3C Trace Context](https://www.w3.org/TR/trace-context/), [OpenTelemetry Trace API](https://opentelemetry.io/docs/specs/otel/trace/api/), [RFC 9457 Problem Details](https://www.rfc-editor.org/rfc/rfc9457.html) | Use these for identifier, span, and machine-readable error design only where they fit. They do not require an exporter, collector, persistent telemetry, or new error details that expose sensitive information. |
| Agent security and risk review | `PHASE6_SECURITY_THREAT_REVIEW.md`, `PHASE6_PROMPT_INJECTION_REVIEW.md`, `PHASE6_ACCEPTANCE_CRITERIA.md` | [OWASP GenAI Security Project — Excessive Agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/), [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) | Use as review aids for least privilege, human authority, test planning, and ongoing risk decisions. The references do not certify the project or replace its hard safety gates. |

External references were checked on 2026-12-24. Standards and framework pages can change. Reconfirm current versions and applicable guidance at the implementation decision point.

## Decisions left open

- Whether a future implementation should use a local in-process message contract, A2A, or another transport remains open. The present contract is a design boundary and does not claim protocol compatibility.
- Exact schema dialect, schema-validation library, API error representation, trace implementation, and dependency versions must be checked against the pinned project baseline before code is written.
- No external service, model provider, hosted route, telemetry destination, agent framework, or connected account is approved by this document.
- Personal-content use remains NO-GO until the inherited Phase 5 backup and at-rest protection gate is independently resolved. Product-wide online/offline parity remains unverified.

## P06-C06 completion evidence

P06-C06 is complete when implementation guidance is mapped to existing project boundaries, relevant authoritative references are linked, adoption decisions that remain open are named, and the synthetic-only and release-gate boundaries remain clear. This document records that design guidance. It does not establish implementation, runtime verification, protocol adoption, or release readiness. P06-C07 and P06-C08 are complete. Phase 6 is closed for its defined design and governance scope.

