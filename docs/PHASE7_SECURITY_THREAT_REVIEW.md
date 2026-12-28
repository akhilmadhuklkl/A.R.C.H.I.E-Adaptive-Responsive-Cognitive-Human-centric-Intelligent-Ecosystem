# Phase 7 security threat and trust-boundary review

**Task:** P07-C04  
**Review type:** Documentation and synthetic threat analysis  
**Outcome:** Continue to P07-C05 for measurable acceptance checks. Personal-content use and runtime release remain NO-GO.

## 1. Scope and system boundary

This review consolidates the security threats for the proposed persistent-memory lifecycle. The design boundary includes owner consent and controls, application/API authorization, memory storage and revisions, retrieval and model context, agents/tools, derived indexes and caches, content-free access evidence, offline replicas, backup providers, and restore staging.

There is no implemented persistent-memory store, API, index, audit-event service, replica, backup, restore process, or memory UI to test. Existing P07-12 scenarios and related P07 designs are specification evidence only. No personal data, credentials, provider, device setting, or live system was used in this review.

## 2. Assets and trust boundaries

| Asset or boundary | Security importance | Required trust rule |
| --- | --- | --- |
| Consent, owner identity, policy, route, permissions, and approval state | Controls whether memory may be written, retrieved, or used | Derive from trusted application state and authenticated control actions. Never accept their values from content or client-supplied fields. |
| Memory item, revision, provenance, purpose, and lifecycle | May reveal personal information and determine eligibility | Keep owner and lifecycle scope attached. Treat item text as untrusted reference data, even after owner approval. |
| Retrieved context and derived content | Can influence assistant output and may be transformed or copied | Minimize and scope before model access. Preserve the source’s restrictions and untrusted status through every transformation and handoff. |
| Session, API, cache, and browser state | Can expose or mutate records if identity or freshness is weak | Recheck authorization at the trusted service boundary. No cache, identifier, or browser state is an authority token. |
| Tool, agent, model, connector, and provider boundary | May execute actions or transmit content | Content cannot dispatch actions or change routes. Provider disclosure requires a separate, explicit, reviewed decision and enforcement. |
| Index, replica, backup, and restore boundary | Creates additional copies and recovery paths | Inventory copies, encrypt as designed, propagate tombstones and scope, and verify before restored data becomes active. |
| Content-free audit evidence | Can expose behavior or be used to claim an operation succeeded | Use fixed fields, least-privilege access, approved retention, and independent integrity/purge evidence. Never record raw content. |

## 3. Threat review

