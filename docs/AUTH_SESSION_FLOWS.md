# Authentication and Session Flows

## Status

Phase 2 design proposal for the browser-first application. The final hosting model and authentication provider are not selected. This document distinguishes identity/authentication from the temporary conversation session.

## Concepts

- **Authentication** establishes who may use an application instance. A local single-user process may rely on the operating-system account and local access controls, while any remotely reachable service requires an explicit access-control design.
- **Application session** represents a browser connection to a local or remote API. It must be isolated from other sessions if multiple sessions are supported.
- **Conversation session** holds the active conversation context and is temporary. Reset ends it and removes app-managed context. It must not become persistent personal memory in v0.1.

## Proposed flows

### Local/offline mode

1. Owner opens the installed/cached browser app and starts or connects to the local A.R.C.H.I.E. service using a deliberately configured local endpoint.
2. App verifies that the endpoint is the expected local service and reports that processing is local/offline.
3. No remote login is required only if the design confirms the service is bound to the local device, protected from other local users, and inaccessible from the network.
4. The app creates an ephemeral application session and a separate temporary conversation session.
5. Reset clears active conversation context. Closing the app ends the session. Do not claim deletion from OS/browser artifacts unless verified.

### Online/remote mode

1. Owner opens the web app and authenticates before accessing a remotely reachable API.
2. API issues a short-lived, revocable session using secure cookie settings appropriate to the selected deployment. Keep authentication tokens out of browser local storage and URLs.
3. Each API request is authenticated and checked against the owner/session boundary. Reject expired, invalid, or cross-session requests.
4. Conversation context stays temporary and is scoped to the active session. A remote model request is sent only through an explicitly approved route with provider handling disclosed.
5. Logout revokes or expires the application session and clears client-held conversation context. Provider-side request records follow provider terms and are not deleted merely by app logout.

### Mode transition

- Show the current processing mode before a request is sent.
- Do not silently switch between local and hosted inference.
- If connectivity changes, retain the current context only according to the active-session policy and ask/indicate whether an explicitly allowed route is available.
- Any synchronization of conversations across devices is outside v0.1. The broader data-category policy is in [`DEVICE_SYNCHRONIZATION.md`](DEVICE_SYNCHRONIZATION.md).

## Session safeguards

- Generate unpredictable session identifiers and validate them on every request.
- Use transport encryption for remote service connections.
- Prefer secure, HttpOnly, SameSite cookies for remote browser sessions after framework and deployment specifics are chosen. Add CSRF protections appropriate to the cookie/API design.
- Apply origin checks and restrict a local API to the intended local browser origin and loopback interface. Do not assume that a “localhost” service is automatically safe from malicious websites or other local processes.
- Set idle and absolute expiration values during implementation planning. Their numeric values remain open pending usability and risk review.
- Clear client-visible context on reset/logout and test browser refresh, tab close, service restart, timeout, and mode-switch behavior.
- Never log credentials, cookies, access tokens, or conversation text.

## Unresolved decisions

- Whether local mode needs an app-level lock in addition to OS account access.
- Whether the remote version is private to one owner and what identity provider is suitable.
- Idle and absolute session timeouts.
- How the browser safely discovers/authenticates to a locally running API.
- Whether session state stays only in browser memory or needs another ephemeral mechanism. Persistent conversation storage is excluded in v0.1.

## Verification cases

1. A remote unauthenticated request is rejected before model processing.
2. An expired or revoked session cannot continue to access the API.
3. Two independent sessions cannot read or overwrite one another’s active context.
4. Reset and logout remove the app-managed active context from subsequent requests.
5. Local mode reports its processing route and does not contact a remote provider.
6. A network change does not silently move a request from local to hosted processing.
7. Browser storage, URLs, logs, and error messages contain no credentials or conversation text beyond the intended in-memory UI state.
