# Phase 8 decisions and open questions

**Task:** P08-C02  
**Status:** Governance register updated  
**Phase:** AI tools and providers

## Purpose and limits

This record gathers the current Phase 8 provider decisions, constraints, and unresolved questions in one place. It uses approved project records and the implemented local adapter as evidence. It does not approve a production model, hosted provider, paid request, personal-content transfer, or provider account.

## Current decisions and boundaries

| Area | Current decision or state | Evidence and limit |
| --- | --- | --- |
| Product operation | Both online and offline operation are required product goals. | The product requirement is confirmed. Product-wide feature parity and the exact offline feature set have not been demonstrated. |
| Local provider | Ollama is the only provider identifier accepted by current API configuration. Its endpoint must be loopback, and inference is disabled by default. | Configuration validation and tests cover these rules. This is the current development boundary, not a production provider approval. |
| Evaluation model | `qwen3:0.6b` is the current small-model evaluation baseline. | Existing synthetic quality evidence passes the approved screen for one model. It does not select a production model or establish broad quality. |
| Hosted provider | No hosted provider, account, credential, endpoint, or hosted route is configured or authorized. A hosted-selected request is unavailable before dispatch. | Current provider selection, configuration, and secret-handling records. |
| Route changes and retries | The current request uses its explicitly selected route. There is no automatic retry, provider change, model change, or local-to-hosted fallback. | P08-05, P08-07, and P08-11 define and verify the current behavior with synthetic tests. |
| Spending | No monthly spending limit is set. Paid provider or infrastructure use is not authorized. | Owner-confirmed planning status. A missing limit is not approval for spending. |
| Usage and cost | Token usage is returned only when valid provider counters are present. Local cost is unavailable, and usage records are not persisted. | P08-10. Missing cost is not represented as zero. |
| Structured output and tools | The API has a bounded generic structured-data validator and provider-neutral synthetic tool proposal schemas. Current Ollama structured output is reported unsupported, and no tool executor is enabled. | P08-12 and P08-13. A model proposal cannot grant permission or execute an action. |
| Provider version support | Historical Ollama 0.40.25 smoke evidence and a later 0.40.26 startup observation are recorded. No formal compatibility range is established. | P08-17. A fresh inference run against the current runtime remains unverified. |
| Personal content | Personal-content use remains NO-GO under the separate Phase 7 release gate. | Phase 8 planning and synthetic checks do not close Phase 7 host protection, runtime, backup, recovery, lifecycle, or online/offline evidence. |

## Open owner decisions

| Open question | Decision owner | Close when |
| --- | --- | --- |
| Which local provider and model, if any, should be approved for production use? | Project owner after engineering evidence on quality, latency, hardware fit, privacy, licensing, and runtime support | Before production approval or claims that a model is suitable for everyday personal use. |
| Is a hosted provider needed for the first useful release, and if so, which exact API product, model, account, and region are acceptable? | Project owner after current terms, privacy, security, capability, deployment, and cost review | Before configuring hosted credentials, making a hosted request, or enabling a hosted route. |
| What spending limit should apply to any future paid provider or infrastructure? | Project owner | Before enabling billing or making a paid request. No paid use is authorized while this remains open. |
| What offline feature set and measurable response-time and availability targets should define the product requirement? | Project owner with engineering feasibility evidence | Before claiming online/offline feature parity or using these targets as release criteria. |
| Which future provider capabilities should A.R.C.H.I.E. prioritize, including streaming, structured output, audio, and tool proposals? | Project owner for product priority, with engineering and security review | Before implementing or advertising each capability. No capability choice enables tool execution by itself. |
| Should response usage metadata ever be stored for history, budgeting, or diagnostics, and with what retention? | Project owner after privacy and security review | Before adding a persistent usage store or using those records for product decisions. |
| What deployment and authentication model should apply if the API becomes remotely reachable? | Project owner after architecture, privacy, security, and operating-cost review | Before remote deployment or access beyond the local device. |
| When may real personal content be processed by an inference provider? | Project owner after the separate Phase 7 release gate has evidence for host protection, runtime controls, backup/recovery, lifecycle, and online/offline behavior | Only after the Phase 7 gate is explicitly cleared and the provider route and data handling are separately approved. |