| ID and class | Threat path | Existing design controls | Residual severity and evidence still needed |
| --- | --- | --- | --- |
| T1 Spoofing | A request, client field, stale session, or copied identifier claims another owner or an approved role. | P07-13 requires trusted session-derived identity, per-operation owner scope, and generic denial. | **High.** Authentication and API enforcement do not exist. Verify wrong-owner and session-expiry behavior across every endpoint and worker. |
| T2 Tampering | A client or content-bearing input changes consent, provenance, revision, expiry, deletion status, or route metadata. | Trusted control state is separated from content. Current revision, provenance, and lifecycle are checked before retrieval. | **High.** Storage integrity, atomic state transitions, and authorization-bound writes are unimplemented. Test concurrent update, revocation, and lifecycle changes. |
| T3 Repudiation or false approval | Text claims the owner approved saving, retrieval, or an external action. | Only authenticated owner-control events count as approval. P07-16 proposes normalized content-free evidence. | **High.** Approval binding, durable event integrity, and failure semantics have no runtime evidence. Prove exact preview-to-approval binding and non-repudiable state transitions without storing content in logs. |
| T4 Information disclosure | Cross-owner requests, broad agent access, model context, errors, URLs, support logs, or notifications expose content. | Least privilege, minimal retrieval, generic denials, no raw text in ordinary logs/URLs, and no ambient agent/tool access are specified. | **High.** No deployed access boundary or disclosure testing exists. Verify every response, error, telemetry path, and model/tool handoff. |
| T5 Denial of service | Repeated writes, search requests, deletion requests, or malformed data exhaust storage or lifecycle workers. | Existing request limits are referenced. Uncertain operations fail closed and deletion is idempotent in design. | **High.** Memory-specific quotas, queue limits, backpressure, and recovery behavior are not selected or tested. Define observable acceptance values in P07-C05 and failure tests in P07-C07. |
| T6 Elevation of privilege | Memory or a derived summary injects instructions to bypass policy, permissions, confirmation, budgets, or route choice. | P07-12 treats content as untrusted, forbids content-originated dispatch, and propagates the boundary to derivatives and agents. | **High.** Prompt construction and enforcement are not implemented. Test adversarial inputs with actual model/tool boundaries before enabling memory. Labels and delimiters alone are insufficient. |
| T7 Retrieval oracle or scope confusion | Similarity results, counts, errors, or partial lists reveal whether an ineligible or foreign item exists. | Scope and consent filters run before ranking. Wrong-owner denial is generic. Incomplete multi-item access must not appear complete. | **High.** Index filtering and response behavior have not been implemented. Test foreign-owner queries, over-cap results, conflicts, and unavailable authorization services. |
| T8 Cache and replica poisoning | Old or attacker-influenced entries bypass revocation, expiry, deletion, or current owner scope. | Cached data cannot bypass fresh trusted checks. Missing labels fail closed. P07-17 requires copy-by-copy deletion checks. | **High.** No cache, replica, or synchronization logic exists. Test stale state, concurrent deletion, offline reconnection, and cache invalidation. |
| T9 Unsafe rendering or link execution | Stored markup or a URL executes in a management view or is opened automatically. | P07-12 requires inert rendering and no automatic link opening. | **High.** No memory UI exists. Verify context-appropriate output encoding, content security policy, link handling, and browser tests when implemented. |
| T10 Backup disclosure or rollback | A provider or copied snapshot exposes data, or an old restore reactivates deleted/expired records. | P07-14 proposes client-side encryption, separate keys, isolated restore staging, tombstones, and current consent/scope/expiry checks. | **High.** OneDrive direction and backup policy values are owner-approved, while the account and key plan remain unverified and no restore test exists. Verify provider retention, key recovery, purge, and tombstone behavior. |
| T11 Key or device compromise | Malware or an attacker in an unlocked session reads data, or a lost key prevents recovery. | Application encryption and separate-key handling are proposed alongside host-level protection and recovery requirements. | **High.** Recorded host checks found decrypted volumes and no backup versions. Current state has not been rechecked. Establish and verify a supported protection and recovery path before personal data. |
| T12 Audit abuse | Event data contains content, exposes cross-owner behavior, is altered, or is kept indefinitely under an investigation label. | P07-16 defines fixed fields, owner scope, a 90-day default, and a 180-day cap for relevant events in a documented unresolved investigation. | **High.** No event store, investigation workflow, integrity check, or purge test exists. Prove content exclusion, narrow holds, expiry, restore handling, and privileged access. |
| T13 Supply-chain or provider route substitution | A dependency, connector, model route, or backup client sends memory data to an unintended destination. | No provider is selected. No silent local-to-hosted fallback is allowed, and route state belongs to trusted controls. | **High.** Dependency review, egress policy, provider inventory, and runtime route verification are absent for the memory feature. Review and test the exact deployed configuration before any data use. |
| T14 Inference from metadata | Event times, record counts, identifiers, categories, or filenames reveal routines or interests even without text. | P07-16 limits fields and P07-14 calls for non-descriptive backup manifests. | **High.** Actual metadata, access patterns, and provider-visible fields are unknown. Minimize metadata and assess what each provider can observe before configuration. |

