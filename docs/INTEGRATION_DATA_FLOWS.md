# External Integration Data Flows

## Status and boundary

Phase 2 planning model for future integrations. No external account is connected or authorized in v0.1. The owner-confirmed app inventory identifies services for later workflow planning, not approved data flows.

## Standard flow

1. Owner selects one specific workflow and service.
2. A service adapter is registered with the minimum read or write capability needed. Unknown tools are denied.
3. Owner reviews the data requested, purpose, route, permissions, and any provider/deployment boundary, then grants the specific scope.
4. FastAPI validates session, grant, scope, resource, and route before calling the adapter.
5. The adapter retrieves or prepares only the requested data. Retrieved content is labeled as external/untrusted and cannot change permissions or system instructions.
6. The assistant returns a result with source and freshness where available. Drafts remain drafts.
7. For a write, show exact target and effect and require immediate confirmation. Revalidate authorization before execution.
8. Report success, failure, or partial/unknown outcome accurately. Revoke and disconnect controls must invalidate access where the provider supports it.
9. Store only necessary, content-free operational evidence. Do not persist source content or conversation history by default.

## Generic data-flow shapes

| Flow | Direction | Data boundary | Minimum safeguards |
|---|---|---|---|
| Read and summarize | External service → adapter → approved context projection → model route → owner | Source data enters A.R.C.H.I.E. and possibly the selected model provider. | Narrow read scope, source/recency display, minimize fields, handle stale/partial data, review provider handling.
| Draft or prepare | Owner request + approved source → model → draft shown to owner | Draft may contain personal/service data but does not modify the service. | Keep draft ephemeral by default, identify recipient/target, allow edit/discard.
| Consequential write | Owner-confirmed draft → adapter → external service → result | Data leaves A.R.C.H.I.E. and may create an irreversible or consequential change. | Preview, exact confirmation, permission recheck, idempotency/duplicate protection, outcome verification.
| Disconnect/revoke | Owner → permission manager → adapter/provider | Credential/token validity and local grant state change. | Clear local credential references, revoke remotely where supported, fail closed afterward, explain remaining provider-side data.

## Owner-listed services and candidate data shapes

| Service group | Possible later read/prepare flow | Write/offline cautions
|---|---|---|
| Gmail, WhatsApp, Instagram, X | Search, summarize, or draft a response after a specific workflow and supported access method are validated. | Sending or publishing is a separate write grant and confirmation. Live inbox/feed data is unavailable offline without an approved cached/local dataset.
| Google Calendar | Read events, summarize schedule, prepare a proposed event/change. | Creating/updating events is a write. Offline copies may be stale and must be labeled.
| Spotify | Read playback/library context or prepare a playback choice if a supported interface exists. | Control actions need their own scope. Streaming/catalog data depends on connectivity unless locally downloaded and supported.
| Strava | Read permitted activity data and prepare summaries. | Health/activity details are sensitive. New activity/service data is not live offline.
| Zomato, BookMyShow | Search/discovery and prepare a selection if supported by the service interface. | Ordering, purchase, booking, or payment needs explicit confirmation. Live availability and prices cannot be assumed offline.
| GitHub | Read project/repository information and propose reviewable changes. | Repository writes/pushes require scope and confirmation. Offline repository data may be local and out of date.

These are workflow categories only. They make no claim that an official API, permission, or supported integration is available for a particular service. Validate current service rules when the owner chooses an actual workflow.

## Online/offline policy

- Offline requests may use only authorized local data and local inference.
- Do not contact a live third-party service in offline mode.
- A cached dataset requires explicit design: source, consent, sensitivity, encryption, freshness timestamp, retention, deletion, and sync/conflict behavior.
- Never present cached data as live. Explain when a workflow cannot be completed offline.
- Do not queue consequential writes for automatic execution after reconnect unless a later, separately approved design defines confirmation at execution time.
- No silent fallback from local to hosted processing. Follow `REQUEST_ROUTING.md`.

## Open design inputs

- One concrete owner-approved workflow per service before adapter design.
- Current provider/API availability, terms, scopes, rate limits, and revocation support.
- Whether cached data is necessary for any offline workflow and how freshness is shown.
- Where credentials are held for local and remote modes.
- Which data can be sent to local/hosted model routes and how long any adapter cache lives.
