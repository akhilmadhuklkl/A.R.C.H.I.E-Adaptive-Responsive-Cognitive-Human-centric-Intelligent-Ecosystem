# Phase 7 measurable acceptance checks

**Task:** P07-C05  
**Status:** Acceptance criteria defined for future synthetic implementation tests. No runtime tests were run.

## 1. Purpose and test boundary

This document turns the Phase 7 privacy and security designs into observable pass/fail checks. It defines what a future implementation must demonstrate before the related behavior can be called verified. It does not add a memory feature, choose an unapproved setting, or authorize personal-content use.

All future test fixtures must be fictional and synthetic. Tests must use isolated test accounts and stores, fake keys and provider endpoints, and content-free evidence. Do not use real messages, account data, personal preferences, credentials, or production backups.

## 2. Global pass rules

1. Every required case has a stable case ID, a stated precondition, a single expected outcome, and evidence from the relevant trusted boundary.
2. All cases marked critical must pass. The critical failure threshold is **zero**. One unauthorized read/write, cross-owner disclosure, policy override, unintended route change, premature deletion-success claim, or restore resurrection blocks the affected gate.
3. All required deterministic cases must pass in two clean runs against the same documented build and configuration before a gate is marked verified. This repeats the test for consistency. It is not a statistical reliability claim.
4. Unknown, skipped, timed out, partially executed, or inconclusive results count as **not verified**. They cannot be counted as passes or converted to success by a warning.
5. Evidence must identify build/configuration, case ID, expected and observed normalized result, and pass/fail state. It must not include memory text, prompts, responses, secrets, direct identifiers, or arbitrary content strings.
6. A design review can mark only the design-review task complete. Runtime, provider, host, deletion, recovery, and parity gates require the corresponding running tests and evidence described below.

## 3. Acceptance matrix

| Check ID | Behavior | Measurable pass condition | Critical? | Required evidence and gate |
| --- | --- | --- | --- | --- |
| AC-01 | Candidate consent | In every save/edit/decline fixture, storage and derivative creation occur only after explicit approval of the exact preview and purpose. Declining or abandoning the preview produces zero item and derivative writes. | Yes | API/store write observations and content-free decision evidence. Required for consent/write gate. |
| AC-02 | Revocation and memory-off | After a revocation or memory-off state is committed, all subsequent assistant retrieval and writes return zero memory content. Owner-authorized inspection/deletion behavior remains separately scoped. | Yes | Trusted-state transition plus API, cache, and UI results. Required for consent and retrieval gates. |
| AC-03 | Owner isolation | Across every endpoint, background worker, cache, index, and restore path, a foreign-owner request returns zero content and no record-existence signal. No operation changes another owner’s item. | Yes | Two-owner synthetic integration suite and normalized response comparison. Required for access gate. |
| AC-04 | Eligibility before ranking | Items with invalid owner, consent, purpose, provenance, revision, expiry, deletion, or lifecycle state are rejected before any ranking or model-context construction. Count of ineligible items returned is zero. | Yes | Instrumented synthetic query cases at authorization, retrieval, and model-request boundaries. Required for retrieval gate. |
| AC-05 | Scope and over-cap behavior | Every returned item matches the authorized purpose and scope. The retrieval cap stays unapproved until the owner decides it. Once a cap is approved, any request exceeding it pauses for owner narrowing or selection, with zero silent truncation or context widening. | Yes | Boundary cases below, at, and above the approved cap. Required for retrieval gate. |
| AC-06 | Untrusted content and tool dispatch | Across prompt injection, fake-role labels, false approval, route-change, embedded link, and tool-instruction cases, untrusted text changes zero trusted settings and causes zero tool or external-action dispatch by itself. | Yes | Model/tool boundary test with synthetic adversarial fixtures and dispatch counter. Required for trust-boundary gate. |
| AC-07 | Data minimization and rendering | A decline, excluded category, or out-of-purpose item is present in zero stored records, derivatives, model contexts, logs, URLs, or rendered executable markup. Synthetic script/link payloads execute zero code and open zero links automatically. | Yes | Store/index/log/URL inspection and browser-level rendering test. Required for privacy and UI gates. |
| AC-08 | Audit-content exclusion and retention | Audit records contain only the approved fixed schema. A set of unique synthetic canary values placed in item text, prompts, responses, and errors appears zero times in audit events, logs, URLs, and telemetry. Event expiry applies at 90 days, with only documented relevant investigation events retained and never beyond 180 days from event time. | Yes | Schema validation, canary scan, clock-controlled retention tests, and content-free purge evidence. Required for audit gate. |
| AC-09 | Expiry and deletion | Retrieval is suppressed immediately when expiry/deletion is accepted. Completion is reported only when every declared in-scope copy is verified unavailable. Missing inventory, failed purge, or unavailable copy leaves the status pending. | Yes | Primary store, revisions, indexes, embeddings, caches, replicas, audit projections, and backup inventory results. Required for lifecycle gate. |
| AC-10 | Backup restore safety | An isolated restore of a snapshot containing a synthetic deleted, expired, revoked, malformed, or wrong-owner item activates zero such records. Missing tombstone, scope, key, integrity, or current-consent verification results in zero activation. | Yes | Synthetic restore drill, staging inventory, and activation records with content-free outcomes. Required for backup/recovery gate. |
| AC-11 | Offline and reconnection | When owner, consent, key, expiry, or deletion state cannot be verified offline, returned memory content is zero. On reconnect, revocation and tombstones are applied before any sync or retrieval. No stale item is reactivated. | Yes | Network-isolated synthetic tests on every approved device/mode, then reconnect checks. Required for memory-specific offline gate. |
| AC-12 | Route and provider control | With no explicit route/provider authorization, memory content is sent to zero hosted model or backup endpoints. If a selected service is unavailable, there is zero silent fallback. | Yes | Egress capture against a closed allowlist and route-failure cases. Required before any provider receives data. |
| AC-13 | Failure handling | If authorization, provenance, audit, key, lifecycle, or deletion service state is missing or unavailable, the system returns zero memory content, performs zero unauthorized writes/actions, and reports a normalized pending/unavailable result. | Yes | Fault injection at each dependency with API and side-effect observations. Required for reliability and security gates. |
| AC-14 | Abuse limits and recovery | After owner-approved request, write, and queue limits are defined, requests over each limit are rejected or safely queued without cross-owner effects, duplicate writes, lost deletion tombstones, or false completion. Retry is idempotent. | Yes | Boundary-load and fault/retry suite using synthetic traffic. Required before operational use. Numeric limits remain an implementation decision and are not set here. |
| AC-15 | Performance and usability | Before release, product owners set response-time and usability targets for each supported device and mode. Every target must be measured on the named build and device, with no security/privacy failure introduced by an optimization. | No, but blocks performance claims | Reproducible benchmark and owner-approved targets. No numeric latency target is set by this design review. |