## Technical follow-ups and dependencies

| Follow-up | Owner | Needed for |
| --- | --- | --- |
| Make the local Ollama service available and record its current version, model digest, and synthetic inference result. | Project maintainer with access to the development workstation | Fresh runtime compatibility evidence and any later local-model evaluation. This does not block documentation-only Phase 8 work. |
| Approve and make a second evaluation candidate available, then run the same synthetic set and repeatable timing procedure. | Project owner for candidate approval; engineering for the evaluation | A comparable multi-candidate quality and latency conclusion. A prior one-prompt 1.7B observation does not meet this requirement. |
| Complete Phase 8 privacy and security reviews before changing provider data flows or considering personal content. | Project owner and engineering/security reviewers | P08-C03 and P08-C04 are complete as source-and-document reviews. P08-C05 completed measurable acceptance criteria. P08-C06 completed implementation notes and references in `PHASE8_IMPLEMENTATION_NOTES_AND_REFERENCES.md`. P08-C07 completed the source, test, and documentation review in `PHASE8_FAILURE_AND_RECOVERY_REVIEW.md`. P08-C08 completed phase evidence and lessons in `PHASE8_COMPLETION_EVIDENCE_AND_LESSONS.md`. The planned Phase 8 task list is complete; Phase 9 is next in sequence. These reviews do not clear the separate Phase 7 personal-content NO-GO gate. |
| Establish provider-specific quota, pricing, retention, and account-setting evidence for any hosted candidate. | Engineering research and project owner | Hosted configuration, paid tests, or a hosted-provider recommendation. |

## Current task disposition

No new provider or spending decision was required to complete P08-C02. The register records existing owner-confirmed product direction, current implementation limits, and open choices with closure points. No provider setting, account, credential, model, runtime, application behavior, or payment changed. P08-C03 completed a source-and-document privacy impact review in `PHASE8_PRIVACY_IMPACT_REVIEW.md`. It records browser/API/runtime data flows and confirms that host and runtime evidence gaps remain. P08-C04 completed a source-and-document threat and trust-boundary review in `PHASE8_SECURITY_THREAT_REVIEW.md`. It records current mitigations, evidence gaps, and residual risks. P08-C05 completed the measurable acceptance criteria in `PHASE8_ACCEPTANCE_CRITERIA.md`. P08-C06 completed implementation notes and references in `PHASE8_IMPLEMENTATION_NOTES_AND_REFERENCES.md`. P08-C07 completed the source, test, and documentation review in `PHASE8_FAILURE_AND_RECOVERY_REVIEW.md`. P08-C08 completed phase evidence and lessons in `PHASE8_COMPLETION_EVIDENCE_AND_LESSONS.md`. The planned Phase 8 task list is complete; Phase 9 is next in sequence. Personal-content use, hosted use, and paid use remain unauthorized under the current gates.


## P08-C03 privacy impact review

The source-and-document review in `PHASE8_PRIVACY_IMPACT_REVIEW.md` maps the current browser, local API, and Ollama data path. Browser messages and the bearer token remain in page memory, and bounded active conversation context remains in API process memory. Application reset, session revocation, expiry, and restart remove or lose app-managed context, but they do not guarantee secure erasure from host memory, paging, crash artifacts, or other system services.

The API configuration and route use a loopback Ollama adapter, reject cloud model tags, and do not have a hosted fallback. The actual Ollama cloud-disable setting was not inspected for this review. Prior Phase 5 evidence records unresolved device-protection and backup/recovery gaps. These host and recovery issues remain material, so personal-content use stays NO-GO. P08-C04 has since completed the security threat review, and P08-C05 completed the measurable acceptance criteria and P08-C06 completed implementation notes and references in `PHASE8_IMPLEMENTATION_NOTES_AND_REFERENCES.md`. P08-C07 completed the source, test, and documentation review in `PHASE8_FAILURE_AND_RECOVERY_REVIEW.md`. P08-C08 completed phase evidence and lessons in `PHASE8_COMPLETION_EVIDENCE_AND_LESSONS.md`. The planned Phase 8 task list is complete; Phase 9 is next in sequence. No provider, runtime, account, device setting, or application behavior changed.


## P08-C04 security threat review

