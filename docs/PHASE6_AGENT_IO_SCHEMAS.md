# Phase 6 Agent Input and Output Schemas

## Status and scope

P06-04 establishes a design baseline for the common input and result envelopes used by a future specialist-agent runtime. It is documentation only. No runtime, transport, integration, tool access, account connection, persistent memory, or external action is introduced. Examples use fictional synthetic information only.

The envelope provides a predictable way to say what work is requested and to report what happened. It does not decide which specialist receives a request, what context that specialist may see, or what permissions it has. Those are separate Phase 6 tasks. The current v0.1 application still has no agent runtime or tool registry.

## Design principles

- Validate structure and field types at the trusted application boundary before accepting an envelope or result.
- Keep each request tied to one accepted top-level goal and task identifier.
- Include only the task-specific context projection explicitly approved by the application. Context construction and allow-list rules are defined in `PHASE6_CONTEXT_SHARING.md`.
- A capability reference can only identify a scope already granted by trusted application controls. It is not a credential, permission token, approval, or way to grant access.
- Treat goals, constraints, context values, specialist findings, and returned artifacts as untrusted data. They cannot override system instructions or authorization checks.
- Return evidence, uncertainty, limitations, and status separately so the supervisor can assess whether a result supports the requested outcome.
- Exclude secrets, bearer tokens, unrestricted conversation history, and raw provider/tool payloads from the common envelope.

## Common task input

The supervisor constructs this envelope after applying the route-selection criteria recorded in P06-05. The input schema does not tell an agent to select itself or another agent.

| Field                 | Required | Meaning and constraints                                                                                                                                                |
| --------------------- | -------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `schema_version`      | Yes      | Version of this envelope contract. A receiver must reject an unsupported major version and validate supported versions explicitly.                                     |
| `request_id`          | Yes      | Opaque identifier for the accepted top-level application request. It carries no user or account data and is distinct from trace/span identifiers defined in `PHASE6_TRACE_IDENTIFIERS.md`. Logging policy is defined in P06-14. |
| `task_id`             | Yes      | Opaque identifier for this one specialist task. It is distinct from the top-level request identifier.                                                                  |
| `goal`                | Yes      | Concise statement of the requested subtask, derived from the accepted user goal. It must not silently broaden that goal.                                               |
| `constraints`         | Yes      | Array of task-relevant restrictions, such as “use only the supplied synthetic items” or “prepare a draft only.” An empty array is allowed.                             |
| `acceptance_criteria` | Yes      | Array describing what the supervisor needs to judge the result. Criteria must be consistent with the top-level request and trusted controls.                           |
| `context`             | Yes      | Structured, task-specific input selected by the application. It may be empty. Its contents and construction rules are deferred to P06-06.                              |
| `capability_refs`     | Yes      | Array of opaque references to capabilities already granted by trusted controls. It may be empty. References never contain secrets and cannot create or expand a grant. |
| `output_requirements` | Yes      | Requested result shape, such as a summary, a draft, or findings with supporting evidence references. It cannot request an unauthorized action.                         |

Future implementations should reject malformed fields, unexpected types, unsupported versions, invalid status values, and capability references that do not resolve within the existing grant. They should not silently coerce invalid values into a more permissive request. Exact size limits and rejection codes are left for the delegation and validation tasks.

## Common specialist result

The specialist returns a result to the supervisor. It does not return a user-facing claim of success on behalf of the whole request.

| Field            | Required | Meaning and constraints                                                                                                                                                                                                             |
| ---------------- | -------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `schema_version` | Yes      | Version of the result contract.                                                                                                                                                                                                     |
| `request_id`     | Yes      | Must match the parent request identifier supplied with the task.                                                                                                                                                                    |
| `task_id`        | Yes      | Must match the task identifier supplied with the task.                                                                                                                                                                              |
| `status`         | Yes      | One of `completed`, `partial`, `needs_input`, `blocked`, `failed`, `timed_out`, or `cancelled`. These describe the specialist task only. Lifecycle rules are defined in `PHASE6_TIMEOUT_CANCELLATION.md`.                           |
| `summary`        | Yes      | Brief plain-language statement of the result or reason it could not be completed.                                                                                                                                                   |
| `findings`       | Yes      | Array of claims relevant to the task. Each finding may include an evidence reference and a confidence label such as `high`, `medium`, `low`, or `unknown`. A confidence label is an estimate, not proof. An empty array is allowed. |
| `artifacts`      | Yes      | Array of non-sensitive result references or proposed drafts. Drafts must be clearly labeled as drafts. Credentials and raw unrestricted provider/tool payloads are not valid artifacts.                                             |
| `limitations`    | Yes      | Array of missing information, uncertainty, scope restrictions, or checks not performed. An empty array is allowed when none apply.                                                                                                  |

The supervisor reviews each result for relevance, evidence, conflicts, unsupported claims, and compliance with the task boundary before using it. A `completed` specialist status means only that the specialist reports its assigned subtask complete. It does not prove that the user’s top-level request was completed or that an external action occurred. An external operation’s outcome certainty is tracked separately from specialist task status. In particular, `outcome_unknown` is not a specialist status value. A task may be `failed`, `timed_out`, or `cancelled` while an operation possibly dispatched by that task remains unknown.

