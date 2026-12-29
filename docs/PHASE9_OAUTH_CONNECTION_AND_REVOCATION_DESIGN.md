# Phase 9 OAuth connection and revocation design

**Task:** P09-04  
**Status:** Complete as a provider-neutral design record  
**Design date:** 2026-12-29  
**Phase:** Personal productivity

## Scope and current boundary

P09-02 selected A.R.C.H.I.E.-managed local tasks and reminders first. That initial target requires no OAuth or external account. This record defines the connection and disconnect shape for a future, separately approved Google service integration, with later calendar reading as the likely first external workflow. It does not create an OAuth client, choose a production redirect URI or client type, connect an account, or authorize personal-content use.

## Proposed connection flow

1. A user opens Integrations and chooses a named service. A.R.C.H.I.E. displays the exact purpose, data to be read or changed, requested scopes, and any effect on other Google connections before the user clicks Connect.
2. The trusted API creates a short-lived, one-use authorization transaction. Bind random `state` to the active local A.R.C.H.I.E. session, generate a PKCE verifier/challenge, store only the required transaction state, and reject expired, replayed, or mismatched callbacks.
3. Open Google authorization in the system browser using Google Identity Services' authorization-code model with PKCE. Do not use the legacy implicit flow or an embedded browser. Use an exact registered redirect URI and validate the callback origin and state. Request only scopes needed for the selected read workflow. Ask for additional scope incrementally when a later approved capability needs it.
4. The backend receives the authorization code and performs the code exchange. Keep client secrets, access tokens, and refresh tokens out of browser storage, URLs, user-visible errors, and logs. Verify the scopes actually granted before presenting the service as connected. If required scopes are denied, keep the integration disconnected and explain what feature is unavailable.
5. Persist a refresh token only if an approved workflow needs access after the current interactive session. Protect any stored refresh token with platform-appropriate encrypted credential storage. The repository currently has no verified durable OAuth-token store, so implementation must wait for that storage and recovery design. Keep short-lived access tokens in backend memory where practical.
6. Show the connected service, the specific permission set, last connection/refresh status, and a clear disconnect control. A Google connection is separate from A.R.C.H.I.E.'s local application session.

## Proposed disconnect and revocation flow

1. When the user selects Disconnect, immediately disable that service's local route and scheduled work so no new API call uses its credentials. Mark the connection unavailable while cleanup runs.
2. Remove the service's locally stored credential and any service cache according to the separately approved data-retention policy. Do not assume deleting a local token automatically revokes the Google grant.
3. If the user explicitly chooses provider revocation, have the backend call Google's revocation endpoint with the stored token. Never place the token in a browser URL or log it.
4. Google documents that revoking a token can revoke all scopes previously granted to the API project, including grants used by other clients. Therefore, the UI must distinguish **disconnect this service locally** from **revoke Google access for this app** and explain any cross-service effect before full revocation. Do not promise service-only provider revocation when the provider grant is broader.
5. Report the outcome truthfully. On successful revocation, confirm Google access was revoked and local credentials/caches were removed. If the provider request fails or times out, keep the local service disabled, delete the local credential, and state that provider-side revocation could not be confirmed. Offer Google's account-permissions page for manual review.
6. Handle later invalidation or expiration as disconnected/unavailable, stop retry loops, and require the user to reconnect through the same explicit consent flow.

## Failure and safety cases

| Case | Required behavior |
| --- | --- |
| User cancels or denies consent | Do not create a connected state or retain any token.
| Missing required scope | Keep the integration disabled and identify the missing capability without guessing or silently requesting broader scope.
| State mismatch, expired transaction, or replay | Reject the callback, discard transaction state, and record only content-free diagnostic metadata.
| Code exchange or token refresh failure | Return a normalized error; do not log secrets or make an unauthorized retry loop.
| Token expiration or provider-side revocation | Disable the affected integration and ask the user to reconnect if needed.
| Local disconnect succeeds but provider revocation fails | Keep local access disabled and removed; clearly say provider revocation is unconfirmed.
| Full Google grant revocation affects other services | Warn before the revocation and list the other enabled Google integrations that may be affected.

## Implementation prerequisites

- Select the exact external service and operation, then confirm each required scope against the API methods used.
- Decide whether the web app is local-only or hosted before choosing OAuth client type, redirect URI, credential storage, and consent-screen configuration.
- Implement a protected token store, backup/recovery behavior, expiry handling, and deletion evidence. Do not store tokens in localStorage, ordinary session storage, or logs.
- Verify redirect/origin handling, PKCE, state binding, callback replay rejection, scope denial, connection status, local disconnect, provider revocation, revocation failure, and cross-service grant effects with synthetic OAuth responses.
- Complete Google's app verification and any other required provider review before public production access to user data.
- Keep account connections and personal-content use disabled until their existing project release gates are cleared.

## Official references reviewed

- [Google Identity Services authorization-code model](https://developers.google.com/identity/oauth2/web/guides/use-code-model)
- [Google OAuth 2.0 best practices](https://developers.google.com/identity/protocols/oauth2/resources/best-practices)
- [Google OAuth 2.0 web-server flow](https://developers.google.com/identity/protocols/oauth2/web-server)
- [Google token revocation](https://developers.google.com/identity/protocols/oauth2/javascript-implicit-flow#tokenrevoke)

## Completion record

P09-04 is complete as a provider-neutral design. No OAuth credentials, client, account, token, service connection, live request, or personal content was used. P09-05 is next and should keep read and write capabilities separate.
