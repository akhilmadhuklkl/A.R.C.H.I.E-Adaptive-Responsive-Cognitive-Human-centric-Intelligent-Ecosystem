# Phase 8 provider configuration validation

**Task:** P08-04  
**Status:** Complete for the currently configured local provider  
**Implementation:** API settings and tests updated  
**Provider selection:** No new provider selected

## Purpose and scope

The FastAPI settings now identify the current inference provider explicitly. `ARCHIE_INFERENCE_PROVIDER` accepts only `ollama`, which is the local development and evaluation provider already represented by the API settings. A different value, including a hosted-provider name, fails configuration validation during settings loading. This prevents a misspelled or unsupported provider value from being silently treated as the current local provider.

The existing Ollama-specific settings remain validated. Its base URL must be a plain HTTP loopback origin with no credentials, path, query, or fragment. Its model setting must be a bounded local tag and rejects cloud-style tags. Inference remains disabled by default. Selecting the provider identifier does not enable inference or establish that Ollama is running.

## Configuration behavior

| Setting | Accepted current behavior | Rejected behavior |
| --- | --- | --- |
| `ARCHIE_INFERENCE_PROVIDER` | `ollama` | Unknown or hosted provider names, including `openai`, `anthropic`, `gemini`, `ollama-cloud`, and `hosted` |
| `ARCHIE_OLLAMA_BASE_URL` | Plain HTTP loopback origin, such as the documented local default | Non-loopback host, HTTPS, embedded credentials, endpoint path, query, or fragment |
| `ARCHIE_OLLAMA_MODEL` | Bounded local model tag | Empty, overlong, path-like, invalid-character, or cloud-style tag |
| `ARCHIE_INFERENCE_ENABLED` | `false` by default, with explicit opt-in retained | Provider identifier alone never enables inference |

These settings do not contain an API key, hosted endpoint, secret reference, account identifier, spending limit, or routing policy. The browser does not receive provider settings. No provider request or network health probe is made during settings validation.

## Verification

The focused settings suite passed 41 tests, the complete API suite passed 164 tests, and Ruff passed for the changed settings and test files. Tests verify the default provider, accepted `ollama` value, rejection of unsupported provider names, and the existing URL, model, timeout, and output-token validation. The committed `.env.example` identifies `ollama` and retains inference disabled by default. The settings implementation and tests do not contact Ollama or any hosted service.

## Boundaries and next work

P08-04 validates configuration identity and values for the provider currently represented by the code. It does not add a hosted provider, credentials, provider selection policy, route switching, retries, cost controls, or account access. Future provider support must add an explicit provider-specific configuration model and tests after terms, secret storage, privacy, security, and spending decisions are reviewed. P08-05 is next for provider selection policy. Personal-content use remains blocked by the separate Phase 7 gate.

P08-14 later adds `hide_input_in_errors=True` to the current settings model and records the distinction between sanitized exception strings and `ValidationError.errors()` in [`PHASE8_PROVIDER_SECRET_HANDLING.md`](PHASE8_PROVIDER_SECRET_HANDLING.md). No provider key is introduced.
