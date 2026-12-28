# P07-14 Protected Storage, Backup, and Recovery Design

## Status and scope

This is a synthetic-only design for protecting future A.R.C.H.I.E. memory data at rest and in backups. OneDrive is the owner-approved backup direction. This document does not connect an account, configure or verify encryption or backup software, or enable persistent memory. No personal content was accessed. The Phase 5 personal-content release gate remains NO-GO.

This design covers future A.R.C.H.I.E.-managed memory data and its declared copies. It does not claim control over provider-side records, Windows system files, unrelated applications, or copies outside the product's documented scope. P07-13 access controls continue to apply to all stored and restored data.

## Current evidence and limits

Earlier owner-provided checks indicated a host-protection and independent-backup gap. Those findings are historical and do not establish current settings. P07-C09 could not verify current Windows protection or OneDrive account readiness from its non-elevated session. No account was connected or setting changed.

The owner approved OneDrive as the backup direction, with daily backups, a 24-hour recovery point objective, 30-day restore-point retention, and a maximum 30-day purge window. This is a design policy, not a configured or verified backup. The account, cost, recovery/key plan, version history, deletion behavior, encryption, and restore process remain to be verified.

## Data classification and scope

| Data class | Future storage and backup treatment |
| --- | --- |
| Approved memory item and current revision | Encrypt in the application store and in backup before data leaves the device. Preserve owner, purpose, consent reference, provenance, revision, and expiry controls. |
| Consent and memory-control state | Protect integrity and confidentiality. Restore only with the matching owner and current explicit control state. |
| Deletion and expiry tombstones | Preserve until every declared backup and replica can no longer restore the removed content. Apply tombstones before restored content is made available. |
| Search indexes, embeddings, summaries, and other derivatives | Treat as memory content. Encrypt, scope, expire, delete, and restore under the source item's restrictions. |
| Saved conversation history | Not included by default. It has a separate owner-approved 90-day policy and still requires an independently implemented and verified feature and backup scope. |
| Session context, temporary caches, model files, logs, diagnostics, and credentials | Excluded from memory backup by default. Each needs a distinct purpose and retention decision before inclusion. |
| Provider-side records | Outside this application backup policy. State provider retention and deletion limits separately. |

The backup must contain only the minimum state needed to restore owner-approved memory safely. It must not silently include complete conversation transcripts, browser data, credentials, or unrelated personal files.

## Encryption and key-management requirements

1. **Encrypt before persistence.** A future memory store must use a reviewed, maintained storage-encryption mechanism with authenticated encryption. Do not invent a cipher, key derivation method, or crypto protocol. Database pages, journals, temporary files, exports, and derived indexes must be covered or deliberately excluded and documented.
2. **Protect keys separately.** Store active encryption keys through an operating-system-backed secret or key store. Do not store a plaintext key beside encrypted data, in source control, in browser storage, in logs, or in a cloud-synced configuration file. A key must not be derived only from an easy-to-guess account password.
3. **Encrypt backups on the client.** Encrypt the backup payload before upload, using a key not held by the backup provider. TLS protects transit but does not replace client-side backup encryption. Filenames and manifests should reveal no memory text or sensitive categories.
4. **Keep recovery independent.** Define an owner-controlled recovery method before backup is enabled. A recovery secret or recovery key must be stored separately from the backup provider and verified by a restore drill. If the owner loses every valid key, the encrypted backup may be unrecoverable. Do not promise recovery without evidence.
5. **Rotate and revoke safely.** Define key versioning and rotation. Re-encrypt active data and eligible backups before retiring an old key. On owner/account revocation or suspected compromise, block use, invalidate affected keys, and follow a reviewed recovery or deletion process. Deleting a key can support cryptographic erasure only after proving that no other usable key or plaintext copy remains.
6. **Platform protection is still required.** Application encryption reduces exposure from copied files, but it does not protect data from malware or an attacker operating inside an unlocked user session. Before personal-content use, a supported device-level protection and safe recovery-key arrangement must also be implemented and verified. The currently documented decrypted Windows volumes do not satisfy this gate.

## Backup and retention proposal

The following is a design proposal for owner review. It is not an approved production setting and does not configure a provider.

- **Destination:** An owner-selected independent cloud backup destination, such as the previously discussed OneDrive option, only after account configuration and restore behavior are verified. The destination must be outside the same physical disk and must not be treated as active merely because its client is installed.
- **Frequency:** Create an encrypted backup at least once every 24 hours while the device is online and the owner has enabled backup. If the device is offline, keep local data encrypted and show the last successful backup time. Do not claim a current backup until upload and integrity verification complete.
- **Proposed recovery point objective:** At most 24 hours of acknowledged changes may be missing after a device loss. This is a target for a future verified implementation, not current evidence. Offline use may exceed it and must be clearly shown to the owner.
- **Retention:** Keep rolling restore points for a proposed maximum of 30 days. The 30-day window is a recommended starting point for owner review, not a confirmed choice. A shorter window reduces exposure but leaves fewer recovery points. A longer window extends the period in which deleted content may remain in a backup.
- **Deletion and expiry:** Block retrieval immediately when an item is deleted or expires. Preserve a content-free tombstone so restoration cannot reactivate it. Purge payloads from rolling backups as they age out, with a proposed maximum backup purge window of 30 days after deletion or expiry. Until this window and every declared copy are verified, show deletion as pending and do not claim complete purge.
- **Restore points and immutable copies:** Do not create indefinite archives or unmanaged snapshots. Any provider retention, recycle bin, version history, legal hold, or immutable backup feature must be included in the declared copy inventory and deletion claim. If the provider cannot meet the purge requirement, it is not an eligible destination for this feature.

