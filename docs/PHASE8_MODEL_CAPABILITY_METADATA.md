# Phase 8 model capability metadata

**Task:** P08-06  
**Status:** Complete for the current local Ollama evaluation adapter  
**Provider selection:** No new provider selected  
**Metadata exposure:** Internal typed data only, with no new HTTP endpoint

## Purpose

Model metadata must describe what the current adapter can do, distinguish application configuration from model limits, and show where the evidence comes from. A configured number is not automatically a model guarantee. Unknown values remain unknown until a source or test verifies them.

The API now defines typed capability claims with three states: `supported`, `unsupported`, and `unknown`. Each claim includes an evidence category. The current metadata builder reads the configured model tag and output-token setting. It does not contact Ollama, inspect model files, load a model, or make a hosted request.

## Current local model metadata

| Field | Current value | Meaning and evidence |
| --- | --- | --- |
| Provider | `ollama` | The only configured provider identifier from P08-04. |
| Model identifier | The configured Ollama tag, currently `qwen3:0.6b` by default | A configuration label. It does not attest to a particular downloaded digest or runtime build. |
| Processing route | `local` | The selected provider is the configured loopback Ollama service. |
| Text generation | Supported | The API adapter has completed synthetic service tests and a local development smoke test. This is limited development evidence. |
| Model context limit | Unknown (`null`) | No verified model manifest or provider report is recorded in this task. |
| Configured context size | 4096 tokens | The request setting used by the current adapter. It is not a claim that every model tag can accept this context. |
| Model maximum output | Unknown (`null`) | No model-specific maximum is asserted. |
| Configured output ceiling | 512 tokens by default, bounded by API configuration | This is A.R.C.H.I.E.’s request ceiling. It is not the model’s maximum. |
| Structured output | Unsupported by the current adapter | The current response path does not request or validate a structured schema. |
| Streaming | Unsupported by the current API path | Requests are non-streaming. |
| Client cancellation | Supported | API tests verify cancellation of the local HTTP client request after browser disconnect. |
| Provider-side cancellation | Unknown | Closing the local request does not prove model computation stopped. |
| Audio input and output | Unsupported by the current adapter | Voice capabilities are outside the current text path. |

## Implementation and safety rules

`ModelCapabilityMetadata` and `CapabilityClaim` are immutable, extra-field-forbidden Pydantic schemas. `describe_configured_model` builds the current metadata from validated API settings. No prompt, response, credential, account detail, or user content is included.

Consumers must preserve the difference between a configured limit and a model-reported limit. They must not replace `unknown` with `unsupported` or `supported` based on assumptions. Provider/model version or digest, exact context capacity, model maximum output, and provider-side cancellation behavior remain unverified.

The metadata is not exposed as a readiness claim. P08-09 covers provider health/readiness behavior. This task does not select a production model, create a hosted integration, change routing, or establish feature parity.

## Verification

The focused metadata tests passed 3 tests, the complete API suite passed 173 tests, and Ruff passed for the new metadata code and tests. The tests verify default and changed model configuration, the difference between configured and unknown limits, the current adapter capability states, and rejection of invalid metadata claims. The metadata builder is pure and performs no provider or network calls.
