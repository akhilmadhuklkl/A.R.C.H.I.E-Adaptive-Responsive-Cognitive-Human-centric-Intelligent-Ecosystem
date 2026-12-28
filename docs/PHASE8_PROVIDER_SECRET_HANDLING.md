# Phase 8 provider secret handling

**Task:** P08-14  
**Status:** Current local configuration, logging, and error paths reviewed and hardened  
**Hosted provider credentials:** Not configured

## Current state

The API currently has no provider API-key field. Ollama is called through the configured loopback endpoint and does not use a hosted account in this project. The committed environment example contains only non-secret local values, and `.gitignore` excludes local `.env` files and common credential files.

P08-14 does not add a hosted provider, key, credential store, or account. It hardens the existing paths so a rejected secret-like configuration value or upstream diagnostic is less likely to be exposed by routine error reporting.

## Controls and findings

- `SafeJsonFormatter` serializes an allowlist of request metadata and omits log messages, arbitrary record fields, and exception information. Request and response content, bearer tokens, and provider keys are not on the allowlist.
- API error responses use fixed messages and do not include exception text or provider response bodies.
- Provider exceptions are translated to safe application errors with suppressed exception chaining, so normal traceback formatting does not include the upstream diagnostic.
- `ApiSettings` uses `hide_input_in_errors=True`. This hides rejected values from the usual string representation of a Pydantic settings validation error.
- Pydantic’s structured `ValidationError.errors()` includes raw input values by default. Do not log that result or serialize it into client errors. If structured validation details are ever needed for a safe diagnostic, use `errors(include_input=False)` and review any custom validator context separately.
- Future provider credentials must use a secret-aware type such as Pydantic `SecretStr`, remain server-side, and must never be interpolated into URLs, exceptions, logs, test snapshots, or response bodies. Secret access should be restricted to the adapter boundary.

## Verification

Synthetic tests place fake provider keys in settings failures, log messages/arguments/extra fields, exception data, and provider HTTP-error reasons. They verify that ordinary error strings, standard traceback rendering, formatted API logs, and normalized HTTP error responses do not reveal the fake values. A test also documents that raw Pydantic `errors()` includes input while `errors(include_input=False)` omits it. No real credential, provider account, or network call was used.

## Remaining boundary

These checks cover the current local development API. They do not establish production secret storage, secret rotation, process-memory isolation, deployment log retention, or a hosted adapter’s credential behavior. Those controls require a named provider, deployment design, and separate security review before any credential is configured.
