# Product Requirements Document

## Product identity

**A.R.C.H.I.E.** means **Adaptive Responsive Cognitive Human-centric Intelligent Ecosystem**. It is a personal AI assistant project inspired by the fictional assistants J.A.R.V.I.S. and F.R.I.D.A.Y. in the *Iron Man* films.

## Product vision

Build a capable, approachable personal assistant that helps its owner understand and use personal context, organize everyday work, interact through natural conversation and voice, and safely use approved tools across selected devices. The assistant should feel coherent as it grows, while keeping the owner informed and in control of personal data and consequential actions.

This vision describes the intended direction. It does not promise movie-level abilities or a specific implementation.

## Problem hypothesis

The working hypothesis is that personal work is spread across conversations, productivity services, devices, and development tools. The owner may need to repeat context, switch between separate tools, and manually coordinate tasks that could be assisted by one user-controlled interface. This hypothesis should be validated against the owner’s actual daily workflows before the first release is selected.

## Initial user

The first intended user is the project owner, Akhil. The product will be planned around a single person’s workflows and devices first. Support for other users, teams, or commercial customers is outside the current definition.

### Primary user profile

The initial user is one person who wants a personal assistant to help across a Windows computer, an Android phone, and a Samsung Galaxy Watch 7. The project owner is also using ChatGPT for planning and Codex for implementation. The product should make it easy to understand what ARCHIE knows, what tool it is using, and what it is about to do, especially when a request crosses from conversation into an external action.

The device list comes from the project vision and should be confirmed before device-specific work begins. The owner has not stated individual accessibility requirements. Until they do, the product should use inclusive defaults such as keyboard support, clear focus order, screen-reader labels, readable display scaling, status indicators that do not rely only on color, and text alternatives for voice interactions.

## Product goals

The following are draft goals for the full project direction:

1. Help the owner get useful answers using relevant context they choose to provide.
2. Support calendar, task, reminder, and daily planning workflows.
3. Provide voice interaction where the chosen platforms support it.
4. Use approved tools and automate workflows with clear user controls.
5. Assist with email and messaging workflows while making external actions reviewable.
6. Support software development and GitHub workflows.
7. Grow toward a consistent experience across selected laptop, phone, and wearable devices.
8. Protect personal data through clear permissions, data minimization, retention controls, and deletion paths.

All six capability areas below are required parts of A.R.C.H.I.E.’s overall product scope. None is optional or out of scope. They will be delivered in phases, and their delivery order and inclusion in the first useful release remain to be planned. Implementation details must still be checked for value, technical feasibility, and privacy implications without removing any of the six required areas from the product scope.

## Required capability areas and problems to solve

| Required area | Problem to solve | Example assistance |
|---|---|---|
| Everyday questions and context | Context may be repeated across separate conversations and tools. | Answer questions using only context the owner has provided or approved. |
| Productivity | Calendar items, tasks, reminders, and daily plans may be managed separately. | Summarize the day, find conflicts, and help prepare a plan. |
| Voice and devices | Switching to a screen may be inconvenient for quick requests. | Offer voice input and concise responses on supported devices. |
| Automation and tools | Repeating a workflow across tools can take time and create mistakes. | Prepare or execute approved steps with previews and confirmations. |
| Email and messages | Finding, summarizing, or preparing communication can be repetitive. | Search or summarize allowed content and draft messages for review. |
| Development and GitHub | Development context and repository work may be spread across tools. | Explain project status, help with code tasks, and support repository workflows. |

The six areas are required product scope. The examples describe intended outcomes, while specific workflows and designs will be refined during planning.

## Product principles

- Keep the owner in control of consequential actions.
- Ask for the least access needed for each approved capability.
- Make tool activity, data access, and outcomes understandable.
- Allow the owner to inspect and manage stored personal context.
- Treat external content as untrusted when it can influence tools or actions.
- Deliver small, useful capabilities before broadening scope.
- Design for accessibility, reliability, and maintainability.

## Draft privacy and user-control expectations

- Explain which account or data source a capability will access before the owner connects it.
- Request the smallest permission set that supports the approved workflow, and separate read access from write access where the service allows it.
- Let the owner disconnect an integration and revoke its access.
- Do not store persistent personal memory without a clear, owner-controlled policy. The owner should be able to inspect, correct, and delete stored memories.
- Define retention and deletion behavior for conversations, logs, voice transcripts, and backups before collecting real personal data.
- Treat messages, documents, and other external content as untrusted input when it could affect a tool action.
- Show the intended target and changes before consequential actions, and require an appropriate confirmation before sending messages or making external changes.
- Do not place credentials, provider keys, or private personal data in source control.

The first release proposal has no integration access and no persistent personal memory. Whether later processing runs locally, through hosted providers, or through a mix remains an open architecture decision.

## Draft non-goals and boundaries

- Recreating fictional movie capabilities or implying human-level judgment.
- Taking consequential external actions without appropriate user control.
- Collecting or retaining personal data without a defined purpose and policy.
- Choosing every device, service, or model provider before validating the first use cases.
- Treating the initial planning backlog as a promise of delivery dates or features.
- Building a multi-user commercial service before the personal assistant is validated.

## First release

### Confirmed first useful release

The proposed first useful release is a desktop or web chat assistant for everyday questions that can use information the owner provides in the current conversation. It should make uncertainty clear, let the owner stop or correct the interaction, and avoid taking external actions. Persistent personal memory, service integrations, voice, and cross-device synchronization would follow after their requirements and privacy controls are designed.

The owner confirmed this first-release direction on 2026-12-20. The first client will be desktop or web. The initial release will not include persistent memory, external service integrations, voice, automation, or actions outside the assistant. The six required capability areas remain part of the overall product and will follow in later increments.

