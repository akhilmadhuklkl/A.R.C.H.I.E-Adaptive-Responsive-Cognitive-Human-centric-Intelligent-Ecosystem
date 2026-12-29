# Phase 8 scope and dependency review

**Task:** P08-C01
**Status:** All 26 planned tasks complete as recorded work; Phase 9 is next and product release remains blocked
**Phase:** AI tools and providers

## Purpose

Phase 8 plans and evaluates the model-provider capabilities A.R.C.H.I.E. may need. It covers local and possible hosted inference adapters, provider configuration and routing, capability reporting, failure behavior, usage and cost information, and provider evaluation. The phase does not by itself select a hosted provider, connect an account, authorize paid use, or approve real personal-content processing.

The first client remains the browser-based application, with the existing FastAPI service as its backend baseline. Online and offline operation remain product requirements. The provider design must make routes and limitations visible, must not silently send content to a hosted service, and must return a clear unavailable result when the explicitly permitted route cannot serve a request.

## Predecessor evidence

- Phase 7 design and governance exit was confirmed by the project owner and recorded in `PHASE7_EXIT_GATE_RECONCILIATION.md`.
- Phase 7 personal-content use remains NO-GO. This Phase 8 entry review uses project requirements and synthetic examples only.
- `INFERENCE_PROVIDER_ABSTRACTION.md` already defines a draft provider-neutral request and response contract, explicit route reporting, normalized errors, and adapter-level capability reporting.
- `REQUEST_ROUTING.md` defines the existing no-silent-fallback boundary.
- The local Ollama and Qwen3 0.6B setup is an evaluation path. It is not a production model approval.
- No hosted provider, account, deployment, paid service, or monthly spending limit is selected or authorized.

## Scope for Phase 8

| Work area | In scope | Boundary or later dependency |
| --- | --- | --- |
| Capability requirements | Identify response, routing, limit, error, and operational capabilities needed from local and potential hosted adapters. | P08-01 records needs without selecting a provider. |
| Provider terms and data settings | Review current official terms, retention controls, training/data settings, and relevant account conditions for named candidates. | P08-02 needs current source review. A candidate review does not authorize sending personal content. |
| Adapter and configuration | Refine the normalized interface and define validated, secret-safe provider configuration. | P08-03 defines the provider-neutral contract and is complete. P08-04 validates the currently configured local provider identifier and settings. P08-05 implements local-only provider selection. P08-06 defines model capability metadata. P08-07 implements the timeout and retry policy. P08-08 defines rate-limit and quota handling. P08-09 implements local provider health checks. P08-10 adds response-level usage and cost provenance. P08-11 defines safe fallback boundaries. P08-12 validates bounded structured output. P08-13 defines synthetic tool-call proposal compatibility. P08-14 hardens current secret/error handling. P08-15 reviewed the current local provider baseline; P08-16 reviewed latency and cost; P08-17 documents version evidence. No account credentials are added in this entry review. |
| Routing and fallback | Define explicit route selection, readiness behavior, and safe handling when a route is unavailable. | P08-05 implements local-only selection and P08-11 defines fallback rules. Current automatic fallback remains disabled. No local-to-hosted fallback. |
| Reliability and usage | Define model metadata, timeout and cancellation behavior, rate-limit handling, health/readiness, and optional accurate usage/cost reporting. | P08-06 metadata, P08-07 timeout/retry policy, P08-08 rate-limit and quota policy, P08-09 health checks, P08-10 usage/cost records, and P08-11 fallback rules are complete. Reported usage is not a billing guarantee. |
| Structured responses and tools | Specify validation of structured output and compatibility expectations for future tool calling. | P08-12 adds bounded synthetic structured-data validation while the current provider capability remains unsupported. P08-13 defines and tests a provider-neutral proposal contract using synthetic data. A model response cannot grant permissions or execute actions on its own. |
| Evaluation and maintenance | Compare candidate quality, latency, cost, supported versions, and change-review requirements using approved synthetic evaluation data. | P08-15 reviewed the two-run Qwen3 0.6B baseline. P08-16 reviewed existing one-prompt timings and documented cost as unknown. P08-17 reconciles observed Ollama versions and records that a formal compatibility range is undetermined. A fresh runtime test and same-set candidate comparison remain follow-ups. P08-18 records the provider integration change checklist in `PHASE8_PROVIDER_INTEGRATION_CHANGE_CHECKLIST.md`. P08-C02 records current decisions and open questions in `PHASE8_DECISIONS_AND_OPEN_QUESTIONS.md`. P08-C03 completed the privacy impact review in `PHASE8_PRIVACY_IMPACT_REVIEW.md`. P08-C04 completed the source-and-document security threat review in `PHASE8_SECURITY_THREAT_REVIEW.md`. P08-C05 completed the measurable acceptance criteria in `PHASE8_ACCEPTANCE_CRITERIA.md`. P08-C06 completed implementation notes and references in `PHASE8_IMPLEMENTATION_NOTES_AND_REFERENCES.md`. P08-C07 completed the source, test, and documentation review in `PHASE8_FAILURE_AND_RECOVERY_REVIEW.md`. P08-C08 completed completion evidence and lessons in `PHASE8_COMPLETION_EVIDENCE_AND_LESSONS.md`. The planned Phase 8 task list is complete, and Phase 9 is next in sequence. Product-release gates remain open. Paid comparisons require an explicit owner decision and a spending limit. |
| Phase governance | Maintain decisions, privacy and security reviews, acceptance criteria, implementation references, recovery behavior, and completion evidence. | P08-C02 to P08-C08. |

## Dependencies and decision owners

