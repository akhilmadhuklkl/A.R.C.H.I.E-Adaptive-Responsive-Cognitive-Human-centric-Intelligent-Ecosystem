# Memory Boundaries and Storage Needs

## Status

Phase 2 design. This separates session context from personal memory and does not select a storage technology. Persistent personal memory is excluded from v0.1.

## Data classes

| Class | Examples | v0.1 handling | Persistence decision |
|---|---|---|---|
| Active conversation context | Current prompt and earlier turns needed for follow-up | Temporary in-memory state, scoped to one conversation session | Clear on reset, logout, expiry, and process restart. Do not save to browser local storage, IndexedDB, or application database.
| Derived context | Temporary summary used if context exceeds a model limit | Avoid by default. If required, keep only in active memory and label as derived/untrusted | No persistence. Owner can correct by starting a new session.
| Operational metadata | Request ID, route, status category, timing | Minimal content-free diagnostics | Retention period remains to be decided. No prompt/response content.
| Credentials/session secrets | Cookies, provider keys, local-service tokens | Keep outside source and browser-readable storage. Use deployment-appropriate secure handling | Only lifecycle data needed for authentication; exact mechanism awaits deployment choice.
| Future personal memory | User preferences, facts, long-term context | Not permitted in v0.1 | Requires a separate owner decision, consent, inspect/correct/delete controls, retention, export, backup, encryption, and security review before implementation.
| Provider-side request data | Prompt and context transmitted for inference | May be processed by a selected provider when an approved online route is used | Governed by provider settings and terms, separate from A.R.C.H.I.E. storage. Must be reviewed before real personal content is sent.

## v0.1 storage rule

Do not introduce a database for conversation history or personal memory. Keep active turns in ephemeral application state. Browser caching may store static application assets needed to open the web app offline, but must not cache prompts, responses, or API request bodies. A service worker/cache configuration must be explicitly tested for this distinction.

A local model runtime may maintain temporary working data or its own logs. Review and configure those separately. “No A.R.C.H.I.E. persistent memory” does not automatically mean the operating system, browser, model runtime, crash reporter, or provider retains nothing. Describe those boundaries accurately.

## Reset and deletion semantics

- **Reset conversation:** Clear current visible and app-managed turn state, invalidate the conversation identifier, and ensure later requests cannot include previous turns.
- **Logout/session expiry:** Clear client-held session context and expire/revoke the application session where supported.
- **Close/restart:** Do not restore prior turns. Verify browser and local service behavior.
- **Provider data:** Do not claim reset deletes provider-side records. Follow the chosen provider’s documented retention/deletion controls.
- **Backups:** Since v0.1 stores no conversation history, do not back up conversation content. Revisit backup design only if persistent memory is separately approved.

## Future memory approval gate

Before any persistent personal memory is added, document: the user problem it solves; exact data categories and sources; consent and opt-out; local/hosted processing; encryption and key ownership; retention and deletion including backups; inspection, correction, export, and revocation; access controls for future agents/tools; and tests proving deletion and isolation. No memory feature should be inferred from a general request for a personal assistant.

## Verification cases

1. Inspect browser storage, API storage, logs, and restart behavior to confirm no conversation text persists.
2. Verify static offline app caching excludes conversation request/response bodies.
3. Reset and confirm the next request contains no prior session turns.
4. Confirm operational diagnostics contain no prompts, responses, credentials, or full provider errors.
5. Review local runtime and provider retention separately from application state before real personal content is used.
