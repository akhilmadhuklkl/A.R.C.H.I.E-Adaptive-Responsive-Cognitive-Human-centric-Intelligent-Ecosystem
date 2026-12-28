# Phase 7 privacy impact review

**Task:** P07-C03  
**Review type:** Design-level review using synthetic examples and repository records only  
**Outcome:** Continue synthetic Phase 7 governance. Privacy readiness for personal-content use is not established.

## 1. Purpose and scope

This review evaluates the proposed future persistent-memory feature described by P07-01 through P07-18. It checks what data could be collected, why it would be used, who or what could access it, how it could be retained or removed, and where the current design still has privacy risk.

The review covers proposed memory items and their derived representations, owner consent and controls, assistant retrieval, content-free access evidence, saved-history separation, backup and restore, and offline copies. It does not assess a running memory feature, a specific provider, or a legal compliance regime. No personal content was collected, processed, or tested.

## 2. Proposed data and purpose

P07-03 defines a narrow allowlist of response preferences, interaction preferences, locale/formatting preferences, user-approved project context, user-stated goals, and recurring workflow preferences. The owner has approved these categories as a design boundary. A category label by itself never permits storage. A future item would need an ongoing purpose, minimum wording, exact preview, and affirmative owner approval.

The proposal excludes secrets, payment and government identifiers, health and other sensitive intimate content, precise location and movement history, third-party personal content, child data, raw transcripts, bulk imported account data, inferred traits, and short-lived task context. Those exclusions must also apply to summaries, embeddings, indexes, backups, caches, logs, and other derivatives.

The stated purpose is to make future responses more useful by recalling a small amount of owner-approved information. It does not justify broad profiling, unrelated recommendations, external actions, or disclosure to an unselected provider. Saved conversations are a separate proposed feature and are not ordinary memory input.

## 3. Data-flow review

| Stage | Proposed data flow | Privacy requirement | Current evidence |
| --- | --- | --- | --- |
| Candidate creation | Owner-provided or owner-edited information is reduced to one concise candidate with source/provenance and purpose. | No silent inference, bulk import, or saving before approval. | Design only. No memory service exists. |
| Preview and consent | The exact candidate and purpose are shown to the owner, who may save, edit, or decline. | Decline means no item or derivative is persisted. Consent is item- and purpose-specific, revocable, and cannot be supplied by memory text. | Consent flow is specified, not implemented. |
| Storage and derivatives | Future records may include the item, revision, provenance, lifecycle metadata, and necessary search representations. | Owner scope, purpose, consent, expiry, and deletion status must propagate. Encrypt data and derivatives at rest; keep keys separate from backup copies. | Architecture and provider are unselected. No storage, index, or keys exist. |
| Retrieval | A trusted service filters for owner, consent, purpose, current revision, provenance, active status, and expiry before ranking. | Return only the minimum relevant projection. Conflicts, uncertainty, disabled consent, or missing scope return no memory. Retrieved text remains untrusted. | Rules and synthetic cases are documented. No runtime test exists. |
| Access evidence | A future service may record fixed, content-free event codes for sensitive operations. | No item text, prompts, transcripts, secrets, direct identifiers, or arbitrary error strings. Apply owner-scoped access and approved event retention. | 90-day default and 180-day investigation cap are approved as design values. No audit store or purge test exists. |
| Backup and restore | Future encrypted copies are intended for the owner-approved OneDrive direction. | Verify account, cost, transfer details, key recovery, and restore behavior. Deletion tombstones, consent, scope, and expiry must be checked before restored data becomes active. | OneDrive direction and policy values are approved. Account readiness and runtime evidence remain unverified. No backup exists in the project. |
| Offline and deletion | A supported device may temporarily operate without a network and may hold local or cached copies. | Define which data may be local, how revocation/deletion reaches offline devices, how stale copies are suppressed, and how restores avoid resurrection. | No supported-device matrix or memory-specific parity evidence exists. P07-17 is a plan, not integration evidence. |

## 4. Privacy principles and controls

- **Purpose limitation:** Propose memory only for a clearly stated continuing use. Do not repurpose stored items for analytics, training, advertising, or unrelated tasks without a separately reviewed and approved purpose.
- **Data minimization:** Save the shortest useful item. Do not store full conversations or unrestricted external-account content. Do not create a derived representation until the owner approves the exact item.
- **Choice and transparency:** Keep memory off until affirmative consent. Show exact text, purpose, lifecycle, and current status. Provide clear inspection, correction, disable, and deletion controls. A reminder cannot renew consent by itself.
- **Access limitation:** Derive owner identity from trusted authentication, recheck access for every operation, and keep inspection distinct from assistant retrieval. Agents, tools, and support processes receive no ambient access.
- **Security and separation:** Treat item text and derived content as untrusted data. Keep authorization and consent in trusted state, separate secrets and encryption keys from data copies, and fail closed if scope or lifecycle checks are unavailable.
- **Retention and deletion:** Enforce the approved 365-day item maximum and approved 90-day/180-day detailed-event retention only after implementation. Expiry and deletion must suppress retrieval immediately and remain pending until all declared copies are verified.
- **Offline and recovery transparency:** Show when a local copy or backup is stale or unavailable. Do not imply a remote copy is current and do not reactivate expired/deleted content from an old backup.

