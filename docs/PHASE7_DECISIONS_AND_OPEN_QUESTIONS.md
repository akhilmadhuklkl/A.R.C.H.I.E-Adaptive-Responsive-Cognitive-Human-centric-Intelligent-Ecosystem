# Phase 7 decisions and open questions

**Task:** P07-C02  
**Status:** Product-owner design decisions are recorded. Runtime and host evidence remain open under the Phase 7 release register.

## Confirmed decisions and boundaries

| Topic | Recorded decision or boundary | Evidence and limit |
| --- | --- | --- |
| Active memory item lifetime | Maximum 365 days from creation or the latest explicit item-specific confirmation | Owner-approved design value. It does not authorize implementation or personal-data use. |
| Detailed memory access-event retention | 90 days by default. Only relevant events for a documented unresolved security investigation may be kept, for the shortest necessary time and no longer than 180 days from each event. | Owner-approved design value. Store and purge behavior have not been implemented or verified. |
| Saved conversation history | Off by default, saved per conversation, 90-day retention, generic 14-day pre-expiry reminder, explicit renewal and deletion | Owner-approved design. No history feature or storage is enabled. |
| Memory expiry reminder | Generic reminder 30 days before item expiry | Owner-approved design. No reminder service is implemented. |
| Retrieval cap | At most three memory items per request. Pause and ask the owner to narrow or choose if more are needed. | Owner-approved design. Runtime behavior and quality remain untested. |
| Candidate memory categories | Approve the six non-sensitive P07-03 categories, with explicit item-specific consent still required. Retain P07-03 exclusions. | Owner-approved design. This does not authorize data collection or personal-content use. |
| Initial device scope | Desktop browser first. Both online and offline support are required and each mode must pass its own tests. Mobile and watch remain later work. | Owner-approved scope. Memory-specific parity is unverified. |
| Backup policy | OneDrive direction, daily cadence, 24-hour recovery point objective, 30-day restore-point retention, and maximum 30-day purge window | Owner-approved design values. Account, cost, recovery plan, configuration, and restore test are unverified. No spending limit is set and paid use is not authorized. |
| Personal memory release | Personal-content use remains NO-GO. Phase 7 design work remains synthetic-only. | P07-18 and P07-C01. No memory runtime is available. |
| Online and offline product requirement | Both modes remain a project requirement. | Product-wide or memory-feature parity has not been implemented or verified. |
| Monthly spending limit | No limit is set for now. | This does not authorize paid services or unlimited spending. Discuss a limit before enabling paid services or infrastructure. |
| Current host state | Earlier owner-provided checks indicated host-protection and independent-backup gaps. | Historical evidence only. A current read-only query in this session was denied because the shell was not elevated. |

## Open questions and closure owners

| ID | Open question | Current proposal or known state | Closure owner | Closure evidence required | What remains blocked meanwhile |
| --- | --- | --- | --- | --- | --- |
| Q1 | Should saved conversation history be offered, and what save, retention, reminder, renewal, and deletion behavior should apply? | **Closed by owner.** Off by default, saved per conversation, 90-day retention, generic 14-day pre-expiry reminder, explicit renewal and deletion. History remains separate from memory and excluded from ordinary memory retrieval. | Project owner decision recorded; implementation owner for verification | Approved design values recorded. Privacy/security review and synthetic runtime tests remain required before enablement. | History implementation and personal-content use |
| Q2 | Should the generic memory-expiry reminder be 30 days before expiry? | **Closed by owner.** 30 days before expiry. The 365-day maximum remains approved. | Project owner decision recorded | Implement and test reminder timing and wording before enablement. | Reminder implementation only |
| Q3 | Which backup provider and values should be used? | **Closed as design policy.** OneDrive direction, daily cadence, 24-hour recovery point objective, 30-day restore-point retention, and maximum 30-day purge window. Account and actual cost are unverified. | Project owner decision recorded; security/implementation owners for readiness and tests | Verify account, cost, key/recovery plan, configuration, and successful synthetic backup/restore/deletion tests before use. | Backup configuration, recovery claims, and personal-content use |
| Q4 | Is a maximum of three memory items per request an acceptable product limit? | **Closed by owner.** Maximum three. Pause and ask the owner to narrow or choose if more appear necessary. | Project owner decision recorded; retrieval implementation owner for measured evaluation | Runtime evaluation showing safe behavior at and above the limit. | Retrieval implementation and claims about acceptable relevance/coverage |
| Q5 | Which devices and operating conditions are supported for persistent memory? | **Closed by owner for initial scope.** Desktop browser first. Both online and offline are required, with separate tests before support claims. Mobile and watch remain later work. | Project owner decision recorded; platform/security owners for feasibility and verification | Approved device/mode scope recorded. Threat, recovery, and parity tests remain required. | Personal-content use on unverified modes and all parity claims |
| Q6 | What is the approved host-protection and recovery path for this workstation and future supported devices? | Earlier Phase 5 records indicated host-protection and backup gaps. Those historical checks are not a current device-state measurement. | Device owner for configuration decisions; project security owner for required evidence | Current at-rest protection evidence, secure recovery-key handling, independent backup evidence, and a successful recovery exercise | Personal-content use on affected devices |
| Q7 | What storage, authentication, key-management, and independent-provider architecture will enforce the designed owner scope and lifecycle? | No production memory store, authenticated access path, lifecycle service, audit store, index, replica, backup, or key-management service is implemented. | Engineering and security owners, with project-owner approval for material data/provider choices | Architecture decision record, threat/privacy review, access-control tests, and verified lifecycle/recovery tests | Runtime implementation and release readiness |
| Q8 | Which audit event purge and backup-copy rules will implement the approved 90-day/180-day retention? | Retention period is approved; durable audit storage and purge verification are absent. Backup event handling must remain within approved retention. | Engineering/security owners; project owner for any policy exception | Implemented content-free event store, purge evidence, investigation-hold audit, restore/tombstone tests, and access review | Audit-history feature and any claim that retention is enforced |
| Q9 | Are the candidate memory categories and exclusions in P07-03 acceptable as the eventual product allowlist? | **Closed by owner.** Approve the six non-sensitive P07-03 categories. Item-specific affirmative consent remains required. The listed exclusions remain excluded. | Project owner decision recorded; privacy/security review of implemented data flows | Implement and review the allowlist against actual data flows before enablement. | Memory category implementation and personal-content use |

## Order for closure

1. Keep every proposal labeled as a proposal until its named owner closes it. No default in this document silently becomes an approved setting.
2. Product choices listed in Q1–Q5 and Q9 are now recorded. Keep the OneDrive account, cost, recovery plan, and actual configuration unverified until checked.
3. Engineering and security owners must document architecture and produce evidence for authentication, encryption/key recovery, access controls, audit retention, deletion, backup, restore, and offline behavior.
4. Reassess the personal-content gate only after current host protection and recovery are evidenced and the required runtime and lifecycle tests pass. Approval of a design value alone does not clear that gate.

## What this task does not decide

This record selects OneDrive as the approved backup direction and records the owner-approved backup policy values. It does not connect an account, configure backup, approve paid use, enable memory or saved history, set a spending limit, or claim that runtime behavior works. It does not change the 365-day memory-item maximum or the approved 90-day/180-day audit-event retention. Current release blockers and Phase 7 exit status are summarized in `PHASE7_EXIT_GATE_RECONCILIATION.md`.
