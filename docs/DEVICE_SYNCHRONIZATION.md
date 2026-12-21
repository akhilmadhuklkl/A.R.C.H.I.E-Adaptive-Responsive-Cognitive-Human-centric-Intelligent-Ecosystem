# Device Synchronization Approach

## Status

Phase 2 policy proposal. The first client is browser-based web. Later platforms may include mobile, tablet, and watch. v0.1 has no persistent conversation history or personal-memory store, so it has no conversation content to synchronize. No cloud sync service or database is selected.

## Data-category policy

| Data | v0.1 sync policy | Later-platform considerations |
|---|---|---|
| Active conversation turns | Do not sync or persist across browser sessions/devices. | Cross-device conversation continuation would change the memory/privacy boundary and needs separate owner approval.
| User profile/personal memory | Not implemented; no sync. | Requires explicit memory model, consent, inspect/edit/delete/export, encryption, retention, and revocation design.
| App preferences | Keep minimum preferences local and non-sensitive where required. Do not sync by default. | If cross-device preferences are requested, document which fields, account binding, conflict behavior, and deletion.
| Model/runtime and model files | Install/download per device as a software artifact, not as conversation data. | Confirm hardware compatibility, license, version, integrity check, disk capacity, and update/rollback process per device.
| Integration credentials/grants | No integrations in v0.1. Never copy credentials between devices by exporting client storage. | Each device/session must authenticate and receive narrowly scoped authorization. Revocation and reauthorization need design.
| Operational diagnostics | No conversation content. Keep only approved minimal metadata. | Define retention and access control before multi-device operations.
| Pending external actions | None in v0.1. Never synchronize an unconfirmed action for later automatic execution. | Any future deferred action requires explicit design and confirmation at execution time.

## Online/offline consistency

- The same active conversation is owned by one browser session in v0.1. A second browser/device starts a separate empty conversation.
- Reset, logout, or session expiry clears that session’s app-managed context. It does not delete provider-side records.
- The browser’s offline app shell and model artifacts may be cached only under explicit, tested asset policies. Prompt/response bodies must not enter a service-worker cache.
- Model version/config should be visible in diagnostics without user content. Different devices may require different model artifacts; do not assume a single model binary can be shared.
- If future settings or memory sync is introduced, define conflict resolution, encryption, data freshness, deletion propagation, and behavior when devices reconnect after long offline periods.

## Later sync architecture options

1. **No sync:** Each device maintains its own local settings and sessions. Lowest shared-data risk, but the user configures devices separately.
2. **Settings-only sync:** Authenticated service synchronizes an explicit allow-list of preferences. Conversation content and memory remain local/absent. Requires conflict and deletion rules.
3. **Encrypted user-data sync:** A future opt-in service synchronizes approved memory or other data. Requires key management, recovery, revocation, backup/deletion, and threat analysis. Not appropriate to add implicitly.

## Recommendation for current scope

Use **no cross-device user-data sync in v0.1**. Keep each active conversation session isolated and ephemeral. Download and verify any local model artifact separately for each supported device. Revisit settings-only sync when a real multi-device workflow is selected.

## Verification cases

1. Opening a second browser/device does not restore or expose another session’s conversation.
2. Reset or logout in one session does not disclose another session’s context and does clear its own app-managed context.
3. Offline service-worker operation never caches prompt/response bodies.
4. Model assets are versioned and integrity-checked before use, and incompatible devices receive a clear message.
5. Future sync, if approved, correctly resolves offline edits, revocations, and deletion after reconnect.