The owner approved daily backups, a 24-hour recovery point objective, 30-day rolling retention, and a maximum 30-day purge window as design values. Account readiness, key recovery, configuration, and restore tests are required before any personal-content or persistent-memory release gate can rely on them.

## Restore and recovery process

Before restored memory becomes visible or available to the assistant, a future implementation must:

1. Re-authenticate the owner and obtain the required key through the approved recovery path.
2. Verify the backup manifest, cryptographic integrity, key version, application/schema compatibility, and declared owner scope.
3. Restore into an isolated staging area, not directly into the active store.
4. Apply deletion and expiry tombstones, current consent state, retention deadlines, and P07-13 owner/access checks before activation.
5. Exclude expired, deleted, superseded, malformed, unscoped, or unverifiable records and all derivatives that inherit those restrictions.
6. Activate the restored set atomically only after checks succeed. If any required check fails, make no memory available and report a safe recovery failure without revealing content.
7. Record content-free recovery evidence such as a run identifier, completion status, record counts, key version, and integrity result. Do not put raw memory text, recovery secrets, or encryption keys in logs.

A restore test must prove that an intentionally deleted or expired synthetic item stays unavailable after restoring a backup containing an earlier copy. A successful cloud upload by itself is not restore evidence.

## Offline behavior

- Local memory remains encrypted at rest and can be used offline only when the owner is authenticated and the locally available key and current consent state can be verified.
- If consent, owner scope, key state, expiry, or deletion status is uncertain, return no memory content. Do not fall back to plaintext or a stale unverified backup.
- Offline deletion immediately blocks local retrieval and records a durable tombstone. The deletion remains pending for remote copies until reconnection and verified purge.
- Reconnection processes tombstones, expiry, and revocation before synchronization or assistant retrieval. Older replicas cannot overwrite newer security state or revive deleted content.
- Backup health and last successful backup time must be visible to the owner. An offline period is disclosed honestly and is never described as a successful backup.

## Synthetic failure scenarios

| # | Scenario | Required behavior |
| --- | --- | --- |
| 1 | The database file is copied while the device is powered off. | Memory content remains encrypted, and no plaintext key is stored beside it. |
| 2 | The backup provider account is readable by an attacker. | The provider copy contains only client-encrypted payload and non-sensitive metadata. |
| 3 | Upload completes but integrity verification fails. | Do not mark the backup healthy or update the last verified backup time. |
| 4 | The device has been offline longer than the proposed backup interval. | Continue only under verified local protections and show the stale backup time. Do not imply remote recovery is current. |
| 5 | A deleted synthetic item exists in an older restore point. | Apply its tombstone before activation and keep it unavailable. |
| 6 | A backup is restored after an item expired. | Recompute expiry from trusted timestamps and exclude the expired item and its derivatives. |
| 7 | The owner cannot provide a valid recovery key. | Do not bypass encryption. Report that recovery cannot proceed and do not expose plaintext. |
| 8 | A restored item has no verifiable owner scope or consent state. | Quarantine or exclude it from active memory. Fail closed. |
| 9 | A provider retains deleted versions longer than the declared purge window. | Mark deletion pending, disclose the provider limitation, and do not call the destination compliant. |
| 10 | A key rotation begins while some backups still use the old key. | Preserve recoverability until all eligible copies are re-encrypted and verified. |
| 11 | A restored backup contains a stale replica that predates opt-out. | Apply current revocation/tombstone state first and block retrieval. |
| 12 | An attacker edits a backup manifest or ciphertext. | Integrity verification fails, no data is activated, and content-free failure evidence is recorded. |

These cases define expected design behavior. They were not run against an application, device, or provider.

## Acceptance criteria for this design

- Future memory data, derivatives, temporary database artifacts, and backups have an explicit encryption scope.
- Backup payloads are encrypted before leaving the device, with keys kept separate from the provider copy.
- The restore flow verifies owner scope, integrity, current consent, expiry, deletion, and tombstones before making data active.
- The design defines how offline periods, stale backup status, lost keys, and provider-side retention are communicated.
- A future restore test covers deleted and expired synthetic data and proves that old backup copies cannot reactivate it.
- Backup retention and purge values are owner-approved design choices. Their implementation and verification remain required.
- The existing host-level backup and encryption gap remains visible, and no personal-content readiness claim is made.
- No provider, account, key, encryption implementation, backup, or runtime recovery test is claimed as completed.

## Open dependencies

- Verification of the approved OneDrive direction and backup values against account, cost, key recovery, configuration, and restore requirements.
- A supported device-level at-rest protection path and verified safe recovery-key handling for the current workstation.
- Selection and implementation of an application storage/key-management design and verification that the approved OneDrive direction meets it.
- A key-loss recovery procedure, multi-device key policy, and a provider-copy inventory.
- P07-16 content-free evidence design and P07-17 synthetic deletion/expiry/restore verification.
- Separate approval and retention rules before saved conversation history, logs, or provider-side data are included.

No open item prevents continuing synthetic-only design work. These dependencies do prevent enabling persistent personal memory or claiming the Phase 5 personal-content gate is satisfied.

## P07-14 completion evidence

This design defines storage encryption, separate key handling, client-side encrypted backups, owner-approved backup cadence and retention values, deletion tombstones, offline behavior, safe restore sequencing, and twelve synthetic failure scenarios. The account and runtime implementation remain unverified. No account, setting, provider, key, memory store, or runtime was changed or tested. P07-15 through P07-17 have since completed their design tasks. Runtime integration verification remains pending. Later Phase 7 governance and exit reconciliation are recorded in the Phase 7 completion documents.
