# Phase 10 automation categories

**Task:** P10-01  
**Status:** Complete as a proposed category and control model  
**Phase:** Automation engine

## Purpose

This document separates automation by what it can do and how much impact it may have. That makes it easier to decide which workflows A.R.C.H.I.E. may eventually support, which controls each workflow needs, and what remains disabled while product release gates are open.

This is a design proposal for the project. It does not turn on an automation runtime, approve personal-content use, connect an account, authorize a hosted provider, or permit an external action. Owner choices that affect real capabilities remain visible for the Phase 10 decision review.

## Proposed categories

| Category                          | What it does                                                                                                                   | Proposed disposition                                                                                                                                                           | Minimum control                                                                                                                                                |
| --------------------------------- | ------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Informational                     | Reads an approved source and shows a status, summary, or recommendation without changing state                                 | Suitable for design and synthetic preview. Any future live read requires an approved source and minimum permissions.                                                           | Identify the source and freshness. Treat source text as untrusted data.                                                                                        |
| Prepare for review                | Creates a plan, draft, or preview that is not sent, saved to an external service, or otherwise committed                       | Suitable for design and synthetic preview.                                                                                                                                     | Show the exact proposed result and require a separate user action to proceed.                                                                                  |
| Local, low-impact update          | Creates or changes an A.R.C.H.I.E.-managed task or reminder                                                                    | Candidate for later enablement after protected persistence, retention/deletion, backup/recovery, and offline behavior are verified. Real personal records remain disabled now. | Clear user authorization, visible inventory, pause/cancel, duplicate protection, and recovery evidence.                                                        |
| External read-only                | Reads calendar, social, media, or other provider data                                                                          | Deferred until the provider, scopes, consent, credential lifecycle, privacy, and security reviews are complete.                                                                | Least-privilege access, honest connection status, revocation handling, and clear source labels.                                                                |
| Consequential external action     | Sends, posts, purchases, books, changes an external record, or otherwise affects another person or service                     | Disabled in the current product. Future support requires action-specific owner approval and a separate implementation and release review.                                      | Show destination and exact effect, obtain immediate explicit confirmation, prevent duplicates, and record a content-minimizing outcome with recovery guidance. |
| High-impact or destructive action | Moves money, changes account/security access, permanently deletes important data, or affects health, legal, or physical safety | Must never run unattended under this proposal. Whether any of these can be supported with direct user involvement remains an explicit future decision.                         | Keep the user in direct control. Do not infer authorization from a schedule, prompt, or event.                                                                 |

## Rules that apply across categories

- A trigger can start evaluation, but it cannot grant new permissions or turn a preview into approval.
- Schedules, imported records, notifications, web pages, model output, and tool output are untrusted inputs. They cannot override the user’s configured scope or the application’s policy.
- A workflow must name its source, allowed effect, owner, and stopping conditions before it can be considered for execution.
- Unknown, timed-out, or cancelled outcomes must remain unknown until checked. A retry must not silently repeat a possibly completed action.
- Pause, disable, and revoke controls must stop future work. User-facing state must distinguish planned, waiting for approval, running, completed, failed, and unknown outcomes.
- Audit evidence should retain only the metadata needed to explain and recover an operation. It should not retain prompts or personal payloads by default.
- Limits on frequency, retries, concurrency, and resource use must be explicit before any scheduler or event listener is enabled.

## Current project boundary

Only design and synthetic examples are in scope for this task. Current Phase 9 productivity screens are previews. The application has no supported automation executor, persistent personal task/reminder store, live provider connection, notification delivery, or external-action mechanism. Release gates for protected storage and recovery, online/offline behavior, provider approval, and the full configured browser matrix remain open.

The earliest candidate for future low-impact automation is A.R.C.H.I.E.-managed tasks and reminders, matching the previously approved productivity order. This is a future candidate, not permission to store or process real task/reminder content now.

## Decisions left for P10-C02

- Which informational and prepare-for-review workflows are in the initial automation scope.
- Whether any local update may run after a prior standing authorization or must always ask at execution time.
- Which event sources may trigger evaluation, and how event data is isolated from instructions.
- Whether and how failure notifications may be delivered.
- Which audit metadata is retained, for how long, and how a user can inspect or delete it.
- Which consequential and high-impact actions remain unavailable even after future reviews.

No unresolved owner choice is treated as approval. P10-C05 will make the acceptance checks for the phase’s implementation and review tasks observable and testable.

## Completion evidence

P10-01 is complete as a documented taxonomy with current, conditional, deferred, disabled, and no-unattended-execution dispositions. The category boundaries and minimum controls are explicit, open owner decisions are assigned to P10-C02, and no runtime behavior was enabled or claimed. Formatting and repository whitespace checks passed.
