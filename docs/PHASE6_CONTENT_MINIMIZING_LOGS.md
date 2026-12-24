# P06-14 Content-Minimizing Operational Logs

## Status and boundary

P06-14 defines a privacy-focused logging contract for a future orchestration runtime. This design uses synthetic examples. It does not add a log collector, storage sink, telemetry service, or agent runtime.

The current API already uses a JSON stream handler with a fixed event, an allowlist for method, route template, status, duration, and request ID, and no propagation to general loggers. The formatter omits arbitrary message text. Tests cover redaction of synthetic prompt, response, and bearer-token values. Its current JSON field `logger` contains the fixed `archie.api` name. The future schema below calls this fixed component label `service`. The handler writes to a process stream. The application does not define how an operating system, terminal, service manager, or other host captures or retains that stream. See `PHASE4_PRIVACY_REVIEW.md` and `PHASE4_SECURITY_RECOVERY_REVIEW.md` for the current implementation boundary.

## Default retention and access

- Keep per-request trace context in memory only while the request is active. Discard the trace tree when the request completes or is cancelled, following P06-13.
- Do not add application-managed persistent log files, a database log table, a hosted collector, or background telemetry by default.
- A process stream is an output destination, not a retention guarantee. Before real personal-content use, inspect any shell, operating-system, container, service-manager, or deployment capture and its access, backup, and deletion behavior.
- Any later persistent diagnostic sink requires a separate owner decision that names its purpose, exact fields, location, access, maximum age and size, deletion method, backup behavior, and user notice. Do not assume this document approves such a sink.
- Online routing does not enable telemetry. Offline mode must make no network call to report logs or diagnostics.

## Allowlisted event shape

Build each event from fixed fields at a trusted boundary. Unknown fields are discarded. Do not serialize a logging message, exception, arbitrary object, or nested request/result payload. Omit fields that do not apply to an event.

| Field | Allowed value |
| --- | --- |
| `schema_version` | Fixed version string for the event contract. |
| `timestamp` | Server-generated UTC timestamp. |
| `level` | `DEBUG`, `INFO`, `WARNING`, or `ERROR`. |
| `service` | Fixed application component name, such as `archie.api` or `archie.orchestrator`. |
| `event` | One value from the event allowlist below. |
| `operation` | Fixed non-sensitive operation category from P06-13. |
| `request_id`, `trace_id`, `span_id`, `parent_span_id` | Opaque identifiers defined in P06-13. |
| `task_id`, `message_id` | Existing opaque IDs, only where needed to investigate task lifecycle or duplicate delivery. |
| `role` | Fixed coordinator/specialist role code, such as `supervisor` or `S02`. Do not use names or user-derived labels. |
| `method`, `route` | Allowlisted HTTP method and registered route template only. Use `/unmatched` for unknown paths. |
| `status_code`, `duration_ms` | Bounded numeric response status and elapsed time. No raw timing samples or per-token timing stream. |
| `outcome`, `task_status`, `error_code` | Fixed enums or normalized codes. No raw exception or provider messages. |
| `attempt_no`, `count` | Bounded non-negative integer counters needed to explain a retry or configured resource limit. |

Permitted event categories are `api_event` for a safe generic fallback, `api_request_completed`, `orchestration_step_completed`, `task_state_changed`, `capability_check_denied`, `approval_state_changed`, `action_outcome_recorded`, and `cancel_state_changed`. Implementations may use fewer events. Any new event or field must be reviewed against the data-minimization and privacy boundary before release.

## Data that must not be logged

Never log prompts, responses, conversation history, memory/context projections, agent message payloads, specialist findings or artifacts, retrieved content, drafts, tool arguments or results, exact approval previews, or action targets. Also exclude bearer tokens, cookies, authorization headers, request/response bodies, query values, raw unmatched paths, client addresses, user or account names and IDs, recipients, amounts, booking details, credentials, model/provider exception text, stack traces, environment variables, and arbitrary user/model/tool strings.

Do not rely on regular expressions to remove sensitive text from an otherwise unbounded payload. Construct the event from the allowlist and fixed enums. A field that cannot be safely normalized is omitted. Debug level follows the same restrictions as other levels.

## Failure, authorization, and action events

- Log normalized outcome categories and fixed error codes. The API response and log must not expose exception text or request data.
- A capability denial may record the fixed denial category and operation code. It must not record the resource name or payload that led to denial.
- An approval lifecycle event may record a fixed state such as `previewed`, `approved`, `expired`, `revoked`, `consumed`, or `cancelled`. It must not copy preview contents, target details, or approval secrets.
- An action outcome event may record `succeeded`, `failed_before_dispatch`, `unknown`, or `partial`, with a trace reference. It must not claim a successful external action without verified evidence.
- General operational logs are not an audit ledger. If future action auditing needs exact target or approval evidence, design a separate protected record with a stated purpose and retention policy.
- If logging itself fails, the product action must still obey its authorization and approval checks. Do not retry an external action merely because its log write failed.

## Synthetic examples

Completed synthetic API request:

```json
{
  "schema_version": "1",
  "timestamp": "2026-12-24T08:30:00Z",
  "level": "INFO",
  "service": "archie.api",
  "event": "api_request_completed",
  "request_id": "req-synth-001",
  "trace_id": "tr_7e2c41a98b5d4a1d9f604c31b8702a56",
  "span_id": "sp_01b5a76c2de44a07b83409880c10f412",
  "operation": "request",
  "method": "POST",
  "route": "/api/v1/responses",
  "status_code": 503,
  "duration_ms": 8.1,
  "outcome": "failed",
  "error_code": "route_unavailable"
}
```

Synthetic task completion:

```json
{
  "schema_version": "1",
  "timestamp": "2026-12-24T08:30:01Z",
  "level": "INFO",
  "service": "archie.orchestrator",
  "event": "task_state_changed",
  "trace_id": "tr_7e2c41a98b5d4a1d9f604c31b8702a56",
  "span_id": "sp_9d6f0f0ca7a14da0a79e6a12671d1d3c",
  "parent_span_id": "sp_73b11d2ca06540b6a11380d4821b5e90",
  "operation": "specialist",
  "task_id": "task-synth-plan-001",
  "role": "S02",
  "task_status": "completed",
  "duration_ms": 420
}
```

The examples contain no prompt, result text, user identity, account detail, or action target. They demonstrate an allowlist shape and do not indicate that orchestration logging is implemented.

## Verification criteria for a future implementation

1. The formatter emits only documented fields, enum values, and normalized numeric values. Unknown extras and arbitrary logging messages are discarded.
2. Synthetic prompt, response, credential, header, query, account, recipient, tool payload, and exception markers are absent from every event and error path.
3. Raw URLs and unmatched paths are replaced by registered templates or `/unmatched`.
4. Client and specialist fields cannot set event name, service, role, trace parent, route, or authorization outcome.
5. Approval and action events contain state/outcome only and never copy preview or target data.
6. Failed logging does not bypass authorization, approval, or duplicate-dispatch protection.
7. Offline requests generate no network traffic for logs. Hosted model or tool routes do not implicitly enable telemetry.
8. No application-managed persistent sink exists by default. Any enabled capture has an owner-reviewed location, access, retention, deletion, and backup policy.
9. Trace trees are discarded after terminal request state, and the privacy/host-diagnostics boundary is reported clearly.

## Completion boundary

P06-14 is complete as a design task when the current logger baseline, event and field allowlists, prohibited data, error behavior, action-event limits, retention default, external-telemetry boundary, and synthetic verification criteria are explicit. This document does not change the current logger, choose a deployment sink, or claim that host-level capture is controlled.
