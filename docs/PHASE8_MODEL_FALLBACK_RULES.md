# Phase 8 model fallback rules

**Task:** P08-11  
**Status:** Defined and tested for the current local-only provider path  
**Current fallback behavior:** None

## Current behavior

A request is bound to the route mode it explicitly selected. `offline_local` uses only configured local Ollama. `online_local_preferred` also uses only configured local Ollama in the current implementation. `online_hosted_selected` returns unavailable before any provider request because hosted inference is not configured or authorized. Local model or provider failure returns a safe unavailable or error result. There is no automatic model switch, provider switch, retry, or route migration.

This is intentionally a no-fallback policy for the current build. Network availability does not grant permission to send a prompt to another route. An owner-initiated retry is a new request and passes route selection again.

## Requirements before a future fallback can be enabled

Any future fallback must be separately implemented and reviewed. It may be considered only when every condition below is met.

1. The owner has explicitly enabled the exact fallback policy, including its allowed model/provider identifiers and the route on which it may operate.
2. The fallback remains within the selected processing boundary. `offline_local` must stay on-device/local. `online_local_preferred` must stay local unless the owner starts a new request that explicitly selects an authorized hosted route.
3. The fallback target is configured, allowlisted, healthy, and validated for the request’s required capability, limits, privacy classification, and data-retention rules before dispatch.
4. The system selects the fallback before prompt/context dispatch. A timeout, disconnect, malformed response, provider error, or uncertain completion after dispatch must not cause replay to another model or provider.
5. The user is told which model/provider and route will process the request before any newly authorized route can receive data. The response identifies the actual model/provider used and safely reports a fallback event.
6. Cost and quota behavior is known and authorized for the selected target. No fallback may bypass a spending limit, quota policy, account policy, or route permission.
7. Automated tests prove route isolation, no duplicate dispatch, capability compatibility, safe failure behavior, and truthful response metadata before release.

If any condition is unknown, unavailable, or unverified, the request fails closed and the selected route stays unchanged. Capability or availability fallback is not a safety or authorization decision and cannot be granted by model output.

## Verification

Synthetic tests verify that a hosted-selected request does not instantiate or call a provider, local HTTP 503 and connection failures result in only one local attempt, rate limits do not trigger retries, and timeouts do not trigger replay. These tests confirm current no-fallback behavior only. They do not implement a model switch or authorize a hosted provider.

## Dependencies and boundaries

P08-03 defines the adapter contract. P08-05 binds a request to the explicit route. P08-06 provides capability metadata. P08-07 and P08-08 define timeout, retry, rate-limit, and quota boundaries. P08-10 defines response usage/cost provenance. This policy builds on those completed tasks. A future fallback implementation still depends on an owner-approved provider/model allowlist, privacy/security review, provider configuration, relevant cost controls, and end-to-end tests. Hosted provider and paid use remain unauthorized. Personal-content use remains NO-GO under the separate Phase 7 gate.
