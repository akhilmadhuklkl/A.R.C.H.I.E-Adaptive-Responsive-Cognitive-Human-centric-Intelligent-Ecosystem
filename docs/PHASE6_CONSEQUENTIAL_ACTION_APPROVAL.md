# P06-12 Consequential-Action Owner Approval

## Status and boundary

P06-12 defines an owner-confirmation contract for a future trusted action executor. It is a design record using synthetic examples. The current v0.1 API has no tool registry, connected accounts, action endpoint, agent runtime, or approval implementation. No external action is authorized by this document.

An agent may recommend an action and prepare a preview. It cannot approve its own proposal, treat a user’s broad goal as approval, or dispatch a consequential action directly. Approval is a separate, explicit owner decision for one exact operation.

## Action requiring confirmation

Require a fresh, immediate owner confirmation before every consequential external write, including sending or publishing content, creating or changing an external record, deleting, booking, purchasing, paying, granting access, or deploying. Treat an action as consequential when it changes an external service, commits the owner to a cost or obligation, reveals information to another party, or is difficult to reverse. A claim that an operation is reversible does not remove the confirmation requirement.

Read-only operations and preparing a draft do not use this write approval. Their separate capability grants still apply. Scheduled or recurring actions require a separate opt-in design and bounded grant; this per-action approval cannot be reused as blanket consent for them.

## Preview shown to the owner

Before enabling confirmation, the trusted executor creates a final preview that clearly shows:

- The service, tool, operation, and account or resource that will be used.
- The exact recipient, destination, record, amount, booking, or other target.
- The exact content or material parameters to be sent or applied. Show the actual content where practical, not only a model summary.
- The expected effect, including cost, commitment, visibility, data disclosure, and reversibility when applicable.
- The active local or hosted route and any content that will leave the device.
- Any known uncertainty, omitted details, or provider limitation that could materially change the outcome.

If any material field cannot be determined or displayed, do not offer an approval control. Ask for clarification or deny the action. The preview must distinguish a proposed action from one that has already happened.

## Approval binding and lifecycle

The executor canonicalizes the proposed operation and creates a server-side, single-use approval record. Bind it to the authenticated owner principal, active session, request and task IDs, capability grant, tool and operation, target resource, route, and a digest of all material parameters and content. Keep the full preview available to the owner for the confirmation screen; the digest is an integrity check, not a substitute for showing the action.

Approval is an explicit owner action on that preview. It is not inferred from silence, conversation context, a specialist result, a plan, a previously approved action, or an agent-generated token. The approval expires after five minutes, is valid for one dispatch attempt, and is invalidated by session change, grant revocation, route change, or any material change to the operation. The five-minute lifetime is a provisional design default for review before implementation.

Immediately before dispatch, the trusted executor atomically checks and consumes the approval record, then rechecks session validity, grant scope and revocation, route, target, digest, expiry, and current policy. Any failed or ambiguous check stops before dispatch. A changed operation needs a new preview and new owner confirmation. Duplicate confirmation requests must not cause duplicate dispatch.

The proposed state flow is:

`prepared → previewed → approved → dispatching → succeeded | failed_before_dispatch | unknown | partial`

An owner may cancel before dispatch; cancellation, expiry, revocation, or a failed recheck makes the approval unusable. After dispatch begins, report the provider’s verified outcome. On timeout or connection loss with uncertain completion, mark the outcome unknown, do not retry blindly, and first use a safe status check or provider idempotency mechanism. If the prior outcome cannot be established, stop and ask the owner before any new attempt; a new attempt requires a new preview and approval.

## Synthetic examples

| Proposal | Required owner preview | Approval result |
| --- | --- | --- |
| S04 prepares a message for a fictional contact | Exact fictional recipient, full message text, selected service/account, and send effect | Approval applies only to that recipient and exact message. Editing either invalidates it. |
| S02 prepares a fictional calendar booking | Calendar, title, date/time/time zone, invitees, visibility, and any cost or commitment | Approval applies only to the displayed event fields. A changed time or invitee needs a new approval. |
| S06 proposes deleting a fictional record | Service, account, exact record identity, deletion effect, and whether recovery is available | Require a fresh confirmation; if record identity or recovery status is unclear, deny. |

## Verification criteria for a future implementation

1. A missing, expired, consumed, revoked, or mismatched approval is rejected before any external dispatch.
2. Changing content, recipient, amount, target, operation, route, session, or relevant grant after preview invalidates approval.
3. An agent result, model plan, tool response, or broad conversational request cannot approve or widen an action.
4. Concurrent or repeated confirmation submissions produce at most one dispatch attempt.
5. Session or grant revocation between preview and dispatch stops the action.
6. A pre-dispatch failure is distinguished from an unknown post-dispatch outcome; unknown outcomes never trigger a blind retry.
7. Offline mode performs no live-service write and does not queue an approved operation for automatic later execution.
8. The user-facing result reflects the verified provider result, including partial or unknown completion.

## Completion boundary

P06-12 is complete as a design task when the exact preview, single-action approval binding, expiry and invalidation rules, immediate trusted recheck, one-time dispatch behavior, cancellation, and ambiguous-outcome handling are explicit and covered by synthetic criteria. This document does not implement any runtime, UI, account connector, cryptographic token, audit log, or external action.
