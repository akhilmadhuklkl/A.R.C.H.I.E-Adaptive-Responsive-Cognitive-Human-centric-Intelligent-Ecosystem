# Authentication and Session Flows

## Status

Owner-confirmed v0.1 boundary for the browser-first application. The API is local-only for one owner, remote access is disabled, and application sessions are temporary and process-local. Remote hosting and sign-in remain future decisions. This document distinguishes identity/authentication from the temporary conversation session.

## Concepts

- **Authentication** establishes who may use an application instance. A local single-user process may rely on the operating-system account and local access controls, while any remotely reachable service requires an explicit access-control design.
- **Application session** represents a browser connection to a local or remote API. It must be isolated from other sessions if multiple sessions are supported.
- **Conversation session** holds the active conversation context and is temporary. Reset ends it and removes app-managed context. It must not become persistent personal memory in v0.1.

## Proposed flows

### Local v0.1 mode

1. The browser app connects to the API on the same device. The API binds only to a loopback interface and does not accept remote network access.
2. The API accepts browser requests only from explicitly configured local web origins and applies origin checks to state-changing requests.
   Session routes also require the configured origin, and session-bound operations require an active bearer session. CORS allows only configured origins, the Authorization and Content-Type headers, and no credentials. These checks guard browser request paths. They do not isolate a malicious process running under the same trusted OS account, and an Origin header is not proof of OS identity.
3. The single local owner does not create an account or sign in for v0.1. The API represents the owner internally as the immutable `local-owner` principal with source `local_process`. This value is an identity model and does not authenticate a request. A valid application session is still required before protected operations.
4. The browser keeps the bearer token in page memory only. It is not written to local storage, URLs, logs, or telemetry. The API stores a SHA-256 digest of the token, never the raw bearer token. Settings provides an End local session control that revokes the current token and clears the API session's conversation context.
5. Application sessions and active conversation state are held in process memory and disappear on expiry, logout, or service restart. The current provisional session defaults are 30 minutes idle and 8 hours absolute lifetime. They require review before release. Reset clears active conversation context. Do not claim deletion from OS/browser artifacts unless verified.
6. Online inference remains a separate user-approved route decision. A hosted provider, if approved later, is called by the local API. It does not require making the API remotely reachable.

### Future remote mode

This mode is outside the v0.1 boundary and requires a new owner decision, hosting design, identity choice, threat review, and privacy review. If later approved, the owner opens the web app and authenticates before accessing a remotely reachable API. 2. API issues a short-lived, revocable session using secure cookie settings appropriate to the selected deployment. Keep authentication tokens out of browser local storage and URLs. 3. Each API request is authenticated and checked against the owner/session boundary. Reject expired, invalid, or cross-session requests. 4. Conversation context stays temporary and is scoped to the active session. A remote model request is sent only through an explicitly approved route with provider handling disclosed. 5. Logout revokes or expires the application session and clears client-held conversation context. Provider-side request records follow provider terms and are not deleted merely by app logout.

### Mode transition

- Show the current processing mode before a request is sent.
- Do not silently switch between local and hosted inference.
- If connectivity changes, retain the current context only according to the active-session policy and ask/indicate whether an explicitly allowed route is available.
- Any synchronization of conversations across devices is outside v0.1. The broader data-category policy is in [`DEVICE_SYNCHRONIZATION.md`](DEVICE_SYNCHRONIZATION.md).

## Session safeguards

- Generate unpredictable session identifiers and validate them on every request.
- Use transport encryption for remote service connections.
- Use a bearer token retained only in browser memory for the local v0.1 application session. A future remote browser session needs a separate secure-cookie and CSRF design.
- Apply origin checks and restrict a local API to the intended local browser origin and loopback interface. Do not assume that a “localhost” service is automatically safe from malicious websites or other local processes.
- Set idle and absolute expiration values during implementation planning. Their numeric values remain open pending usability and risk review.
- Clear client-visible context on reset/logout and test browser refresh, tab close, service restart, timeout, and mode-switch behavior.
- Never log credentials, cookies, access tokens, or conversation text.

## Implemented API behavior

The local FastAPI implementation exposes `POST /api/v1/sessions` to issue one temporary bearer session after an exact configured local browser origin check. The raw token is returned only in the creation response and is stored server-side only as a SHA-256 digest. `GET /api/v1/sessions/current` and `DELETE /api/v1/sessions/current` require both that configured origin and an active bearer token. Inspection omits the token, revocation returns no content, and later use of a revoked or expired token receives `401` with `WWW-Authenticate: Bearer`. Session and state-changing API requests from a disallowed origin receive `403`. CORS is limited to configured origins and does not enable credentials. The protected response route applies the same session/origin checks. With inference disabled it returns `503`. With explicitly enabled local Ollama it can return a non-streaming response or normalized `502`, `503`, or `504`. `/api/v1/status` reports API-process readiness without requiring a session and does not claim live model readiness.

Automated evidence for the local behavior is in `services/api/tests/test_authorization.py`, `services/api/tests/test_sessions.py`, and `services/api/tests/test_response_routes.py`. Remote authentication, secure-cookie policy, and remote CSRF design are intentionally not implemented or approved.

## Remaining decisions and implementation gates

- Remote access and identity provider remain undecided and disabled for v0.1.
- Idle and absolute session timeout defaults must be reviewed before release.
- Exact local browser-to-API origin and token handling must pass malicious-origin and restart tests.
- Conversation state placement remains an implementation detail, with persistence excluded from v0.1.

## Verification cases

1. A remote unauthenticated request is rejected before model processing.
2. An expired or revoked session cannot continue to access the API.
3. Two independent sessions cannot read or overwrite one another’s active context.
4. Reset and logout remove the app-managed active context from subsequent requests.
5. Local mode reports its processing route and does not contact a remote provider.
6. A network change does not silently move a request from local to hosted processing.
7. Browser storage, URLs, logs, and error messages contain no credentials or conversation text beyond the intended in-memory UI state.
