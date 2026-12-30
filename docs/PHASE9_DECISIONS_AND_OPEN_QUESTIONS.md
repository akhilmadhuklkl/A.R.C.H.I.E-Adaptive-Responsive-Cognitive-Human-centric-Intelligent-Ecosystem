# Phase 9 P09-C02 decisions and open questions

**Task** P09-C02 · **Status** Complete as a decision register update · **Phase** Personal productivity

## Decisions already recorded

| Decision                 | Recorded direction                                                                                 | Boundary                                                           |
| ------------------------ | -------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| Productivity order       | A.R.C.H.I.E.-managed tasks and reminders first, daily planning second, read-only calendar third    | Owner-confirmed planning direction.                                |
| First integration target | Local A.R.C.H.I.E.-managed tasks and reminders                                                     | No Google or other account connection is selected.                 |
| Initial client           | Desktop browser web application                                                                    | Mobile, watch, and other devices are later work.                   |
| Current previews         | Synthetic task, reminder, planning, calendar, connection, permission, expiry, and outcome examples | They do not process personal content or prove production behavior. |
| Spending                 | No monthly spending limit is set for now                                                           | This does not authorize paid services or hosted-provider use.      |
| Phase order              | Continue one task at a time within Phase 9                                                         | Phase 10 and later phases have not started.                        |

## Open decisions and owners

| Open decision                                                  | Current state                                                                                                                                                                                                                                     | Decision owner                                                    | Close when                                                                            |
| -------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------- | ------------------------------------------------------------------------------------- |
| Local task and reminder identity and access control            | The previews use temporary local sessions. The durable owner identity, authentication, session lifecycle, and isolation model are not implemented.                                                                                                | Project owner, with engineering and security review               | Before persistent task or reminder data is enabled.                                   |
| Durable storage and encryption                                 | No persistent personal task/reminder store or verified protected key path is enabled. Database, journal, temporary-file, and backup protection need an implementation review.                                                                     | Engineering and security, with project-owner approval             | Before real task or reminder content is stored.                                       |
| Task/reminder retention, deletion, export, backup, and restore | These records have no owner-approved lifecycle policy. Phase 7 memory retention does not automatically define task/reminder retention. The previously approved OneDrive direction does not verify that these records are included or recoverable. | Project owner, with privacy and engineering review                | Before persistent personal use, backup configuration, or a recovery claim.            |
| Offline and cross-device scope                                 | The first target is one browser-based desktop experience. Persistent offline behavior and secure cross-device synchronization are unverified.                                                                                                     | Project owner, with engineering and security review               | Before claiming offline support or adding mobile/watch synchronization.               |
| Reminder and notification behavior                             | Sample reminders do not schedule notifications. Permission, foreground/background behavior, missed or delayed delivery, recurrence, and cancellation need decisions and tests.                                                                    | Project owner, with engineering review                            | Before enabling notification delivery.                                                |
| Future provider and OAuth scope                                | Google and other accounts are deferred. Exact provider, workflow, API methods, permissions, token protection, reconnect, and revocation are unselected.                                                                                           | Project owner, with security and integration review               | Before creating a provider client or requesting account access.                       |
| Model processing for personal productivity content             | Current previews do not send personal content to a model. Local versus hosted processing and permitted data fields need a separate decision.                                                                                                      | Project owner, with privacy and security review                   | Before sending any real task, reminder, or calendar content to an inference provider. |
| External action execution and recovery                         | P09-18 defines a content-minimizing outcome schema only. There is no executor, durable receipt, retry, idempotent recovery, or live provider path.                                                                                                | Project owner, with engineering and security review               | Before any external write is implemented or enabled.                                  |
| Supported browser matrix and test-runner lifecycle             | The complete browser test environment has a known lifecycle limitation. Supported browsers and reliable test completion evidence are not closed.                                                                                                  | Engineering and QA, with project-owner acceptance                 | Before browser release acceptance or personal-content use.                            |
| Measurable quality and release thresholds                      | Phase 9 has not yet established complete acceptance measures for storage, privacy, online/offline workflows, accessibility, recovery, or browser reliability.                                                                                     | Project owner, with engineering, privacy, security, and QA review | In P09-C05 before proposing release readiness.                                        |

## Ownership and sequence

The project owner retains product, privacy, consent, provider, retention, and paid-use decisions. Engineering and security provide feasible options and implementation evidence. QA owns repeatable test evidence. A technical recommendation does not close an owner decision or clear a release gate by itself.

P09-C03 is complete and records privacy implications against this register. P09-C04 security threat review is complete. P09-C05 defines observable acceptance checks. P09-C06 records implementation notes and references. P09-C07 reviews failures and recovery. P09-C08 records evidence and lessons. These tasks must preserve each open decision until its actual owner closes it.

## Current boundary

No new provider, account, permission, budget, retention period, storage technology, notification guarantee, or external action has been approved by this register. The project remains in synthetic/design work. Personal-content use and live external actions remain NO-GO until their separate protection, privacy, recovery, and verification gates are met.

## Acceptance evidence

- Existing owner-confirmed choices are separated from undecided implementation and release choices.
- Each open question has an accountable decision owner and a close condition.
- The existing spending statement is preserved as no limit set and no paid use authorization.
- Previously approved backup direction is not misrepresented as verified task/reminder backup coverage.
- P09-C03 privacy impact review is complete. P09-C04 security review is complete. P09-C05 measurable acceptance checks is next. No later phase has started.

## Completion record

P09-C02 is complete as a decision register update. It records confirmed direction, open questions, responsible owners, and close conditions without introducing new owner approvals. P09-C03 privacy impact review is complete. P09-C04 security review is complete. P09-C05 measurable acceptance checks is next.

## P09-C03 completion update

P09-C03 privacy impact review is complete as a source-and-document review in `PHASE9_PRIVACY_IMPACT_REVIEW.md`. The review preserves every open decision and release gate. P09-C04 security review is complete. P09-C05 measurable acceptance checks is next.
