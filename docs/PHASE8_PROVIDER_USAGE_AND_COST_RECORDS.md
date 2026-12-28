# Phase 8 provider usage and cost records

**Task:** P08-10  
**Status:** Implemented for the current local Ollama response path  
**Persistence:** None. Metrics are returned with the response only.

## What the API reports

Assistant responses include a provider identifier and a usage status. Input and output token counts are included only when Ollama supplies valid non-negative integer counters. The status is `complete` when both counters are present, `partial` when only one is present, and `unavailable` when neither is present. A missing counter is never converted to zero.

When both counts exist, `total_tokens` is their sum and `total_tokens_basis` is `derived`. The API does not present this sum as a separately provider-reported total. When either count is missing, the total is omitted. Model duration is returned only when the provider returns a valid duration value.

`cost_status` is `unavailable` for local Ollama and `cost` is null. This means no monetary amount was supplied or calculated. It does not mean that the request cost zero. The schema can represent a future provider-reported or estimated amount with an explicit basis and three-letter uppercase currency code. An estimate must be labeled as an estimate. No cost estimator or hosted adapter is enabled by this task.

## Data handling boundaries

- Metrics are part of the immediate response and are not written to a usage table, file, audit log, or analytics store.
- Prompt text, response text, and provider payloads are not copied into a usage record.
- This task adds no spending cap, billing control, monthly budget, or provider account.
- Local Ollama usage counters are operational response metadata, not a hosted invoice or billing guarantee.
- Hosted usage and cost reporting requires a separately reviewed provider adapter, current provider semantics, and owner authorization before any paid call.

## Verification

Synthetic adapter tests verify complete, partial, and missing token counters, derived totals, and unavailable local cost. Schema tests verify explicit reported and estimated cost bases, reject invalid currencies and negative amounts, and prevent an unavailable cost from carrying a zero amount. The focused API test selection passed 60 tests. The complete API suite passed 189 tests, and Ruff passed for the changed API code and tests. No real Ollama server, hosted provider, personal content, or paid request was used.
