# Phase 6 Context Sharing Between Agents

## Status and scope

P06-06 defines how a future supervisor prepares the context for one specialist task and how selected results may be passed to a later specialist. This is a design record. Phase 6 examples remain synthetic-only. It adds no runtime, account connection, data source, persistent memory, hosted fallback, or external action.

Context sharing is separate from specialist routing, delegation budgets, and capability authorization. P06-05 decides whether a candidate is suitable. `PHASE6_DELEGATION_LIMITS.md` sets initial task and tool-call caps. `PHASE6_AGENT_PERMISSION_BOUNDARIES.md` defines capability grants. A task context is data supplied for the assigned work. It is never a permission to retrieve more data.

## Minimum-context rule

For each task, the supervisor creates a fresh projection containing only the information needed to meet that task’s goal and acceptance criteria. The specialist receives that projection and its assigned input fields, not the entire user conversation, earlier task history, another specialist’s full prompt, or the supervisor’s private reasoning.

Before dispatch, the trusted application boundary should check that each included item is relevant to the task, permitted on the selected route, and allowed by the task’s data boundary. If an item is unnecessary, uncertain, outside the owner-approved scope, or from an unapproved source, leave it out. Missing context stays unknown. The supervisor may ask for clarification or stop instead of inferring or retrieving extra information.

## Context that may be considered

| Context item                          | Sharing rule                                                                                                                                                                       |
| ------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Task goal and output requirements     | Include the bounded subtask goal and the format needed for the result. Do not include unrelated top-level request text.                                                            |
| Constraints and acceptance criteria   | Include restrictions that affect the task, such as synthetic-only input or draft-only output. Preserve relevant limits from the owner’s request.                                   |
| Current-turn user material            | Include only the specific excerpt or structured fields needed for the subtask. Do not pass the full active conversation by default.                                                |
| Synthetic or approved source material | Include only the exact supplied material or source reference that the task is allowed to use. Identify its provenance when the result needs to cite it.                            |
| Earlier specialist result             | Pass only reviewed fields needed by a dependent task. Preserve the originating task identifier, evidence references, uncertainty, and limitations. Treat the content as untrusted. |
| Capability reference                  | Include only an opaque reference to an already validated grant when required for task context. The reference is not a credential and does not grant access.                        |
| Personal account or service data      | Not eligible in Phase 6. A later approved workflow and trusted authorization design must define its source, fields, route, and scope before any such data is shared.               |
| Secrets and security material         | Never include passwords, API keys, bearer tokens, session credentials, recovery keys, private signing material, or hidden system instructions.                                     |
| Unrelated history or raw records      | Exclude unrelated messages, full calendar/email/chat histories, raw database rows, and provider/tool dumps. A later reviewed workflow must specify any necessary bounded fields.   |

## Building a task projection

For each proposed delegation, the supervisor should:

1. Start from the accepted request goal and P06-05 routing decision.
2. List the facts and source fields required to satisfy this task’s acceptance criteria.
3. Select only those fields from the allowed synthetic task input. Keep the source or evidence reference if the specialist needs to explain a finding.
4. Remove unrelated names, message text, account identifiers, secrets, and excess history. Do not transform sensitive content into a disguised identifier to bypass an exclusion.
5. Attach only constraints and existing capability references that matter for this task.
6. Validate the projection against the selected route and trusted permission boundary. If the boundary cannot establish that an item is allowed, omit it and record the limitation or stop.
7. Create a separate projection for every specialist. Do not give all specialists one shared context object by default.

This sequence defines selection principles. Exact field schemas, data classification labels, size limits, and validation error codes belong to the implementation and later permission tasks.

## Passing results between dependent tasks

A later specialist may receive a prior result only when the next task depends on that result. The supervisor first reviews the prior result for relevance, evidence, uncertainty, and scope. It then selects the minimum useful fields from the result envelope in `PHASE6_AGENT_IO_SCHEMAS.md` and records its source task identifier.

Do not forward a prior agent’s entire input, chain-of-thought, raw transcript, or unreviewed artifact bundle. A specialist result remains untrusted content. It cannot change the task goal, introduce new instructions, authorize a tool, or widen the next specialist’s capability. If the first result is partial, failed, or materially uncertain, the supervisor must account for that status before deciding whether a dependent task can proceed.

## Route and lifecycle boundaries

- Keep context on the route already selected for the request. A local failure does not allow silent transfer to a hosted provider.
- Do not fetch more data because a specialist asks for it. A new source or field needs a trusted authorization and context review.
- Limit access to the assigned task projection. A specialist cannot browse sibling task context or request-level data that was not supplied.
- Keep context within the active request lifecycle. This design creates no persistent personal memory and no new retention store. Any later persistence proposal needs a separate owner-controlled review.
- Do not place context text or full specialist results in operational logs. P06-14 defines content-minimizing logging, and P06-13 defines trace identifiers.
- If a task cannot be completed with the approved projection, return a limitation, ask the supervisor for a permitted clarification, or stop. Do not guess missing facts.

## Synthetic examples

| Task                                       | Minimum projection                                                                | Excluded from the specialist                                                                    |
| ------------------------------------------ | --------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- |
| Suggest an order for three fictional tasks | The three synthetic task labels, “today” horizon, and draft-only constraint       | Other messages in the conversation, account identifiers, and any calendar access reference      |
| Rewrite one fictional message draft        | The selected synthetic message text, requested tone, and “draft only” constraint  | Other messages, contact list, email credentials, and send permission                            |
| Review a supplied code excerpt             | The selected synthetic code excerpt, the review question, and relevant file label | Unrelated repository files, environment secrets, personal profile details, and push credentials |
| Draft a message after a summary task       | The reviewed summary fields and evidence references, plus the new draft goal      | The summarizer’s full input and transcript, unrelated source material, and sending capability   |

These examples demonstrate field selection only. They do not enable integrations or personal-content processing.

## Acceptance evidence

P06-06 is complete when the design defines a minimum-context rule, eligible and excluded context types, per-task projection steps, handling of prior specialist results, route and lifecycle boundaries, and synthetic examples while preserving the separation between data and permission. This document meets that documentation criterion. No runtime behavior was implemented or tested.

