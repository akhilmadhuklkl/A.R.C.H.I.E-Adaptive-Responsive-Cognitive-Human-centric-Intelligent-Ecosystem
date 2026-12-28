# Phase 8 rate-limit and quota policy

**Task:** P08-08  
**Status:** Defined for the current local API and local inference adapter  
**Hosted provider quota:** Unknown and not configured  
**Paid use:** Not authorized

## Two independent rate-limit sources

A.R.C.H.I.E. distinguishes its own API request throttle from a provider-returned rate limit. Both may return HTTP 429, but they describe different limits and must not be reported as provider quota or spending information interchangeably.

| Source | Current behavior | Meaning and limitation |
| --- | --- | --- |
| A.R.C.H.I.E. API middleware | 120 requests per client IP in a 60-second sliding window by default. Configurable bounds are validated in API settings. It covers `/api/v1/*` routes. | Process-local in-memory request throttling. State resets when the process restarts and is not shared across multiple workers or hosts. It is a local abuse/concurrency guard, not a distributed production quota or billing control. |
| Local Ollama response | HTTP 429 is normalized as `rate_limited`. A numeric `Retry-After` value from 1 through 3600 seconds is preserved. Other values are ignored. | Provider/runtime supplied wait guidance only. It does not identify a monthly quota, remaining capacity, billing amount, or a guaranteed availability time. |

## Response and retry rules

- API-throttle rejection returns a safe `rate_limited` error and a `Retry-After` duration based on the oldest request in the current window.
- A local provider 429 returns the same normalized error category. Its valid numeric `Retry-After` value is carried through.
- Neither source starts an automatic timer, retries an inference request, or changes the selected route. A user-requested retry is a new authenticated API attempt and can cause additional provider work.
- No provider-supplied header is copied without validation. HTTP-date values, zero, negative, excessive, or malformed values are omitted.
- Timeout, cancellation, app throttle, and provider 429 are separate conditions. A request throttle does not prove provider capacity, and provider 429 does not reveal the app’s remaining request budget.

## Quota and cost boundaries

The current local Ollama path has no hosted billing quota. The app’s configured maximum output-token count is a request bound, not a cost limit. The API currently has no token-per-day budget, provider spend cap, or monthly spending limit. No hosted provider quota or cost amount is available to report.

Before a hosted adapter is enabled, its exact account/project quota units, provider rate-limit headers, reset semantics, usage reporting, hard spending controls, and treatment of unknown outcomes need separate verification. A local middleware limit cannot substitute for those controls. No hosted request or paid use is authorized by this policy.

## Verification

The focused throttle, provider-limit, and response-route tests passed 48 tests. The full API suite passed 175 tests, and Ruff passed for the affected tests and service code. Tests verify the API middleware returns a normalized 429 with a bounded `Retry-After`, the provider adapter accepts only a bounded numeric retry delay, and a synthetic local provider 429 causes exactly one request with no automatic replay. No live provider quota or personal content is used. The in-memory throttle is not a production-scale distributed rate-limiting guarantee.
