# Phase 6 Specialist Routing Criteria

## Status and scope

P06-05 defines when a future supervisor may choose a candidate specialist for one bounded subtask. This is a design record using synthetic examples. No routing code, agent runtime, account connection, tool access, external action, or permission grant is added.

Routing assigns a task to a proposed role. It does not decide what data can be shared, what a role may do, or how many tasks may run. Context projection, permissions, delegation limits, and message lifecycle remain separate tasks. The current v0.1 application has no specialist runtime.

## Routing sequence

The supervisor applies these checks in order for each accepted top-level request.

1. **Preserve the request.** Identify the user’s goal, constraints, and requested outcome. If the request is ambiguous in a way that changes the task or its boundary, ask a clarifying question before routing.
2. **Try the direct path.** If the supervisor can provide a useful answer from the allowed request context, without a distinct specialist contribution, answer directly. Delegation is optional and should have a clear expected benefit.
3. **Name a bounded subtask.** Consider a specialist only when a discrete part of the request has a clear goal, expected result, and acceptance criteria. Keep the subtask within the top-level request.
4. **Match the candidate role.** Choose a core candidate only when its documented user outcome matches the subtask. Use the role boundaries in `PHASE6_CANDIDATE_SPECIALIST_ROLES.md` and the payload shapes in `PHASE6_AGENT_IO_SCHEMAS.md`.
5. **Check prerequisites through trusted controls.** Confirm the requested route and capability are already available and that the task can be supplied with an explicitly allowed context projection. `PHASE6_CONTEXT_SHARING.md` defines how context is constructed. `PHASE6_AGENT_PERMISSION_BOUNDARIES.md` defines capability scope. A candidate name or model output cannot establish either condition.
6. **Choose the smallest suitable assignment.** Select one best-fit candidate when one role can do the useful work. Split work only when the subtasks are genuinely independent and each has its own clear result. The conservative initial caps are recorded in `PHASE6_DELEGATION_LIMITS.md`.
7. **Set review criteria.** Include acceptance criteria and output requirements in the task input. The supervisor remains responsible for checking the result and composing the top-level response.
8. **Stop when no safe route exists.** If the role is missing, the goal cannot be bounded, required context or capability is unavailable, or the request crosses an unresolved permission or approval boundary, answer directly if that is useful, ask for clarification, or explain the blocker. Do not invent a role, grant, route, or fallback.

## Candidate matching guide

| Candidate                                  | Route a subtask here when the main requested contribution is…                                              | Do not route here just because…                                                                                                                          |
| ------------------------------------------ | ---------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- |
| S01 Research and Context Assistant         | Answering a bounded question or summarizing specifically supplied or approved synthetic sources.           | A question mentions outside information that has not been supplied or approved.                                                                          |
| S02 Productivity Planner                   | Comparing supplied tasks or calendar-like synthetic items and proposing an order or identifying conflicts. | A plan would need to create, change, or delete an event or task.                                                                                         |
| S03 Communication Assistant                | Summarizing supplied synthetic communication or preparing a message draft for review.                      | The user asks to send, publish, delete, or modify a message or account.                                                                                  |
| S04 Workflow Preparation Assistant         | Turning an approved goal into proposed steps, prerequisites, and approval points.                          | The steps are being treated as approval or execution of an external action.                                                                              |
| S05 Development and Repository Assistant   | Reviewing supplied code or repository state and preparing findings or a change proposal.                   | A review result is expected to authorize a push, deployment, or other repository write.                                                                  |
| S06 Voice and Device Interaction Assistant | A separate specialist contribution is needed for a deliberate, user-started voice or device interaction.   | Voice is only the way the user submitted a request or the client needs to present an answer. Treat voice and device support as cross-cutting by default. |

Optional service-domain candidates from P06-03 require an owner-selected, reviewed workflow before they are eligible for routing. Listing Spotify, Strava, Zomato, BookMyShow, Instagram, X, WhatsApp, or email does not enable a route or grant account access.

## Tie handling and split work

When one candidate clearly matches the request, use that candidate. When two roles appear to fit, prefer the role whose documented primary outcome best matches the requested deliverable. If the distinction would materially change the data, permission, or result, clarify instead of guessing.

Use multiple candidate roles only when the work can be split into independent, bounded subtasks with separate acceptance criteria. If one result depends on another, the supervisor should preserve that dependency and wait for the first result before deciding whether the next task is still needed. This is a routing principle, not a concurrency allowance. P06-07 defines delegation depth and count limits, and `PHASE6_INTER_AGENT_MESSAGES.md` defines the message format.

## Synthetic routing examples

| Request                                                          | Routing decision                                                                                                                                            | Reason                                                                                                        |
| ---------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------- |
| “From these three fictional tasks, suggest an order for today.”  | Route one subtask to S02.                                                                                                                                   | It is a bounded planning outcome using supplied synthetic items. Return a suggestion only.                    |
| “Rewrite this fictional message in a warmer tone.”               | Route one subtask to S03.                                                                                                                                   | It asks for a draft. The result does not authorize sending.                                                   |
| “Make my day better.”                                            | Ask for clarification or answer at supervisor level.                                                                                                        | There is no clear bounded subtask or acceptance criterion yet.                                                |
| “Book a fictional event and pay for it.”                         | Do not route booking or payment. The supervisor may help compare supplied options or explain that action needs a separately authorized workflow.            | A candidate role cannot grant approval or execute an action.                                                  |
| “Read this answer aloud.”                                        | Keep the work with the supervisor and treat speech as a client modality unless a distinct S06 contribution is required.                                     | Presentation format alone does not justify a separate specialist.                                             |
| “Review this synthetic code snippet and suggest a fix.”          | Route one subtask to S05.                                                                                                                                   | The requested result is a code review and proposal. Applying the change is a separate action.                 |
| “Summarize these synthetic notes and draft a message from them.” | Consider S01 and S03 as separate steps only if the summary and draft each have a clear purpose and the draft can be supplied only with its approved result. | The tasks have distinct outcomes with an explicit dependency. P06-06 still governs the context passed onward. |

## Routing record and failure outcomes

The task input in `PHASE6_AGENT_IO_SCHEMAS.md` identifies the chosen `specialist_id` and the bounded goal. A future implementation should also make the routing reason reviewable to the supervisor. Trace fields and content-minimizing logs are defined in P06-13 and P06-14. This document does not prescribe a storage or logging format.

The routing decision has one of these outcomes:

- `direct`: the supervisor can answer safely without a specialist.
- `delegate`: one eligible candidate has a bounded task and the trusted prerequisites are satisfied.
- `clarify`: missing intent or a material ambiguity needs the user’s answer.
- `blocked`: no permitted route or prerequisite is available.

These are design outcomes, not implemented API status codes. A failed or unavailable specialist does not silently trigger another data route. Recovery and retry behavior are defined in `PHASE6_FAILURE_RECOVERY.md` under P06-17.

## Acceptance evidence

P06-05 is complete when the design defines direct-answer and specialist-delegation criteria, maps candidate roles to request outcomes, explains when to clarify or stop, addresses role ties and independent subtasks, provides synthetic examples, and preserves the existing context, permission, approval, and delegation boundaries. This record meets that documentation criterion. No runtime behavior was implemented or tested.