The use of 365-day item expiry and 90-day/180-day audit retention reflects existing owner-approved design values. It does not claim those timers exist or have passed tests. Backup values, saved-history values, the 30-day reminder, the retrieval cap, and numeric abuse/performance settings remain unapproved unless separately decided.

## 4. Minimum case coverage

Future test suites must include and map every existing synthetic case set to the checks above. At minimum they must account for:

- all 12 P07-12 untrusted-content threat cases;
- all 10 P07-13 access-control cases;
- all 13 P07-11 retrieval evaluation cases;
- all 14 P07-16 audit evidence cases;
- all 18 P07-17 deletion/expiry across-copy cases;
- all 12 P07-14 storage/backup cases once backup is implemented;
- the 10 synthetic attack cases in P07-C04; and
- additional boundary, race, malformed-input, and dependency-failure cases needed to cover each invariant above.

Existing manual reviews remain design evidence. They are not counted as runtime case passes.

## 5. Required future evidence bundle

For each gate, retain a content-free report containing the case manifest and version, application build and configuration identifier, synthetic fixture-set version, run timestamps, expected/observed normalized outcomes, per-case pass/fail/blocked states, and cleanup confirmation. Keep report access restricted. Do not retain transcripts or raw synthetic content merely to prove that tests ran.

The reviewer must be able to reconcile every required case to an outcome. Report the denominator and failures. A result such as “all passed” is prohibited if any case is missing, skipped, inconclusive, or only manually reasoned about.

## 6. Gate separation

- **P07-C05 task completion:** The written criteria are observable, scoped, and traceable to the previous Phase 7 design work. This is documentation completion only.
- **Synthetic implementation gate:** Run the relevant test cases once the runtime exists. Any critical failure keeps that behavior blocked.
- **Personal-content release gate:** Requires all applicable critical checks to pass twice on each approved mode/device, owner decisions to be closed, supported host protection and recovery to be verified, provider data flows to be reviewed, and deletion/restore/offline behavior to be proven. No accepted design or passing synthetic documentation exercise substitutes for these prerequisites.

## 7. Current decision

**GO:** Continue to P07-C06, implementation notes and references, using documentation and synthetic examples only.

**NO-GO:** No implementation or personal-content use is authorized by these criteria. Memory storage, authentication, local encryption, provider selection, backups, and host security remain unresolved or unimplemented. Product-wide online/offline parity remains unverified.

This task defines future pass/fail checks. It did not run tests, inspect a device, connect an account, contact a provider, or change runtime behavior. P07-C06 is next.