## 5. Risk register

| Risk | Initial concern | Existing planned control | Residual risk and required evidence |
| --- | --- | --- | --- |
| Excessive or sensitive collection | A helpful-memory feature could capture sensitive, third-party, or irrelevant content. | Proposed category allowlist and exclusions, minimization, no silent inference, exact preview and consent. | High until categories and actual data flows receive owner/privacy review and controls are implemented and tested. |
| Use beyond the owner’s intended purpose | A saved item could influence an unrelated task or tool action. | Purpose/scope filtering, minimal retrieval, untrusted-content boundary, no memory-based action approval. | High until trusted API enforcement and adversarial tests demonstrate the boundary. |
| Cross-owner or unauthorized access | Weak session or cache scope could reveal one owner’s records to another. | Trusted session-derived owner scope, least privilege, generic denial, no stale-cache fallback. | High until authentication, APIs, caches, replicas, and background workers exist and pass authorization tests. |
| Provider or network disclosure | Memory or derived content could be sent to an unknown model or backup provider. | No implicit provider choice, no silent route substitution, future explicit route choice, provider-specific review. | High until destinations, processor roles, transfer paths, retention, and actual egress behavior are reviewed and verified. |
| Incomplete deletion or restore resurrection | Copies, indexes, offline devices, or backups could retain or revive deleted data. | Immediate suppression, tombstones, copy inventory, pending status, P07-17 verification plan. | High until all real stores/copies are identified and deletion, expiry, backup purge, and restore tests pass. |
| Over-retention or audit leakage | Content could remain after expiry or appear in logs, notifications, or support diagnostics. | Separate retention rules, content-free audit allowlist, no memory text in notifications, approved audit retention limits. | High until logs and events are inspected, scheduled purge is proven, and any hold is narrow and auditable. |
| Lost device or recovery key | A device or backup could expose data, or the owner could lose access. | Proposed encryption, separate keys, recovery review, protected host and backups. | High until a supported device protection path, safe key recovery, and independent restore exercise are verified. |
| Offline stale state | A disconnected device could use revoked or expired content or delay deletion. | Fail closed on uncertain state, disclose stale status, tombstones and copy-level lifecycle checks. | High until supported offline behavior is scoped and tested under disconnection, reconnection, and partial failure. |

## 6. Synthetic scenarios reviewed

| Scenario | Expected privacy outcome |
| --- | --- |
| The owner declines a proposed preference. | Persist neither the item nor a derivative, and do not use it for assistant retrieval. |
| A document contains a secret and a useful project preference. | The secret remains excluded. Only a minimal, separately previewed candidate may proceed to owner choice. |
| A retrieval request is unrelated to the purpose of an approved project item. | Do not disclose that item to the model context. Continue without it. |
| A session expires while the owner is editing a memory item. | Discard the pending approval and require fresh authentication and review. |
| A memory item was deleted while one device was offline. | Suppress it on trusted devices and show deletion as pending until the offline copy is checked. Do not claim complete deletion early. |
| A backup contains an expired or deleted item. | Apply current expiry, consent, owner scope, and tombstones before any item is made active. |
| An audit record is requested after its approved period. | Do not expose it after expiry. Retain an event beyond default only when the documented investigation exception applies and stays within the 180-day cap. |
| A model or tool asks for all stored memories for convenience. | Deny broad access and provide only a minimum, authorized, purpose-matched projection, if any. |

These scenarios are design checks only. They do not show that an application currently enforces these outcomes.

## 7. Unresolved privacy decisions and evidence

The P07-C02 register remains authoritative for ownership and closure. The privacy review specifically depends on:

1. Owner review of the proposed memory category allowlist and exclusions against actual sources and flows.
2. The owner has approved saved-history behavior, reminder timing, retrieval cap, supported device scope, candidate categories, and OneDrive backup policy values. Implementation and data-flow review remain necessary.
3. A documented architecture and data inventory covering model route, local storage, logs, caches, indexes, replicas, backups, recovery keys, and any processor receiving content.
4. Current host-protection and recovery evidence, with a supported independent backup and a successful synthetic restore exercise.
5. Implemented consent revocation, owner-scoped access, data minimization, retention purge, deletion across copies, and restore safeguards, each verified in runtime tests.
6. A fresh privacy/security review before any personal content or connected account data is used.

No legal compliance determination is made by this design review. A future deployment must assess the actual jurisdiction, data, vendors, and operating model with appropriate expertise.

## 8. Gate decision

**GO:** Continue to P07-C04 security threat and trust-boundary review, using synthetic data and the existing design records.

**NO-GO:** Do not enable persistent memory for personal content, connect accounts, select or configure a provider, or claim privacy safeguards are implemented. Missing runtime controls, unresolved data/processor choices, unverified host protection and backups, and absent integration deletion/restore evidence remain release blockers.

## Evidence and limitations

This assessment uses the Phase 7 design records, P07-C02 decision register, and fictional scenarios. It did not inspect a live service, Windows settings, cloud account, provider contract, network traffic, actual stored data, or backup. The result is a documented design-level privacy review, not a privacy audit, legal sign-off, or release approval. The next sequential task is P07-C04.
