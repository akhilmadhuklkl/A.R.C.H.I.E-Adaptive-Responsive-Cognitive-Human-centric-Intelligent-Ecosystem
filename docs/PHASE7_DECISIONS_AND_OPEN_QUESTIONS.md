# Phase 7 decisions and open questions

**Task:** P07-C02  
**Status:** Governance record complete. Open questions remain open until their listed owner supplies a decision or evidence.

## Confirmed decisions and boundaries

| Topic | Recorded decision or boundary | Evidence and limit |
| --- | --- | --- |
| Active memory item lifetime | Maximum 365 days from creation or the latest explicit item-specific confirmation | Owner-approved design value. It does not authorize implementation or personal-data use. |
| Detailed memory access-event retention | 90 days by default. Only relevant events for a documented unresolved security investigation may be kept, for the shortest necessary time and no longer than 180 days from each event. | Owner-approved design value. Store and purge behavior have not been implemented or verified. |
| Personal memory release | Personal-content use remains NO-GO. Phase 7 design work remains synthetic-only. | P07-18 and P07-C01. No memory runtime is available. |
| Online and offline product requirement | Both modes remain a project requirement. | Product-wide or memory-feature parity has not been implemented or verified. |
| Monthly spending limit | No limit is set for now. | This does not authorize paid services or unlimited spending. Discuss a limit before enabling paid services or infrastructure. |
| Backup direction | A cloud backup destination was preferred for future consideration. | No specific provider or account is selected or configured. The earlier recorded device checks found no Windows Backup versions and C: and D: fully decrypted. Current host state was not rechecked here. |

## Open questions and closure owners

| ID | Open question | Current proposal or known state | Closure owner | Closure evidence required | What remains blocked meanwhile |
| --- | --- | --- | --- | --- | --- |
| Q1 | Should saved conversation history be offered, and what save, retention, reminder, renewal, and deletion behavior should apply? | Off by default, saved per conversation, 90-day retention, and 14-day reminder are proposals. History is separate from memory and excluded from ordinary memory retrieval. | Project owner for product behavior, then implementation owner for verification | Explicit owner decision on the values and scope, followed by privacy/security review and synthetic implementation tests before enablement | Saved-history implementation and personal-content use |
| Q2 | Should the generic memory-expiry reminder be 30 days before expiry? | Proposed in the retention design. The 365-day maximum itself is already approved. | Project owner | Explicit approval or replacement of the reminder timing and wording | Reminder implementation only. The approved expiry maximum remains recorded. |
| Q3 | Which backup provider and account should be used, and should the proposed daily cadence, 24-hour recovery point objective, 30-day restore-point retention, and 30-day maximum purge window be adopted? | Cloud backup is the preferred direction, but the provider/account is unspecified. All four operating values remain proposals. | Project owner for provider and values; security/implementation owners for suitability and tests | Provider and account choice, cost review, key/recovery plan, approved values, and successful synthetic backup/restore/deletion tests | Backup implementation, recovery claims, and personal-content use |
| Q4 | Is a maximum of three memory items per request an acceptable product limit? | Provisional design limit. P07-11 found the synthetic pause-and-ask behavior consistent, but did not validate usefulness or runtime quality. | Project owner for product limit; retrieval implementation owner for measured evaluation | Explicit product decision plus implementation evaluation showing safe behavior at and above the limit | Retrieval implementation and claims about acceptable relevance/coverage |
| Q5 | Which devices and operating conditions are supported for persistent memory, including offline behavior and local retention? | Online and offline are required overall. No supported-device matrix or memory-specific parity evidence is established. | Project owner for supported scope; platform/security owners for feasibility and verification | Approved device/mode matrix, threat and recovery review, and tests for each supported mode | Personal-content use on any unverified device or mode, and all parity claims |
| Q6 | What is the approved host-protection and recovery path for this workstation and future supported devices? | Existing Phase 5 records report no backup versions and decrypted C: and D: volumes. Those historical checks are not a current device-state measurement. | Device owner for configuration decisions; project security owner for required evidence | Current at-rest protection evidence, secure recovery-key handling, independent backup evidence, and a successful recovery exercise | Personal-content use on affected devices |
| Q7 | What storage, authentication, key-management, and independent-provider architecture will enforce the designed owner scope and lifecycle? | No production memory store, authenticated access path, lifecycle service, audit store, index, replica, backup, or key-management service is implemented. | Engineering and security owners, with project-owner approval for material data/provider choices | Architecture decision record, threat/privacy review, access-control tests, and verified lifecycle/recovery tests | Runtime implementation and release readiness |
| Q8 | Which audit event purge and backup-copy rules will implement the approved 90-day/180-day retention? | Retention period is approved; durable audit storage and purge verification are absent. Backup event handling must remain within approved retention. | Engineering/security owners; project owner for any policy exception | Implemented content-free event store, purge evidence, investigation-hold audit, restore/tombstone tests, and access review | Audit-history feature and any claim that retention is enforced |
| Q9 | Are the candidate memory categories and exclusions in P07-03 acceptable as the eventual product allowlist? | P07-03 is a conservative proposal. Category membership alone never grants consent, and excluded sensitive or third-party content remains out of scope for the current design. | Project owner after privacy review | Explicit category-scope decision and privacy review against actual data flows | Memory category implementation and personal-content use |

## Order for closure

1. Keep every proposal labeled as a proposal until its named owner closes it. No default in this document silently becomes an approved setting.
2. Before runtime implementation, close the product choices that affect user consent, saved history, reminders, retrieval limits, categories, supported devices, backup provider, and operating values.
3. Engineering and security owners then document the architecture and produce evidence for authentication, encryption/key recovery, access controls, audit retention, deletion, backup, restore, and offline behavior.
4. Reassess the personal-content gate only after current host protection and recovery are evidenced and the required runtime and lifecycle tests pass. Approval of a design value alone does not clear that gate.

## What this task does not decide

This record does not choose a cloud provider, configure a device or account, approve paid use, enable memory or saved history, set a spending limit, or claim that any runtime behavior works. It does not change the 365-day memory-item maximum or the approved 90-day/180-day audit-event retention. It captures the current decision state for the next sequential Phase 7 governance task. P07-C03, privacy impact review, is next.
