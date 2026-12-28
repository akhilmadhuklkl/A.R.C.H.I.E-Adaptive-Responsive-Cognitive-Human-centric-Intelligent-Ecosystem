# Phase 7 implementation notes and references

**Task:** P07-C06  
**Scope:** Implementation guidance and primary references for future work. This document does not select an authentication provider, database, model route, cloud provider, key-management service, or device target.

## 1. Current project boundary

The first client remains a browser-based Next.js/React/TypeScript application with a FastAPI/Python service. Phase 7 has specified future memory behavior, but the application has no persistent memory store, memory APIs, audit store, memory UI, index, replica, backup, or restore implementation. Use only synthetic fixtures while those decisions and controls remain open.

The product requirement for online and offline operation remains in force. Memory-specific offline scope and supported devices have not been selected or verified. No route may silently send memory content to a hosted model or service. No provider or paid use is authorized by this document.

## 2. Implementation notes by boundary

| Area | Notes for the future implementation | Existing project requirement |
| --- | --- | --- |
| Web entry and data access | Treat every mutating web action and API endpoint as directly reachable. Authenticate and authorize at the trusted service boundary for every operation. Keep the memory data-access layer server-only and return the smallest response needed by the UI. Do not rely on a page, layout, hidden control, opaque ID, or client-side check as authorization. | P07-13, P07-C04, AC-03, AC-04 |
| Browser sessions and request origin | Select the session mechanism only after the authentication decision is recorded. Define cookie flags, CSRF protection for state-changing requests, origin policy, session expiry/revocation, and logout behavior. Review Next.js Server Action and API behavior separately from FastAPI behavior. | P07-13, AC-02, AC-03, AC-13 |
| FastAPI authorization | Use framework security dependencies as plumbing only. Bind the verified session to an owner scope and enforce per-operation and per-item checks inside the service. Do not treat possession of a bearer token or a client-supplied owner identifier as sufficient object-level authorization. | P07-13, AC-03, AC-04 |
| Consent and writes | Make the candidate preview a distinct state. Bind approval to the exact candidate revision, purpose, owner, and active session. A changed candidate requires a fresh preview and approval. Decline, timeout, or session loss must result in zero item or derivative writes. | P07-02, P07-04, AC-01 |
| Retrieval and agents | Apply owner, consent, purpose, provenance, current revision, lifecycle, expiry, and deletion filters before scoring or model-context construction. Keep memory in a typed reference-data field. The application’s deterministic authorization and tool policy stays outside model text. Agents receive no ambient memory access. | P07-10, P07-12, P07-13, AC-04 through AC-06 |
| Storage and indexes | Choose the database and representation only through a recorded architecture decision. Define transactional state transitions, owner partitioning, uniqueness, revision handling, data integrity, query isolation, and how each derivative inherits purpose, consent, expiry, deletion, and owner scope. Do not let similarity or an index result establish authorization. | P07-05, P07-10, P07-13, AC-03, AC-04, AC-09 |
| Encryption and keys | Do not create a custom cipher, key derivation scheme, or recovery protocol. Select maintained authenticated encryption and an appropriate platform-backed key service after threat and recovery review. Keep keys separate from backups. Document rotation, revocation, loss, restore, and compromise behavior before storing data. | P07-14, AC-10, AC-11 |
| Browser storage | Treat localStorage, IndexedDB, Cache API, and service-worker caches as additional data stores, with their own exposure, eviction, versioning, and deletion behavior. Do not store plaintext memory or use a client-readable value as the authorization source. Persistent offline memory needs an explicitly approved encrypted design and tests across supported browsers/devices. | P07-13, P07-14, P07-17, AC-07, AC-09, AC-11 |
| Logging and audit | Keep operational logs distinct from the dedicated memory-access evidence. Serialize fixed allowlisted fields only. Apply content-free validation before writing. Do not log request/response bodies, memory text, search terms, prompts, outputs, raw identifiers, or arbitrary exception messages. Enforce the approved audit retention in the store and backups. | P06-14, P07-16, AC-08 |
| Expiry and deletion | Use a trusted lifecycle state and suppression path so a delete or expiry blocks retrieval immediately. Inventory every declared store and derivative. Keep status pending while any copy is unknown, offline, or unverified. Process tombstones and current consent before rebuild or restore. | P07-07, P07-08, P07-17, AC-09, AC-10 |
| Provider and route | Maintain an explicit allowlist and visible, user-authorized route selection before content leaves the local boundary. Record what fields are sent, to whom, why, and for how long. Provider unavailability cannot trigger silent fallback. Provider-specific retention and deletion claims need direct evidence. | P07-12, P07-14, P07-C02, AC-12 |
| Testing and evidence | Map implementation tests to stable AC IDs, run the required deterministic cases twice, record build/configuration and normalized outcomes, and retain no transcripts or content. Missing, skipped, or inconclusive cases remain unverified. Run security and privacy checks after material changes to routes, storage, logs, or copy inventories. | P07-C04, P07-C05 |

