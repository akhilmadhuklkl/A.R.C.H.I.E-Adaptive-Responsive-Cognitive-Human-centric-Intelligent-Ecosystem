# Phase 6 Candidate Specialist Roles

## Status and scope

P06-03 records candidate roles for later multi-agent architecture. These are proposals for evaluation, not approved agents, integrations, or implementation work. Phase 6 remains synthetic-data only. The v0.1 release still has no agent runtime, connected accounts, tool registry, persistent personal memory, hosted fallback, or external actions.

The candidates are based on the six required product capability areas in `PRD.md` and the owner-listed service inventory in `INTEGRATIONS.md`. Role names describe user outcomes rather than a particular app or provider.

## Core candidates derived from required product areas

| ID  | Candidate role                         | Product area                   | Possible later contribution                                                                                          | Boundary for future design                                                                                                                                       |
| --- | -------------------------------------- | ------------------------------ | -------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| S01 | Research and Context Assistant         | Everyday questions and context | Organize approved context, answer bounded questions, and summarize supplied or approved sources.                     | Does not create persistent memory or assume that external information is current. Any future source access needs its own reviewed workflow and permission.       |
| S02 | Productivity Planner                   | Productivity                   | Summarize permitted calendar and task information, identify possible conflicts, and prepare a proposed plan.         | A plan is a draft. Creating, changing, or deleting an item requires its own permission and confirmation flow.                                                    |
| S03 | Communication Assistant                | Email and messages             | Find or summarize permitted communication and prepare a message draft for review.                                    | Drafting does not authorize sending, publishing, deleting, or changing an account.                                                                               |
| S04 | Workflow Preparation Assistant         | Automation and tools           | Break an approved goal into proposed steps, identify missing prerequisites, and make approval points understandable. | Does not execute a tool or external action, grant permissions, or treat a plan as approval. Execution belongs to separately authorized adapters and controls.    |
| S05 | Development and Repository Assistant   | Development and GitHub         | Explain repository state, review code, and prepare a change proposal.                                                | Public repository changes, pushes, deployments, and other writes require their own approved capability and user direction.                                       |
| S06 | Voice and Device Interaction Assistant | Voice and devices              | Support one deliberate, user-started voice interaction and present a suitable response on a supported device.        | This is a cross-cutting modality candidate. It may be a client capability rather than an independent agent. No always-on listening or device control is implied. |

These six candidates cover the mandatory product areas at the planning level. They do not require six separate agents. A later evaluation may combine roles, keep some work inside the supervisor, or decline to implement a role when specialist delegation provides no measurable benefit.

## Optional domain candidates from the owner-listed service inventory

The following roles may be considered only after the owner selects a concrete workflow for the relevant service. Their appearance here does not establish API availability, account permission, or consent.

| Candidate role                     | Possible later service area | Reason to consider                               | Boundary for future design                                                                              |
| ---------------------------------- | --------------------------- | ------------------------------------------------ | ------------------------------------------------------------------------------------------------------- |
| Activity Insights Assistant        | Strava                      | Summarize owner-authorized activity information. | Handle health and activity data as sensitive. Do not present general wellness output as medical advice. |
| Media Discovery Assistant          | Spotify and BookMyShow      | Help compare listening or entertainment options. | Discovery and playback are separate from purchases, ticket bookings, or payment.                        |
| Food and Local Discovery Assistant | Zomato                      | Help review food and local options.              | A recommendation does not authorize ordering, reservation, or payment.                                  |
| Social Content Assistant           | Instagram and X             | Help prepare and review social content.          | Drafting does not authorize posting, replying, following, or messaging.                                 |

Messaging through WhatsApp and email workflows remain covered by S03 unless a later, evidence-based workflow demonstrates that a separate specialist is useful.

## Shared controls that are not specialist roles

Authentication, authorization, route selection, tool permission checks, and owner confirmation remain trusted application controls. They must not depend on a model-generated decision or be delegated to a specialist agent. The supervisor boundaries in `PHASE6_SUPERVISOR_BOUNDARIES.md` apply to every candidate.

## Items left for later Phase 6 tasks

- P06-04 will define common and role-specific input and output schemas.
- P06-05 defines when a candidate may be selected for a request.
- P06-06 defines what context may be shared with a candidate.
- P06-07 defines delegation and tool-call limits. P06-08 defines timeout and cancellation behavior.
- P06-11 defines per-agent capability boundaries. P06-12 will define consequential-action approvals.
- P06-15 and P06-16 will test whether specialist roles help on synthetic requests.

## Acceptance evidence

P06-03 is complete when the candidate inventory covers the six mandatory product areas, distinguishes core candidates from optional service-specific candidates, states their boundaries, and preserves later evaluation without authorizing accounts or implementation. This document meets that design criterion. No runtime behavior or service connection was implemented or tested.

