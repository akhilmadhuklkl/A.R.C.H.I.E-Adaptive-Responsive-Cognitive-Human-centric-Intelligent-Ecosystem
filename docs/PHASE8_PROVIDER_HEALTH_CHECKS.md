# Phase 8 provider health checks

**Task:** P08-09  
**Status:** Implemented for configured local Ollama  
**Probe:** Content-free loopback request, bounded to 2 seconds and 256 KiB

## Probe behavior

When local inference is disabled, health is `not_configured` and no provider request is made. When enabled, the API sends an HTTP GET to the configured loopback Ollama `/api/tags` endpoint. Ollama documents this endpoint for listing local models. The probe sends no prompt, conversation, user data, or credentials. It disables environment proxy use and redirect following, validates the response size, and applies a 2-second timeout.

The API checks the returned model list in memory for the configured model tag, then discards the response. It does not return model names or provider response text. `available` means the local service responded successfully and listed the configured model tag. It does not prove that model loading, generation quality, hardware capacity, or future requests will succeed.

## Readiness states

| State | Meaning |
| --- | --- |
| `not_configured` | Inference is disabled. No health probe is sent. |
| `available` | The local endpoint returned a valid model-list response containing the configured model tag. |
| `model_unavailable` | The endpoint responded with a valid model list that did not contain the configured tag. |
| `unavailable` | Connection or timeout failure, non-success HTTP status, invalid response shape, invalid JSON, or response larger than the probe bound. |

`/ready` and `/api/v1/status` report the inference state separately from API-process readiness. The API process may report ready while the inference check reports `unavailable` or `model_unavailable`. The health result is an observation at check time, not a promise that inference will succeed.

## Safety and operational limits

- The configured Ollama URL is validated as an HTTP loopback origin. The probe cannot select a hosted route.
- The probe is independent of model generation and does not load or warm the model.
- Probe errors are converted to safe states without returning raw response bodies, model lists, stack traces, or endpoint details.
- Each readiness evaluation performs a new bounded check while inference is enabled. The versioned status route is subject to the API request throttle.
- This check is not an offline-parity test, model-quality test, provider account check, or health guarantee for future use.
- Hosted health checks remain unavailable until a hosted provider is separately selected, reviewed, and authorized.

## Verification

Synthetic loopback tests cover the configured-model-present, model-missing, non-success status, inference-disabled, and timeout cases. Tests verify the GET method and path and confirm no request body is sent. The focused health suite passed 5 tests, the complete API suite passed 180 tests, and Ruff passed for the changed health code and tests. No real Ollama instance or hosted provider was contacted by the tests.

## Reference

Ollama documents `GET /api/tags` for listing models on the local server in its [List models API reference](https://docs.ollama.com/api/tags).