## 3. Suggested sequence when implementation is authorized

1. Close the relevant P07-C02 owner decisions, including category scope, retrieval cap, supported devices/offline behavior, and any backup/provider settings.
2. Record the concrete authentication/session, storage, key-management, provider, and deployment architecture. Complete a threat and privacy review against the actual data flow.
3. Build and verify authenticated owner-scoped API boundaries and consent-bound writes before adding retrieval or provider access.
4. Add minimal storage and lifecycle state with indexes and caches disabled or explicitly inventoried until their deletion and authorization behavior is tested.
5. Add retrieval, memory UI, audit evidence, encryption, backup, offline copies, and restore only when their acceptance checks and dependencies are ready.
6. Run the P07-C05 synthetic cases and verify every declared copy. Reassess the personal-content release gate with current device and recovery evidence before any real personal content is used.

This sequence is a planning aid. It does not authorize moving to implementation or skip any phase gate.

## 4. Primary references

References were checked on 2026-12-28. Framework and security documentation can change. Re-check current documentation and pinned dependency versions during implementation.

### Framework boundaries

- [Next.js data security guide](https://nextjs.org/docs/app/guides/data-security) — server/client boundaries, data access, and protection of sensitive values.
- [Next.js production checklist](https://nextjs.org/docs/app/guides/production-checklist) — security-oriented production checks, including server-action authorization and content security policy.
- [Next.js Server Actions configuration](https://nextjs.org/docs/app/api-reference/config/next-config-js/serverActions) — origin checks and configuration for state-changing server actions.
- [FastAPI security first steps](https://fastapi.tiangolo.com/tutorial/security/first-steps/) — security scheme integration points. Framework helpers do not by themselves select ARCHIE’s identity provider or provide object-level memory authorization.

### Security verification and threat guidance

- [OWASP Application Security Verification Standard 5.0.0](https://asvs.owasp.org/) — stable web application security verification baseline. Use specific, versioned requirements when converting controls into implementation tests.
- [OWASP Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) — server-side authorization and per-object checks.
- [OWASP Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html) — session lifecycle and protection.
- [OWASP Cross-Site Request Forgery Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html) — state-changing browser request protections.
- [OWASP Cryptographic Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html) — threat-led storage protection and key-management principles. Do not invent cryptographic primitives or protocols.
- [OWASP Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) — event design, sensitive-data exclusions, and log testing.
- [OWASP GenAI Prompt Injection glossary](https://genai.owasp.org/glossary/prompt-injection/) — explains indirect prompt injection and why mitigations reduce impact without making content a trusted control source.

### Browser storage and cryptography

- [MDN Web Storage API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Storage_API) — browser storage behavior and origin exposure.
- [MDN Web Crypto API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Crypto_API) — browser cryptographic primitives and secure-context availability. It is a low-level API, not a complete key-management or offline-memory design.
- [MDN Storage quotas and eviction](https://developer.mozilla.org/en-US/docs/Web/API/Storage_API/Storage_quotas_and_eviction_criteria) — browser-managed persistence and eviction behavior relevant to offline data.

## 5. Decisions intentionally left open

No authentication provider, cookie/session architecture, database, indexing technology, encryption library, operating-system key store, model/provider route, cloud backup provider, browser-local memory policy, supported device matrix, rate limit, latency target, or deployment environment is selected here. These remain governed by the project’s decision records and P07-C02 open questions. Links above are references for evaluation, not endorsements or automatic project choices.

## 6. Completion boundary

P07-C06 is complete when the future implementation team has a traceable set of boundary notes and primary references for the existing design. It does not mean the memory feature is built or secure. No feature code, configuration, credential, provider, account, or personal data was added or changed. P07-C07, failure and recovery behavior review, is next.