### Proposed delivery sequence

| Increment | Required area | Initial boundary | Main prerequisite |
|---|---|---|---|
| v0.1 | Everyday questions and context | Conversational assistant using context supplied in the active conversation, without persistent memory or external actions. | Core assistant and a desktop or web interface. |
| v0.2 | Software development and GitHub | Project and repository assistance, beginning with read and explain workflows. | Tool permissions, repository access, and reviewable change reporting. |
| v0.3 | Productivity | Calendar, tasks, reminders, and daily overview, beginning with read-only assistance. | Specific services selected, permission scopes agreed, and time handling defined. |
| v0.4 | Email and messaging | Search, summarize, and draft messages. Sending requires a review and confirmation flow. | Specific services, content access rules, recipient checks, and confirmation behavior. |
| v0.5 | Safe automation and approved tools | Combine stable, individually approved workflows with previews and audit history. | Existing integrations have reliable permissions, failure handling, and user controls. |
| v0.6 | Voice across supported devices | Add voice to the primary client, then extend to selected phone and wearable experiences. | Voice privacy controls and platform feasibility validated for each device. |

All six areas remain required in the overall scope. The owner confirmed desktop/web first, followed by mobile, Galaxy Watch 7, and other compatible gadgets. The increment order has no delivery-date commitment. Each increment should be reviewed against user value, platform feasibility, cost, privacy, and security before implementation.

## Draft success measures

The measures below provide a way to evaluate the six required capability areas. Choose targets only after the first release and representative workflows are confirmed and a baseline can be measured.

| Measure | How to evaluate it | Applies to |
|---|---|---|
| Workflow completion | Count representative requests that reach the expected outcome, including cases requiring clarification or recovery. | All areas |
| Owner-rated usefulness | Ask the owner whether the result helped and what correction was needed. | All areas |
| Correctness and grounding | Check whether answers and summaries match the available sources and clearly show uncertainty. | Questions, productivity, email and messages, development |
| Permission and action safety | Confirm that tool actions follow granted permissions, consequential actions are previewed, and required approvals are recorded. The target for unapproved external actions is zero. | Automation, productivity, email and messages, development |
| Reliability and recovery | Record completion, timeout, retry, cancellation, partial failure, and duplicate-action outcomes. | All areas |
| Response time | Measure median and 95th percentile time for an agreed workflow without including unrelated waiting time. | All areas |
| Voice usability | Test recognition, response timing, cancellation, recording-state visibility, and text alternatives on each supported device. | Voice and devices |
| Accessibility | Complete representative flows using keyboard-only access and a screen reader, and check display scaling and non-color status cues. | All interfaces |
| Operating cost | Measure model and service usage per completed workflow. | All areas using hosted services |

Avoid collecting the contents of personal messages, calendar events, or conversations in measurement records unless there is a separately approved need. Prefer counts and operational metadata that do not reveal personal content. Numeric targets, sample sizes, and feedback frequency remain open until the first release scope and privacy requirements are reviewed.

## Constraints and assumptions

- No technology stack, model provider, deployment model, or integration has been selected.
- Supported devices and operating systems are still to be confirmed.
- Provider cost, platform rules, permissions, and API access may constrain implementation.
- Personal data handling must be defined before integrating real accounts or storing personal memory.

## Budget and operating constraints

- The owner confirmed that no monthly development or operating spending limit is set for now. This records the current state and is not approval for unrestricted spending. Discuss a limit before enabling paid providers or infrastructure.
- Model API usage may have charges separate from ChatGPT Plus or other consumer subscriptions. Confirm the current billing arrangements for any selected provider before implementation.
- Costs to account for include model and speech APIs, hosting, database and backup storage, monitoring, mobile distribution, and any required domains or certificates.
- The first user is one project owner. A multi-user scale target is not defined.
- The owner confirmed that A.R.C.H.I.E. should support both online and offline operation. Which v0.1 functions work offline and how transitions behave remain architecture questions. Availability and response-time targets also remain open.
- Do not add optional providers or infrastructure until a required workflow justifies their cost and maintenance burden.
- Cost limits, usage alerts, and per-feature usage visibility should be considered before connecting paid services.

Compare provider and deployment options against the confirmed online/offline requirement. Review costs before enabling paid services. The owner will discuss a spending limit later, so no unrestricted spending is implied.

## Confirmed device and platform order

1. **Desktop or web on the current Windows development environment** for the first user-facing interface.
2. **Android phone** after the core assistant and chosen integrations work reliably in the first client.
3. **Samsung Galaxy Watch 7** after phone connectivity, Wear OS capabilities, privacy behavior, and notification limits have been checked.

The owner confirmed desktop/web first, followed by mobile, Galaxy Watch 7, and other compatible gadgets. Specific device support still depends on platform and use-case validation.

## Owner-confirmed future service targets

The owner identified Gmail, Google Calendar, WhatsApp, Instagram, and X (Twitter) as services they use. They also frequently use Spotify, Strava, Zomato, and BookMyShow. These apps can be discussed and added to planning at any stage. Specific workflows, technical feasibility, permission scopes, and write actions remain to be defined. All are outside v0.1.

## Open questions

- Which useful end-to-end workflow should anchor the confirmed v0.1 desktop or web assistant?
- Which tasks in the owner’s confirmed services should be included in later increments?
- Which data can be processed by a hosted provider, and which should stay local?
- What spending limit should be set before enabling paid providers or infrastructure?
- Which v0.1 functions must remain available offline, and what should happen when online services cannot be reached?
- What measurable result would make the first release useful to the owner?