| Dependency | Needed for | Current state and owner |
| --- | --- | --- |
| Product capability list | P08-01 and subsequent comparison | Can be drafted from the confirmed product scope. The project owner confirms product priorities. |
| Current provider terms and controls | P08-02 and any hosted-provider recommendation | Must be checked against current official documentation when candidates are named. The project owner decides whether a candidate is acceptable after privacy, capability, terms, and cost review. |
| Hosted account and credentials | Hosted adapter implementation or live hosted tests | Not configured. Do not connect an account or place credentials in source control. Requires a separate explicit owner decision. |
| Monthly spending limit | Any paid hosted request, usage test, or service | No limit is set. No paid use is authorized. Keep evaluation synthetic and local unless the owner later approves a specific paid test and budget. |
| Local runtime and model suitability | Local adapter evaluation and offline behavior | Ollama with Qwen3 0.6B has limited development evidence only. Production quality, hardware fit, and feature parity remain unproven. |
| Privacy and security review | Provider data flow and route implementation | P08-C03 and P08-C04 are complete as source-and-document reviews. P08-C05 completed observable acceptance checks. P08-C06 completed implementation notes and references. P08-C07 completed the failure and recovery review. P08-C08 completed completion evidence and lessons. The planned Phase 8 task list is complete, and Phase 9 is next in sequence. Product-release gates remain open. Real personal-content use remains NO-GO until the separate Phase 7 release gate and host/runtime requirements are closed. |
| Tool permissions and agent work | Tool-calling behavior | Future tool execution and multi-agent permissions remain separate reviewed work. P08-13 may test capability handling with fake or synthetic tools only. |
| Personal-content safeguards | Any use of real memory or conversation content | Phase 7 release gate remains NO-GO pending host protection, runtime enforcement, backup/recovery, lifecycle, and online/offline evidence. Phase 8 does not waive that gate. |

## Entry decision

**Phase 8 planning may proceed within the limits above.** P08-01 is complete in `PHASE8_PROVIDER_CAPABILITIES.md`. P08-02 reviewed official candidate terms and data settings in `PHASE8_PROVIDER_TERMS_AND_DATA_REVIEW.md`. Provider selection, hosted-account connection, paid use, real personal-content processing, and consequential tool execution remain gated by their own owner decisions and evidence. P08-03 is complete in `PHASE8_PROVIDER_ADAPTER_INTERFACE.md`; P08-04 is complete in `PHASE8_PROVIDER_CONFIGURATION_VALIDATION.md`; P08-05 is complete in `REQUEST_ROUTING.md`; P08-06 is complete in `PHASE8_MODEL_CAPABILITY_METADATA.md`; P08-07 is complete in `PHASE8_TIMEOUT_AND_RETRY_POLICY.md`; P08-08 is complete in `PHASE8_RATE_LIMIT_AND_QUOTA_POLICY.md`; P08-09 is complete in `PHASE8_PROVIDER_HEALTH_CHECKS.md`; P08-10 is complete in `PHASE8_PROVIDER_USAGE_AND_COST_RECORDS.md`; P08-11 is complete in `PHASE8_MODEL_FALLBACK_RULES.md`; P08-12 is complete in `PHASE8_STRUCTURED_OUTPUT_VALIDATION.md`; P08-13 is complete in `PHASE8_TOOL_CALL_COMPATIBILITY.md`; P08-14 is complete in `PHASE8_PROVIDER_SECRET_HANDLING.md`; P08-15 reviewed the single-model baseline in `PHASE8_PROVIDER_QUALITY_EVALUATION.md`; P08-16 reviewed local latency evidence and unknown operating cost in `PHASE8_LATENCY_AND_OPERATING_COST.md`; P08-17 records observed versions and the undetermined compatibility range in `PHASE8_SUPPORTED_PROVIDER_VERSIONS.md`. P08-18 is complete as a provider integration change checklist in `PHASE8_PROVIDER_INTEGRATION_CHANGE_CHECKLIST.md`. P08-C02 records current decisions and open questions in `PHASE8_DECISIONS_AND_OPEN_QUESTIONS.md`. P08-C03 completed the privacy impact review in `PHASE8_PRIVACY_IMPACT_REVIEW.md`. P08-C04 completed the security threat review in `PHASE8_SECURITY_THREAT_REVIEW.md`. P08-C05 completed measurable acceptance criteria in `PHASE8_ACCEPTANCE_CRITERIA.md`. P08-C06 completed implementation notes and references in `PHASE8_IMPLEMENTATION_NOTES_AND_REFERENCES.md`. P08-C07 completed the source, test, and documentation review in `PHASE8_FAILURE_AND_RECOVERY_REVIEW.md`. P08-C08 completed completion evidence and lessons in `PHASE8_COMPLETION_EVIDENCE_AND_LESSONS.md`. The planned Phase 8 task list is complete, and Phase 9 is next in sequence. Product-release gates remain open. A multi-candidate comparison remains deferred until another candidate is owner-approved and can be evaluated on the same set.

## P08-C01 completion evidence

Reviewed the Phase 8 tracker tasks and existing provider abstraction, routing, product, integration, and decision records. Recorded predecessor evidence, scope boundaries, dependencies, and owners. At entry-review completion, P08-01 was the next task. No provider, account, credential, runtime setting, application code, or paid service was changed.


## Phase 8 completion disposition

All 18 provider tasks and 8 governance tasks in the current Phase 8 tracker are recorded complete. This closes the planned task sequence as documented. It does not confirm the owner’s phase exit decision or any product-release gate. Fresh runtime/cloud-setting evidence, a formal compatibility range, full offline parity, owner-approved latency/availability targets, broader browser/security evidence, the P08-C07 recovery follow-ups, and Phase 7 host/backup/lifecycle safeguards remain open. Hosted inference, paid use, accounts, personal-content processing, and external tool execution remain unauthorized. Phase 9 has not started.