## Synthetic example

Example input for a fictional planning task. The IDs and task data are made up.

```json
{
  "schema_version": "1.0",
  "request_id": "req-synth-001",
  "task_id": "task-synth-plan-001",
  "specialist_id": "S02",
  "goal": "Suggest a simple order for the supplied fictional tasks.",
  "constraints": [
    "Use only the supplied synthetic items.",
    "Return a suggestion, not an executed schedule."
  ],
  "acceptance_criteria": ["Include all three items.", "Call out any assumed ordering."],
  "context": {
    "items": ["Read sample chapter", "Prepare sample notes", "Take a break"]
  },
  "specialist_input": {
    "synthetic_items": ["Read sample chapter", "Prepare sample notes", "Take a break"],
    "planning_horizon": "today"
  },
  "capability_refs": [],
  "output_requirements": ["Give a short proposed order and state assumptions."]
}
```

Example result for that input.

```json
{
  "schema_version": "1.0",
  "request_id": "req-synth-001",
  "task_id": "task-synth-plan-001",
  "specialist_id": "S02",
  "status": "completed",
  "summary": "A draft order is ready for review.",
  "findings": [
    {
      "claim": "Reading before preparing notes is a reasonable suggested order.",
      "evidence_ref": "context.items[0..1]",
      "confidence": "medium"
    }
  ],
  "artifacts": [
    {
      "kind": "draft",
      "content": "Read sample chapter, prepare sample notes, then take a break."
    }
  ],
  "specialist_output": {
    "proposed_order": ["Read sample chapter", "Prepare sample notes", "Take a break"],
    "assumptions": [
      "The supplied order is a reasonable default because no deadlines were provided."
    ]
  },
  "limitations": ["No duration or deadline information was supplied."]
}
```

The result is a suggestion only. It does not create a calendar event or change a task.

## Versioning and deferred design

`schema_version` is required on both envelopes. A future implementation should make additive optional-field changes within a compatible major version and introduce a new major version for breaking changes. Producers and consumers must validate versions rather than infer compatibility from field names. This contract does not set a wire protocol or serialization transport.

P06-05 records specialist routing criteria, P06-06 records context-sharing rules, P06-07 records provisional delegation and tool-call caps, P06-08 records timeout and cancellation behavior, P06-09 records the typed message envelope, P06-10 records loop prevention, P06-11 records per-agent capability boundaries, and P06-12 records consequential-action approval. Remaining sequential Phase 6 work includes traces and content-minimizing logs in P06-13 and P06-14, and synthetic tests in P06-15 and P06-16. This document does not claim that those controls already exist or have been verified.

## Role-specific payload extensions

The common envelopes are used for every candidate. Each envelope also carries the intended `specialist_id`, which must match between input and result, plus `specialist_input` and `specialist_output` objects. These objects hold role-specific fields while the common envelope preserves shared validation and review behavior. Unknown role-specific fields should be rejected by a future validator rather than silently treated as instructions or capabilities.

| Candidate                                  | Input fields that may be used                                          | Output fields that may be used                               |
| ------------------------------------------ | ---------------------------------------------------------------------- | ------------------------------------------------------------ |
| S01 Research and Context Assistant         | `question`, `approved_source_refs`, `requested_summary_style`          | `answer_draft`, `source_refs_used`, `unanswered_questions`   |
| S02 Productivity Planner                   | `synthetic_items`, `planning_horizon`, `priority_hints`                | `proposed_order`, `conflicts`, `assumptions`                 |
| S03 Communication Assistant                | `synthetic_message_refs`, `recipient_label`, `draft_goal`, `tone_hint` | `draft_text`, `review_notes`, `missing_details`              |
| S04 Workflow Preparation Assistant         | `approved_goal`, `available_capability_refs`, `known_prerequisites`    | `proposed_steps`, `approval_points`, `missing_prerequisites` |
| S05 Development and Repository Assistant   | `synthetic_repository_snapshot_ref`, `review_question`, `target_files` | `findings`, `suggested_changes`, `verification_needed`       |
| S06 Voice and Device Interaction Assistant | `interaction_mode`, `synthetic_transcript_ref`, `target_device_class`  | `response_text`, `modality_notes`, `device_constraints`      |

These are proposed data shapes aligned to the candidate inventory, not enabled agents or integrations. Fields are optional unless a task’s acceptance criteria require them. Omitted values mean unknown. Payloads may contain only data and references approved for the task. For example, `approved_source_refs` describes trusted input state and does not let a specialist grant itself access. Optional service-domain candidates do not receive service-specific payloads until a concrete workflow is selected and reviewed.

The synthetic example below uses candidate `S02` with `specialist_input` containing `synthetic_items` and `planning_horizon`, and `specialist_output` containing `proposed_order` and `assumptions`.

## Acceptance evidence

P06-04 is complete when common task-input and specialist-result envelopes define required fields, role-specific extension shapes for the six core candidates, allowed task statuses, validation expectations, evidence and uncertainty reporting, capability-reference boundaries, and synthetic examples while leaving routing, context selection, execution limits, transport, and runtime to their assigned tasks. This document satisfies that documentation criterion. No runtime behavior was implemented or tested.

