# Phase 8 implementation notes and references

**Task:** P08-C06  
**Status:** Complete as documentation and reference review  
**Review date:** 2026-12-29  
**Implementation baseline:** Browser client, FastAPI API, local Ollama adapter, synthetic evaluation data  
**Decision boundary:** This record does not approve hosted inference, paid use, personal content, account connections, or tool execution.

## Purpose

This page connects the Phase 8 decisions and acceptance checks to the repository areas that implement or describe them. It also lists primary platform references that maintainers should consult when changing the integration. Repository source and tests establish what A.R.C.H.I.E. currently does. Vendor and framework documentation describe external contracts. A vendor statement does not prove that a particular A.R.C.H.I.E. build, model, host, account, or route behaves as described.

## Implementation cross-reference

| Concern | Repository implementation and design record | Maintainer note |
| --- | --- | --- |
| Provider settings and loopback validation | [`config.py`](../services/api/src/archie_api/config.py), [`PHASE8_PROVIDER_CONFIGURATION_VALIDATION.md`](PHASE8_PROVIDER_CONFIGURATION_VALIDATION.md) | Keep provider identifiers explicit. Reject invalid origins and unsupported model identifiers before a request can be dispatched. Inference remains opt-in. |
| Route selection and no-fallback boundary | [`provider_selection.py`](../services/api/src/archie_api/provider_selection.py), [`REQUEST_ROUTING.md`](REQUEST_ROUTING.md), [`PHASE8_MODEL_FALLBACK_RULES.md`](PHASE8_MODEL_FALLBACK_RULES.md) | A request must report its selected route. Do not silently change model, provider, or route after an error. A route choice does not establish that runtime network egress is restricted. |
| Chat request and response handling | [`services/responses.py`](../services/api/src/archie_api/services/responses.py), [`response_execution.py`](../services/api/src/archie_api/routes/response_execution.py), [`PHASE8_PROVIDER_ADAPTER_INTERFACE.md`](PHASE8_PROVIDER_ADAPTER_INTERFACE.md) | Keep provider-specific request and response translation behind the API service. Bound request and response sizes, normalize failures, and keep provider bodies out of client errors and ordinary logs. |
| Request schemas and typed capability claims | [`schemas/requests.py`](../services/api/src/archie_api/schemas/requests.py), [`schemas/responses.py`](../services/api/src/archie_api/schemas/responses.py), [`schemas/provider_capabilities.py`](../services/api/src/archie_api/schemas/provider_capabilities.py), [`PHASE8_MODEL_CAPABILITY_METADATA.md`](PHASE8_MODEL_CAPABILITY_METADATA.md) | Preserve `supported`, `unsupported`, and `unknown` as distinct states. A configured limit is not a model guarantee. |
| Health/readiness | [`provider_health.py`](../services/api/src/archie_api/provider_health.py), [`PHASE8_PROVIDER_HEALTH_CHECKS.md`](PHASE8_PROVIDER_HEALTH_CHECKS.md) | The probe is content-free and bounded. It checks service/model-list state, not generation quality, safe runtime configuration, or offline parity. |
| Timeouts, throttling, usage and cost | [`PHASE8_TIMEOUT_AND_RETRY_POLICY.md`](PHASE8_TIMEOUT_AND_RETRY_POLICY.md), [`PHASE8_RATE_LIMIT_AND_QUOTA_POLICY.md`](PHASE8_RATE_LIMIT_AND_QUOTA_POLICY.md), [`PHASE8_PROVIDER_USAGE_AND_COST_RECORDS.md`](PHASE8_PROVIDER_USAGE_AND_COST_RECORDS.md) | Preserve the single-dispatch policy. Report missing usage or cost as unavailable instead of inventing a zero. Cancellation of the API-side request does not prove that model computation stopped. |
| Structured output and future tools | [`structured_output.py`](../services/api/src/archie_api/structured_output.py), [`schemas/tool_calls.py`](../services/api/src/archie_api/schemas/tool_calls.py), [`PHASE8_STRUCTURED_OUTPUT_VALIDATION.md`](PHASE8_STRUCTURED_OUTPUT_VALIDATION.md), [`PHASE8_TOOL_CALL_COMPATIBILITY.md`](PHASE8_TOOL_CALL_COMPATIBILITY.md) | Validation can reject malformed output. It does not grant permission or execute actions. Current tool execution remains disabled. |
| Privacy, security and release evidence | [`PHASE8_PRIVACY_IMPACT_REVIEW.md`](PHASE8_PRIVACY_IMPACT_REVIEW.md), [`PHASE8_SECURITY_THREAT_REVIEW.md`](PHASE8_SECURITY_THREAT_REVIEW.md), [`PHASE8_ACCEPTANCE_CRITERIA.md`](PHASE8_ACCEPTANCE_CRITERIA.md), [`PHASE8_PROVIDER_INTEGRATION_CHANGE_CHECKLIST.md`](PHASE8_PROVIDER_INTEGRATION_CHANGE_CHECKLIST.md) | Keep synthetic tests separate from live host checks. Personal-content use remains NO-GO while Phase 7 release evidence is incomplete. |

