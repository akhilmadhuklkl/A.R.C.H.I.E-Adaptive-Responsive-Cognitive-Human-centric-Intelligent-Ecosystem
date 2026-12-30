# Phase 9 P09-18 external action outcome records

**Task** P09-18 · **Status** Complete as a provider-neutral schema and synthetic validation · **Phase** Personal productivity

## Purpose and boundary

When a future approved action runs, A.R.C.H.I.E. needs a precise way to say what happened. This task defines and validates a small provider-neutral outcome record. It does not execute an action, connect an account, save a record in a database, or claim that an external change occurred.

## Outcome record

`ExternalActionOutcome` records only an opaque operation identifier, an action-kind code, a normalized status, a bounded failure code, a timezone-aware record timestamp, and an optional opaque result reference. It rejects extra fields. Action arguments, personal content, credentials, raw provider response bodies, and free-form error text are excluded.

| Status      | Meaning                                                          | Allowed failure codes                                             |
| ----------- | ---------------------------------------------------------------- | ----------------------------------------------------------------- |
| `succeeded` | A trusted executor confirmed completion.                         | `none`                                                            |
| `failed`    | A definitive unsuccessful result is known.                       | `validation`, `permission_denied`, `provider_rejected`            |
| `cancelled` | The owner cancelled before confirmed completion.                 | `user_cancelled`                                                  |
| `unknown`   | Completion cannot be confirmed. Do not claim success or failure. | `timeout`, `connection_lost`, `provider_unavailable`, `ambiguous` |

Status and failure code must agree. A timeout, connection loss, or provider outage is `unknown`, not a definitive failed action. A record is evidence of an outcome only when a trusted executor supplies it. A proposed tool call, client timeout, or unverified provider response is insufficient evidence of success.

## Recording and retry boundary

This task does not add persistence, an executor, retry behavior, notifications, or a user-visible history. Any later durable record must use an operation identity that survives retries, must not create a second action when checking an unknown result, and must store only the minimum protected metadata needed for recovery. It must not log raw content or secret-bearing payloads. P09-C07 remains responsible for failure, restore, and ambiguous-outcome recovery verification.

## Verification

Synthetic tests accept coherent success, failure, cancellation, and unknown examples. They reject mismatched outcome codes, timezone-naive timestamps, extra response-body fields, and content-like operation identifiers. The full API suite passed 241 tests and Ruff passed. Pyright was not available in the configured project environment. No provider or personal content is used.

## Completion record

P09-18 is complete as a provider-neutral outcome schema with synthetic validation tests. No real external action was performed or recorded, and no persistence or retry implementation was added. Phase 9 governance follow-ups remain in the tracker. Personal-content use remains NO-GO.
