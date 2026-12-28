# Phase 8 provider capabilities required by product scope

**Task:** P08-01  
**Status:** Complete as a provider-neutral requirements list  
**Decision boundary:** No provider, account, model, plan, or paid service is selected by this document.

## Purpose

This list identifies capabilities A.R.C.H.I.E. must evaluate in model providers and local inference adapters. It distinguishes the current browser-based text assistant from capabilities needed by later product areas. A provider capability is only one part of a product feature. Permissions, account data, local storage, device behavior, and action execution remain controlled by separate application components and reviews.

## Capability requirements

| ID | Capability | Requirement for evaluation | Scope and safety boundary |
| --- | --- | --- | --- |
| CAP-01 | Normalized text conversation | Accept a provider-neutral sequence of system, user, and assistant messages, plus bounded request controls. Return a complete text result and a clear terminal state. | Required for the current text assistant. Provider-specific request formats remain inside adapters. |
| CAP-02 | Explicit route and location | Support a route chosen by owner-visible application policy, identify the route used, and distinguish local from hosted processing. | Required. Network availability alone never authorizes hosted processing. Offline requests must use only a permitted local route. |
| CAP-03 | Capability and limit reporting | Expose the model identifier, supported capabilities, context or input/output limits where available, and relevant request constraints before dispatch or as non-secret readiness metadata. | Required for safe selection and clear user messaging. A declared limit is not a billing or quality guarantee. |
| CAP-04 | Stateless request handling and data controls | Document whether provider-side history or state is created, what retention and training controls exist, and whether state can be disabled. | Required for provider review. Do not enable provider-side history or retention features without a separate owner decision. |
| CAP-05 | Secret-safe configuration | Permit credentials and configuration to remain server-side, validated, redacted from logs and errors, and replaceable without changing business logic. | Required for any configured adapter. Never put provider secrets in browser code or source control. |
| CAP-06 | Normalized errors and completion | Distinguish unavailable, timeout, rate-limited, invalid request, policy denial, provider failure, cancellation, and unknown/incomplete outcomes. Avoid returning raw secret-bearing provider errors. | Required. Failed or partial output must not be shown as a completed answer. |
| CAP-07 | Timeout and cancellation behavior | Support bounded requests and cancellation when the provider supports it. Report when provider-side cancellation is unsupported or uncertain. | Required to evaluate reliability. Client disconnect or local stop must not be represented as proof that remote processing or billing stopped. |
| CAP-08 | Accurate usage metadata | Return token or resource usage and cost only when the provider can report those values accurately, with units and relevant scope. | Required as a capability to assess. Missing or estimated values must be labeled. Usage reports are not a spending control or bill guarantee. |
| CAP-09 | Explicit availability and health | Provide a readiness check that identifies model/runtime/configuration availability without exposing credentials or sending user content. | Required for local or hosted route readiness. Do not use health checks to silently activate or switch providers. |
| CAP-10 | Testable adapter behavior | Allow contract tests with a fake provider and deterministic synthetic responses for success, malformed output, timeout, cancellation, rate limit, and unavailable cases. | Required before integrating a real provider. Test data must not contain personal content. |
| CAP-11 | Structured output support | Where a workflow needs machine-readable output, support a declared schema or equivalent constrained response mode and return validation failures clearly. | Needed for later tool and workflow features. Application code must validate output. Structured output cannot authorize an action. |
| CAP-12 | Tool-call proposal support | If available, represent a proposed tool name and arguments in a parseable form, including refusal or invalid-call states. | Future capability only. Trusted application code must re-check permissions, validate arguments, and obtain any required approval before executing a tool. |
| CAP-13 | Streaming support | Declare whether incremental output is supported and preserve a single, truthful terminal completion state. | Candidate capability for later UX evaluation. The current API decision keeps responses non-streaming until a browser UI and latency baseline are available. |
| CAP-14 | Audio input and output | For future voice work, identify speech recognition and speech generation capabilities, supported languages, local/offline availability, latency, and recording/data handling. | Future evaluation for the voice increment. No audio provider, language set, or recording policy is selected here. |
| CAP-15 | Evaluation suitability | Permit repeatable comparison of response quality, grounding, latency, context handling, safety behavior, and route-specific limitations on an approved synthetic test set. | Required for candidate evaluation. Product quality cannot be inferred from a model name or provider marketing. |
| CAP-16 | Version and change visibility | Identify the model and relevant API or runtime version used, and provide a way to review model or capability changes before rollout. | Required for reproducibility and regression review. No specific version or update cadence is selected. |

## Mapping to the six product areas

| Product area | Provider capability contribution | What remains outside the provider |
| --- | --- | --- |
| Everyday questions and context | CAP-01, CAP-03, CAP-06, and CAP-15 support text answers using the minimum context supplied for a request. | Owner consent, context selection, persistent memory, data storage, and truthfulness checks remain application responsibilities. |
| Productivity | CAP-01 and CAP-11 can support summaries and structured planning results. | Calendar/task access, live data, time-zone rules, permissions, and external changes require separate integrations and approvals. Offline behavior must be clearly bounded. |
| Voice and devices | CAP-14 covers future speech recognition and speech generation evaluation. CAP-02 and CAP-03 expose route and device-relevant limits. | Microphone permission, recording indicators, device background rules, and cross-device synchronization belong to client and platform design. |
| Automation and tools | CAP-11 and CAP-12 can make proposals easier to validate. CAP-06 and CAP-07 support safe failure reporting. | Model output is untrusted. Application authorization, previews, owner approval, idempotency, execution, and audit are not provider capabilities. |
| Email and messages | CAP-01 and CAP-11 can help summarize allowed content or prepare drafts. | Mailbox access, recipient handling, sending, social posting, and confirmation are separate integration workflows. No send or post permission is granted here. |
| Development and GitHub | CAP-01, CAP-03, CAP-11, and CAP-15 support explanation and structured assistance over bounded project context. | Repository access, code editing, tests, commits, and pushes need explicit application permissions and reviewable workflows. |

## Provider-neutral baseline and later evaluation

A candidate for the current text-assistant path must be evaluated for CAP-01 through CAP-10, CAP-15, and CAP-16. The provider abstraction should expose unsupported capabilities honestly. CAP-11 and CAP-12 are relevant to later structured workflows and tools. CAP-13 is optional for the current API because streaming was previously deferred. CAP-14 belongs to future voice planning and does not need to be implemented in the current text path.

The local inference evaluation using Ollama and Qwen3 0.6B is limited development evidence. It does not establish production suitability or complete provider capability coverage. Any hosted candidate requires current terms and data-setting review, privacy and security review, credential design, an explicit route policy, and a separate owner decision. No monthly spending limit is set, so no paid request or hosted test is authorized.

## P08-01 completion evidence

Mapped the six product areas and existing provider-neutral architecture to a capability list with required, future, and optional boundaries. Reviewed the existing request, route, error, cancellation, usage, and test contract. The list does not rank or select providers, add an account, enable a model, authorize paid use, process personal content, or change application code. P08-02 is next for current provider terms and data-setting review.
