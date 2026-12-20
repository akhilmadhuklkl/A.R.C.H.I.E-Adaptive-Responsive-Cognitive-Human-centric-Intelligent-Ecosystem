# Request Routing and Fallback Behavior

## Status

Phase 2 policy draft for the browser-first web app. It preserves the owner’s requirement that all in-scope assistant functions work both online and offline. Local inference runtime/model and hosted provider remain unselected.

## Route modes

| Mode | Eligible route | Required behavior |
|---|---|---|
| Offline | Local inference and locally available data only | Never contact a hosted model or third-party service. If local model/runtime or required local data is unavailable, report the request as unavailable with a recovery path.
| Online, local preferred | Local inference first; hosted route only if configured and explicitly permitted for this request | The owner can see which route will process the prompt. No silent transfer of conversation content to a hosted service.
| Online, hosted selected | Approved hosted provider | Use only after provider, privacy, credentials, and cost are approved. A hosted failure does not silently switch to another provider or paid route.

The precise user control for selecting a mode is a UI design choice. The route itself must be explicit and auditable before request dispatch.

## Decision flow

1. Determine the owner-selected mode and the requested capability. Do not infer permission to use a hosted route from network availability alone.
2. Check that the requested capability is supported in that mode, the route is ready, and any required local data/model is available.
3. If the route is unavailable, do not automatically switch route. Explain the reason and offer retry, mode change, or cancellation as appropriate.
4. If a mode change would send context to a hosted service, explain the data boundary and require the owner to choose that change before dispatch.
5. Bind the request to one route for its full lifecycle. A retry is a new explicit request and re-runs these checks.
6. Return route, completion state, normalized error, and usage information only when accurate.

## Failure matrix

| Condition | Required result | Prohibited behavior |
|---|---|---|
| Offline and local runtime unavailable | Show local service/model unavailable; allow retry or cancel. | Contact hosted provider.
| Offline and request needs unavailable live third-party data | Explain that the data is unavailable offline and offer a clearly bounded alternative if one exists. | Invent current data or pretend a cached value is live.
| Online but no hosted provider is configured | Continue on local route if available or report unavailable. | Create or enable a provider automatically.
| Local inference fails while online | Report the local failure. Offer a visible route change only if hosted use has been separately approved. | Send prompt/context to a hosted service automatically.
| Hosted provider fails or times out | Report failure and allow explicit retry on the same approved route or user-directed mode change. | Silently switch to another paid provider or claim the response completed.
| Connection changes during a request | Keep the request on its original route; report incomplete/unknown status and offer a new request. | Resume by transmitting prompt/context to a different route.
| Model is unavailable or does not support a capability | Explain which capability is unavailable in the selected route. | Claim feature parity based only on a shared UI.

## Feature parity interpretation

For each in-scope assistant feature, maintain a capability matrix showing online behavior, offline behavior, local data/model dependencies, and tests. “Feature parity” means the same user goal can be completed in both modes, with route-appropriate processing and truthful data freshness. Live third-party data cannot be presented as current while offline. If a feature depends on such data, it needs a validated cached/local behavior or must be excluded from the currently supported scope until a workable offline design exists.

## Security and privacy requirements

- Network availability is a transport fact, not permission to transmit data.
- Route and provider identifiers must not contain secrets or user content.
- Keep prompts, responses, and model tokens out of standard logs.
- Validate route selection and authorization in FastAPI, not only in the browser.
- Local service calls must be restricted to the expected local endpoint and tested against malicious-origin requests.
- Do not advertise full offline support until the capability matrix is tested on supported hardware and browsers.

## Verification cases

1. Disconnect network and verify prompts stay on the local route and produce no hosted-provider traffic.
2. Make local inference unavailable while online and verify the request fails locally until the owner explicitly selects an approved hosted route.
3. Change connectivity mid-request and verify no route migration occurs.
4. Test each in-scope feature in both modes and compare the expected user outcome.
5. Verify stale local/cached data is labeled with its age and is not described as live.
6. Test unsupported capability, cancellation, retry, and partial provider failure behavior.
