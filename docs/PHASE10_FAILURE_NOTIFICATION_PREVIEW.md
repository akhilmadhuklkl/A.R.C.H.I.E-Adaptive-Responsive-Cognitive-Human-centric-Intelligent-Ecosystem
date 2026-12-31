# Phase 10 P10-13 failure notification preview

## Outcome

P10-13 adds a synthetic preview for two distinct terminal states: a confirmed failure and an unknown outcome. The sample in-app notices are short, tell the owner what is known, and direct them to review the run. An unknown outcome explicitly says to check status before considering a retry.

## Proposed behavior

- Notify only after a run reaches a final confirmed-failure or unknown state. Do not notify for every transient retry.
- Use an in-app notice as the only proposed initial channel. Email, push, SMS, social messaging, and notification delivery guarantees need separate owner decisions and provider/privacy reviews.
- Keep the notice content-free. Do not include task/event/message text, action content, external destination, credentials, raw provider response, or raw exception text. Show a normalized reason only after the owner opens the protected run detail view.
- Suppress duplicate notices for the same run and terminal-state transition. A later state correction should be a separate, auditable transition.
- For a confirmed failure, invite review before the owner decides what to do. For an unknown outcome, require reconciliation before another attempt and do not imply that the action failed.
- If a future notification cannot be delivered, record a normalized delivery outcome and preserve the run state. Do not silently retry a notification without bounded retry and duplicate-suppression rules.

These are candidate behavior rules. They do not establish an owner-approved channel, alert frequency guarantee, delivery SLA, or retention period.

## Current application boundary

The app displays fixed text only. Buttons switch the local preview between confirmed failure and unknown outcome. No notice is stored or delivered, and no provider or operating-system notification API is used. P10-C02 and the product privacy, security, durability, and release decisions remain open.

## Verification

Unit tests check the message distinction and content-minimizing text. Browser tests switch the preview to unknown and verify its no-retry guidance and absence of provider requests. The tracker records the complete local checks.

## Follow-on

P10-14 is complete as a static event-data security preview. P10-15 is next in numerical order. This preview does not authorize notifications, personal-content use, connected accounts, or external actions.
