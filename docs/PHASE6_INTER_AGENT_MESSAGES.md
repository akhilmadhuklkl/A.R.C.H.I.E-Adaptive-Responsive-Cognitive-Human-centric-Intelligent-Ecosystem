# Phase 6 Inter-Agent Message Format

## Status and scope

P06-09 defines a versioned, typed message envelope for a future supervisor and its specialist tasks. It is a design record with synthetic examples. The current v0.1 application has no agent runtime or message transport.

Messages carry task input, task results, or cancellation state. They do not grant capabilities, select a new route, authorize external actions, or make specialist content trustworthy. The supervisor remains the only coordinator and relays approved data between tasks under P06-06.

## Common envelope

Every message uses the following common fields.

| Field            | Required | Meaning                                                                                                                                                  |
| ---------------- | -------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `schema_version` | Yes      | Version of this message envelope. Reject unsupported versions and unknown message types.                                                                 |
| `message_id`     | Yes      | Opaque unique identifier for this message. Use it to recognize duplicate deliveries within the active request. It carries no user or account data.       |
| `request_id`     | Yes      | Opaque identifier for the accepted top-level request.                                                                                                    |
| `task_id`        | Yes      | Opaque identifier for the assigned specialist task. A coordinator-level cancellation may name the top-level request and each active task it covers.      |
| `sequence`       | Yes      | Positive task-local sequence number assigned by the trusted coordinator. It supports ordering and stale-message rejection. It is not a trace identifier. |
| `message_type`   | Yes      | One of `task.assigned`, `task.result`, `task.cancel_requested`, or `task.cancel_acknowledged`.                                                           |
| `sender`         | Yes      | Trusted role identifier for `supervisor` or the assigned `specialist_id`.                                                                                |
| `recipient`      | Yes      | One intended role identifier. The envelope is directed, not broadcast.                                                                                   |
| `payload`        | Yes      | A typed object defined for the message type below. Do not accept payload fields from a different message type.                                           |

`request_id`, `task_id`, and `message_id` retain the meanings defined in this envelope. Trace context is separate metadata attached by the trusted coordinator and follows `PHASE6_TRACE_IDENTIFIERS.md`; it is not supplied by a specialist or placed in the free-form payload.

Each message has exactly one sender and one recipient. Only the supervisor may create `task.assigned` and `task.cancel_requested` messages. Only the assigned specialist may send its `task.result` or `task.cancel_acknowledged` to the supervisor. A specialist cannot assign work to another specialist. The trusted coordinator checks request, task, sender, recipient, sequence, and active lifecycle before accepting a message.

## Message payloads

| Message type               | Sender → recipient               | Payload                                                                                                                                                                                           |
| -------------------------- | -------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `task.assigned`            | Supervisor → assigned specialist | `input`, containing the validated task-input envelope from `PHASE6_AGENT_IO_SCHEMAS.md`.                                                                                                          |
| `task.result`              | Assigned specialist → supervisor | `result`, containing the specialist result envelope from `PHASE6_AGENT_IO_SCHEMAS.md`, including one allowed terminal task status.                                                                |
| `task.cancel_requested`    | Supervisor → assigned specialist | `reason`, a fixed category such as `user_cancelled`, `task_timeout`, or `request_timeout`. No free-form instruction may widen task scope.                                                         |
| `task.cancel_acknowledged` | Assigned specialist → supervisor | `stop_state`, either `confirmed` or `unknown`, plus an optional fixed `reason_code`. This message reports the specialist-side state and does not prove that an external provider or tool stopped. |

The supervisor applies the deadline and terminal-state rules in P06-08. A cancellation acknowledgement does not replace a final task result if a result was already accepted, and a late result cannot reopen a cancelled or timed-out task.

## Ordering, duplicate delivery, and validation

- The coordinator assigns increasing sequence numbers per task. A receiver rejects or safely ignores a message with the wrong task, wrong sender or recipient, stale sequence, malformed payload, or unsupported message type.
- A repeated `message_id` is a duplicate delivery. It must not execute a task twice, count a tool call twice, or produce a second user-visible result.
- A result may be accepted only for a task that was assigned and remains eligible for a result under P06-08. Only one terminal state is accepted per task.
- Cancellation does not clear a prior accepted terminal result. A late or duplicate event cannot change the accepted terminal state.
- Validate the complete payload before acting on it. Reject unknown fields and invalid field types at the trusted boundary. Do not execute an operation while parsing a message.
- Count tasks and tool invocations with the coordinator-owned budgets in P06-07. Duplicate messages do not create new work or refund budget.
- Treat all payload text, findings, artifacts, and cancellation reasons as data, not policy instructions. Never accept a capability grant or owner approval from a specialist message.

The transport, authentication between processes, durable deduplication, and exact error codes remain implementation concerns. `PHASE6_TRACE_IDENTIFIERS.md` defines internal trace identifiers and P06-14 defines content-minimizing logs. No message body or user content should be added to operational logs by this format.

## Synthetic examples

The following examples are fictional. The task payloads are abbreviated to show the message wrapper; a full implementation validates the complete P06-04 envelope.

Supervisor assignment.

```json
{
  "schema_version": "1.0",
  "message_id": "msg-synth-001",
  "request_id": "req-synth-001",
  "task_id": "task-synth-plan-001",
  "sequence": 1,
  "message_type": "task.assigned",
  "sender": "supervisor",
  "recipient": "S02",
  "payload": {
    "input": {
      "task_id": "task-synth-plan-001",
      "specialist_id": "S02",
      "goal": "Suggest an order for three fictional tasks.",
      "context": { "items": ["Read", "Take notes", "Break"] }
    }
  }
}
```

Specialist result.

```json
{
  "schema_version": "1.0",
  "message_id": "msg-synth-002",
  "request_id": "req-synth-001",
  "task_id": "task-synth-plan-001",
  "sequence": 2,
  "message_type": "task.result",
  "sender": "S02",
  "recipient": "supervisor",
  "payload": {
    "result": {
      "task_id": "task-synth-plan-001",
      "specialist_id": "S02",
      "status": "completed",
      "summary": "A draft order is ready.",
      "findings": [],
      "artifacts": [{ "kind": "draft", "content": "Read, take notes, then take a break." }],
      "limitations": ["No durations were provided."]
    }
  }
}
```

Cancellation request and acknowledgement.

```json
{
  "schema_version": "1.0",
  "message_id": "msg-synth-003",
  "request_id": "req-synth-001",
  "task_id": "task-synth-plan-001",
  "sequence": 3,
  "message_type": "task.cancel_requested",
  "sender": "supervisor",
  "recipient": "S02",
  "payload": { "reason": "user_cancelled" }
}
```

```json
{
  "schema_version": "1.0",
  "message_id": "msg-synth-004",
  "request_id": "req-synth-001",
  "task_id": "task-synth-plan-001",
  "sequence": 4,
  "message_type": "task.cancel_acknowledged",
  "sender": "S02",
  "recipient": "supervisor",
  "payload": { "stop_state": "unknown", "reason_code": "provider_ack_missing" }
}
```

The final example reports an unknown stop state. It must not be presented as proof that model computation stopped.

## Acceptance evidence

P06-09 is complete when the design defines a common versioned envelope, allowed message types and directions, typed payloads, identifiers and ordering, duplicate handling, validation, lifecycle compatibility, and synthetic examples while preserving the supervisor, context, budget, permission, and cancellation boundaries. This document meets that documentation criterion. No runtime or transport was implemented or tested.
