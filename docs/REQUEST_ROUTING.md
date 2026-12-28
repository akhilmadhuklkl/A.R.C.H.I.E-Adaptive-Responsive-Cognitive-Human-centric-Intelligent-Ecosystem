# Request Routing and Fallback Behavior

## Status

Phase 8 P08-05 implementation and P08-11 fallback policy for the current browser-first API. The current supported inference provider is local Ollama for development/evaluation only. Hosted provider selection is unavailable. This policy does not claim product-wide online/offline feature parity. See [`PHASE8_MODEL_FALLBACK_RULES.md`](PHASE8_MODEL_FALLBACK_RULES.md) for current behavior and future fallback requirements.

## Route modes

| Mode | Eligible route | Required behavior |
|---|---|---|
| Offline (`offline_local`) | Local Ollama only when inference is enabled | Use the configured loopback service. If disabled or unavailable, return unavailable. Never contact a hosted model. |
| Online, local preferred (`online_local_preferred`) | Local Ollama only in the current implementation | Use the same local provider. A local failure returns unavailable. Network connectivity does not change the selection. |
| Online, hosted selected (`online_hosted_selected`) | None currently | Return unavailable before provider dispatch because hosted use is not configured or authorized. |

The request must declare a route mode. FastAPI selection rules are centralized in `archie_api.provider_selection.select_provider`. The current policy returns local Ollama only when inference is enabled and the route mode is `offline_local` or `online_local_preferred`. It returns no provider for `online_hosted_selected`.

## Decision flow

1. Read the explicit route mode from the validated request. Network availability is not permission to use a hosted route.
2. Select local Ollama only when inference is enabled and the mode is `offline_local` or `online_local_preferred`.
3. Return unavailable for `online_hosted_selected` because no hosted selection is configured or authorized.
4. If the local route is unavailable, return unavailable. Do not retry on another provider or change routes.
5. Keep each request bound to its selected local route for the full lifecycle. A new request repeats selection from its own explicit route mode.
6. Return the requested route mode and completion metadata. Report usage only when accurate.

## Failure matrix

| Condition | Required result | Prohibited behavior |
|---|---|---|
| Offline and local runtime unavailable | Show local service/model unavailable; allow retry or cancel. | Contact a hosted provider. |
| Offline and request needs unavailable live third-party data | Explain that the data is unavailable offline and offer a clearly bounded alternative if one exists. | Invent current data or pretend a cached value is live. |
| Hosted-selected mode while hosted support is unconfigured | Return unavailable before provider dispatch. | Send the request to local Ollama under a different mode or contact a hosted provider. |
| Local inference fails in either local mode | Report the local failure. A retry is a new request on the same selected local route. | Silently send prompt/context to a hosted service or switch providers. |
| Connection changes during a request | Keep the request on its selected local route; report incomplete/unknown status and offer a new request. | Resume by transmitting prompt/context to a different route. |
| Model is unavailable or does not support a capability | Explain which capability is unavailable in the selected route. | Claim feature parity based only on a shared UI. |

## Feature parity interpretation

For each in-scope assistant feature, maintain a capability matrix showing online behavior, offline behavior, local data/model dependencies, and tests. “Feature parity” means the same user goal can be completed in both modes, with route-appropriate processing and truthful data freshness. Live third-party data cannot be presented as current while offline. If a feature depends on such data, it needs a validated cached/local behavior or must be excluded from the currently supported scope until a workable offline design exists.

## Security and privacy requirements

- Network availability is a transport fact, not permission to transmit data.
- Route and provider identifiers must not contain secrets or user content.
- Keep prompts, responses, and model tokens out of standard logs.
- Validate route selection and authorization in FastAPI, not only in the browser.
- Local service calls must be restricted to the expected local endpoint and tested against malicious-origin requests.
- Do not advertise full offline support until the capability matrix is tested on supported hardware and browsers.

## Timeout and retry boundary

P08-07 applies one total deadline to the asynchronous FastAPI inference request. The current route sends no automatic retry and never changes provider after dispatch. `Retry-After` is returned as user guidance only. A timeout or disconnect does not confirm that Ollama stopped computation. The synchronous compatibility method has a per-socket-operation timeout and is not used by the configured API response path. See [`PHASE8_TIMEOUT_AND_RETRY_POLICY.md`](PHASE8_TIMEOUT_AND_RETRY_POLICY.md).

## P08-05 verification evidence

Automated tests confirm that both explicit local modes select the configured Ollama service, that a hosted-selected mode returns unavailable without dispatch, and that a disabled local service returns unavailable. Existing tests also confirm that local failures do not retry or reroute. The complete API suite passed 170 tests, and Ruff passed for the selection module and affected service tests. These are synthetic service tests. They do not establish whole-machine offline behavior or feature parity.

## P08-11 fallback policy

P08-11 defines the current behavior as no automatic model, provider, or route fallback. Hosted-selected requests fail before provider dispatch. Local 503, connection failure, timeout, and rate-limit responses do not trigger another request. Any future fallback requires explicit owner-approved allowlists and route scope, compatibility checks, pre-dispatch selection, truthful actual-provider reporting, cost/quota authorization, and tests. A prompt or context cannot be replayed to a new target after dispatch or uncertain completion. Synthetic enforcement tests and the full suite evidence are recorded in `PHASE8_MODEL_FALLBACK_RULES.md` and `PROGRESS.md`.

## Verification cases

1. Disconnect network and verify prompts stay on the local route and produce no hosted-provider traffic.
2. Make local inference unavailable while online and verify the request fails locally. A hosted route remains unavailable until separately reviewed, authorized, and implemented.
3. Change connectivity mid-request and verify no route migration occurs.
4. Test each in-scope feature in both modes and compare the expected user outcome.
5. Verify stale local/cached data is labeled with its age and is not described as live.
6. Test unsupported capability, cancellation, retry, and partial provider failure behavior.