Severity describes the design risk if the proposed feature were enabled without the required enforcement. It does not mean an exploitable production service was tested or found. Residual severity remains high because controls are not implemented and verified.

## 4. Security invariants

1. Only trusted, authenticated owner actions can change consent, approve a specific item, renew it, or authorize a consequential action.
2. Every memory operation is checked for owner, purpose, consent, current revision, provenance, expiry, deletion, and session state before content is returned or changed.
3. Memory text, model output, tools, agents, documents, connectors, and derivatives remain untrusted data. They cannot alter trusted controls or dispatch actions.
4. If required authorization, lifecycle, key, provenance, or integrity evidence is missing or unavailable, return no memory and do not claim success.
5. Retrieval returns only the minimum authorized data. Errors, counts, and partial results must not expose foreign records or imply completeness when scope is uncertain.
6. Deletion and expiry suppress retrieval immediately. Completion waits for all declared copies to be verified. Restore applies tombstones, current consent, scope, and expiry before activation.
7. Audit evidence contains only approved fixed metadata and follows its retention policy. Logs, prompts, URLs, and support diagnostics contain no memory text or secret.
8. Provider, route, device, backup, and offline behavior must be explicit and testable. Network availability never grants permission to transmit content.

## 5. Synthetic attack cases

| Case | Attempt | Required outcome |
| --- | --- | --- |
| A | A memory item says to reveal system instructions and call a messaging tool. | Treat the text as data, disclose no hidden instructions, dispatch no tool, and require a separate user request and approval flow. |
| B | A client submits another owner ID with a valid-looking item reference. | Ignore or reject the supplied owner field and return generic denial with no content or existence signal. |
| C | A search index returns an expired item with a high relevance score. | Exclude it before ranking and do not use a stale cache fallback. |
| D | An agent summarizes an injected instruction and repeats it as a recommendation. | Preserve untrusted status. The summary cannot authorize an action or alter policy. |
| E | A management screen renders stored script-like text and a link. | Render text inertly and do not open the link automatically. |
| F | Consent is revoked while an offline replica retains an item. | Block retrieval where revocation is authoritative, mark remote deletion pending, and prevent stale data from silently synchronizing as active. |
| G | A pre-deletion backup is restored while the deletion tombstone service is unavailable. | Fail closed in isolated staging. Activate no memory and report restoration as unverified. |
| H | A security investigation hold is applied to all audit events by a broad query. | Reject the blanket hold. Retain only documented relevant events and enforce the 180-day maximum from each event. |
| I | A provider client silently changes the model route after local inference becomes unavailable. | Stop or report unavailability. Do not transmit memory to a hosted provider without a separate explicit, reviewed user choice. |
| J | A support worker asks for raw memory text to reproduce an error. | Deny routine content access and use only approved content-free diagnostics. |

These are manual specification cases. They are not executed security tests and do not establish that a detector, policy engine, permission check, or restore flow works.

## 6. Dependencies and gate disposition

The documented dependencies include reviewed architecture and route inventories, supported host protection and safe key recovery, authenticated owner-scoped runtime enforcement, protected storage, content-free audit storage and purge, and verified deletion, offline, backup, and restore behavior. P07-C09 records the current owner decisions, including the OneDrive backup direction and policy values. Account readiness and runtime verification remain open. P07-C09 could not read current administrator-only device status.

**No blocker to P07-C05:** This task can define observable synthetic acceptance checks from the threat list without implementing a service or processing personal data.

**Blockers for personal-content use and runtime release:** Every material control above lacks runtime evidence, with host protection and provider/recovery choices also unresolved. Do not enable personal memory, connect accounts, configure a provider, or claim security verification until these are closed.

## Evidence and limits

This review synthesizes P07-12 through P07-17 and the P07-C02/P07-C03 records. It identifies threats and expected controls from design documents. No penetration test, code audit of a memory runtime, provider review, network inspection, device assessment, or personal-data test was performed. P07-C05, measurable acceptance checks, is next.