## Integration notes for future changes

### Local Ollama requests

The current API uses Ollama's chat endpoint and a separate model-list health probe. The request adapter should keep using the configured loopback origin and should not accept an endpoint supplied by the browser. Preserve the current non-streaming application contract unless a separately reviewed task changes the route, buffering, cancellation, output bounds, UI state, and tests together.

Ollama documents its local API as unauthenticated. Its current documentation also describes cloud models that can be used through a signed-in local server. Therefore, a loopback URL and a model-tag validation rule alone are not evidence that inference stayed on-device. Before making a stronger local-only or offline claim, verify the actual runtime cloud setting and route behavior, then capture fresh synthetic evidence under a stated network-isolation method. Do not infer current runtime configuration from a repository setting or from the fact that a request targeted loopback.

The `/api/tags` reference describes listing models on the local server or available through Ollama Cloud. Keep A.R.C.H.I.E.'s health interpretation tied to the exact configured endpoint and the fields it validates. Do not expose the full returned model list to the browser or logs. Re-check this behavior if Ollama changes its API contract.

### Validation, errors, and limits

Continue to validate browser input with typed request schemas and validate provider output before creating the normalized response. Keep bounds at the A.R.C.H.I.E. boundary even when a provider offers its own limits. Keep provider error details and raw response bodies out of user-facing errors and ordinary application logs. Update the relevant acceptance IDs and focused synthetic tests whenever a bound, field, or failure mapping changes.

### Browser origin and API authorization

CORS controls whether browser scripts can read cross-origin responses. It is not user authentication and it does not constrain a non-browser process from reaching a local service. Preserve the API's explicit origin and bearer-session protections, and verify network exposure separately. Never put a future hosted provider credential in browser code, a public example, or source control.

### Change and release sequence

For any future provider, model, runtime, request mapping, route, credential, or capability change, use the P08-18 integration checklist. Review the current official provider documentation for the exact endpoint and product, record the source and review date, update affected internal records, run synthetic checks, and document skipped checks. Keep release claims scoped to the exact tested versions and route. A provider feature documented upstream is not automatically supported by the A.R.C.H.I.E. adapter.

## Primary external references

These references were reviewed on 2026-12-29. Documentation is maintained by its respective publisher and can change. Recheck it when the implementation or provider changes. The linked current/latest framework pages may describe versions different from the versions pinned in this repository, so confirm the lockfile and installed version before relying on a version-specific behavior.

| Reference | Relevant use in this project |
| --- | --- |
| [Ollama API introduction](https://docs.ollama.com/api/introduction) | Distinguishes local-server use from hosted API use and identifies the local API base URL. |
| [Ollama chat endpoint](https://docs.ollama.com/api/chat) | Request/response fields, streaming default, optional structured output, and usage/timing fields for `POST /api/chat`. |
| [Ollama list models endpoint](https://docs.ollama.com/api/tags) | `GET /api/tags` response shape and the documented local/cloud availability wording. |
| [Ollama authentication](https://docs.ollama.com/api/authentication) | Local API authentication boundary, hosted API keys, and cloud-model behavior. |
| [FastAPI request bodies](https://fastapi.tiangolo.com/tutorial/body/) | Typed request body handling, validation, and generated API schemas. |
| [Pydantic models](https://pydantic.dev/docs/validation/latest/concepts/models/) | Data validation and serialization for typed request, response, and capability models. |
| [Python asyncio tasks and timeouts](https://docs.python.org/3/library/asyncio-task.html) | Timeout and cancellation semantics for asynchronous provider calls. |
| [MDN CORS guide](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS) | Browser cross-origin access behavior and its boundary relative to API authorization. |
| [OWASP API Security Top 10, 2023](https://api-security.owasp.org/editions/2023/en/0x11-t10/) | Security review prompts for authentication, resource limits, SSRF, misconfiguration, and external API response handling. |

## Verification and limits

This task is a documentation cross-reference and source-to-reference review. No application code, provider, model, account, credential, host setting, runtime setting, route, or data handling behavior changed. No new live provider request, network isolation test, security test, or performance test was run. The current runtime cloud setting, fresh runtime identity, product-wide offline parity, live security scenarios, and Phase 7 personal-content release evidence remain unresolved. P08-C07 subsequently completed the failure and recovery review, and P08-C08 completed phase evidence and lessons. The planned Phase 8 task list is complete, and Phase 9 is next in sequence. Product-release gates remain open.