The source-and-document review in PHASE8_SECURITY_THREAT_REVIEW.md maps the current browser, local API, session, Ollama, model-output, logging, and dependency boundaries. Current mitigations include loopback configuration, exact local-origin checks on session and write routes, bearer-session authorization, bounded request and inference settings, normalized errors, content-free logging, and disabled tool execution. These are source observations and do not constitute a live penetration test or production security certification.

Residual risks remain high for personal content and external actions. The running Ollama cloud state, host-level protections, operating-system and deployment logging, and same-device access assumptions were not verified in this task. Phase 7 remains NO-GO for personal content, and hosted use and paid requests remain unauthorized. P08-C05 completed measurable acceptance criteria and P08-C06 completed implementation notes and references in `PHASE8_IMPLEMENTATION_NOTES_AND_REFERENCES.md`. P08-C07 completed the source, test, and documentation review in `PHASE8_FAILURE_AND_RECOVERY_REVIEW.md`. P08-C08 completed phase evidence and lessons in `PHASE8_COMPLETION_EVIDENCE_AND_LESSONS.md`. The planned Phase 8 task list is complete; Phase 9 is next in sequence.


## P08-C05 measurable acceptance criteria

PHASE8_ACCEPTANCE_CRITERIA.md defines measurable checks for current provider configuration and routing, no-fallback behavior, request limits, rate limits, logs, health, usage and cost labels, quality, structured output, tool proposals, security scenarios, runtime identity, local/offline behavior, latency, hosted cost, and the personal-content gate. It reuses the owner-approved 12-case quality thresholds. The document separates PASS evidence from NOT RUN, PARTIAL, and OWNER DECISION states, so an unrun release check cannot be mistaken for success.

Latency and availability targets remain open for an owner decision. Phase 7’s personal-content gate remains NO-GO. Hosted use, paid requests, and external actions remain unauthorized. P08-C06 completed implementation notes and references in `PHASE8_IMPLEMENTATION_NOTES_AND_REFERENCES.md`. P08-C07 completed the source, test, and documentation review in `PHASE8_FAILURE_AND_RECOVERY_REVIEW.md`. P08-C08 completed phase evidence and lessons in `PHASE8_COMPLETION_EVIDENCE_AND_LESSONS.md`. The planned Phase 8 task list is complete; Phase 9 is next in sequence.


## P08-C06 implementation notes and references

`PHASE8_IMPLEMENTATION_NOTES_AND_REFERENCES.md` links the current source areas and internal design records to the relevant official provider, API-framework, validation, runtime, browser-origin, and security references. The document records a material verification caveat: local API usage and model-tag validation do not prove the actual running Ollama instance stayed local, because current Ollama documentation describes cloud-model behavior through a signed-in local server. Fresh runtime cloud-setting and route evidence remain outstanding. This documentation review made no code or runtime change. Personal-content use remains NO-GO. P08-C07 completed the failure and recovery review, and P08-C08 completed phase evidence and lessons in `PHASE8_COMPLETION_EVIDENCE_AND_LESSONS.md`. The planned Phase 8 task list is complete; Phase 9 is next in sequence.


## P08-C07 failure and recovery review

`PHASE8_FAILURE_AND_RECOVERY_REVIEW.md` maps current failure handling and recovery behavior to source and synthetic-test evidence. Automatic provider retries and fallback remain disabled. The review identifies five follow-ups: no server-side idempotency for `client_request_id`, lost composer draft on many errors, a 409 that can describe either pre-dispatch or post-provider conflict, stale 404 recovery requiring user action, and a `retryable` field that does not state dispatch or outcome certainty. The follow-ups block claims of exactly-once inference, transparent retry safety, and production-grade recovery. They remain relevant to personal-content and consequential-action release review. They do not block the next Phase 8 documentation record, P08-C08.


## P08-C08 completion evidence and lessons

`PHASE8_COMPLETION_EVIDENCE_AND_LESSONS.md` consolidates what the 26 planned tasks established, the scope of synthetic/source evidence, and open release follow-ups. The planned task list is complete. The Phase 8 planned task list is complete, and Phase 9 is next in sequence. Product-release gates remain open. This completion record does not clear Phase 7’s personal-content NO-GO gate and does not authorize hosted, paid, account, or tool-execution use.
