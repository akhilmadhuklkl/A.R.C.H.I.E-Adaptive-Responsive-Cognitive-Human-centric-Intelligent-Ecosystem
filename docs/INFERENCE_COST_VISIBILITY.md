# Inference Cost Visibility

## Current v0.1 boundary

A.R.C.H.I.E. currently permits only explicitly selected local Ollama inference. It has no hosted-provider adapter, provider credentials, provider billing account, or paid inference route. The API therefore has no provider charge to calculate or display for the current route. Local token and model-duration metrics are operational measurements, not currency amounts.

The interface and API must describe this accurately as **local inference, with no provider charge tracked**. Do not label local inference “free.” This project does not measure electricity, hardware purchase or depreciation, network service, or other workstation operating costs. No monthly spending limit is set, and that does not authorize paid providers or infrastructure.

## Current reporting contract

- Continue returning provider-reported input/output token counts and model duration when available, as defined in the response metadata contract.
- Do not synthesize a monetary amount from local token counts.
- Do not log or persist prompt/response content for cost reporting.
- Keep hosted routes refused and prevent local failures from triggering a paid fallback.
- When the route is local, report the route and available operational usage only. Avoid displaying a zero-dollar price that could imply all operating costs are zero.

## Gate for future hosted cost estimates

Before any hosted route is enabled, select a provider and review its pricing, data handling, retention, billing units, currency, and any cached-input, tool, image, audio, or regional charges that apply. Obtain owner approval for the concrete route and spending controls before paid calls are possible.

For an approved hosted provider, a later cost-visibility implementation should:

1. Use provider-reported billable usage and the applicable official price schedule. Record the pricing source and effective date with the implementation evidence.
2. Show a clearly labeled estimate, currency, route/provider, usage basis, and whether the value is per request or aggregated for a stated period.
3. Distinguish unavailable usage/pricing from a zero charge. Never silently substitute a guessed amount.
4. Keep personal prompt and response content out of cost telemetry. Retain only the minimum request metadata and usage required by the approved retention policy.
5. Add tests for missing usage, price changes, rounding, currency, retries, and route changes. Any configured spend cap must be enforced before dispatch or by a provider control, and its limitations must be clear.

## Verification and status

Current verification is structural. Tests confirm hosted routing is refused and local response usage metrics are reported when valid provider counters are present. There is no paid request or currency calculation in the current application. A hosted price comparison, user-facing cost display, and spending cap remain gated until a provider and its cost/data controls are approved.
