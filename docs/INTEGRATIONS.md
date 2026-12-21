# Current Tools and Integration Map

## Purpose

This map separates tools and devices already present in the project context from possible future integrations. It also lists workflow problems to validate. A mention in this document does not mean an integration has been selected or authorized.

## Known project context

| Tool or device | Context from project planning | Evidence status | Product implication |
|---|---|---|---|
| ChatGPT | Used for project planning and requirements discussion. | Confirmed in project conversation. | Keep decisions and product scope in repository documents so they can be used across sessions. |
| Codex | Intended implementation environment for repository work. | Confirmed as the planned workflow. | Make repository instructions, tasks, and progress easy to follow. |
| GitHub | Public A.R.C.H.I.E. repository used for project source and documentation. | Confirmed. | Repository tasks and change status are part of the development capability area. |
| Windows computer | Current development context. | Confirmed. | Desktop or web is the confirmed first client direction. |
| Android phone | Part of the intended device ecosystem. | Owner confirmed mobile after desktop/web. | Validate mobile permissions, background limits, notifications, and synchronization before committing to implementation details. |
| Samsung Galaxy Watch 7 | Part of the intended device ecosystem. | Owner confirmed watch after mobile. | Validate Wear OS capabilities, notification behavior, and companion-app needs before planning watch features. |

## Possible service integrations

The owner confirms the listed tools and apps as part of the current daily/frequently used tool set. This validates the inventory for planning. It does not define a concrete task sequence, approve account access, or select an integration. Workflow details can be discussed and recorded when the relevant product increment is planned.

| Service or provider | Possible role | Current status | Key validation needed |
|---|---|---|---|
| Google Calendar | Calendar summaries, scheduling, reminders. | Owner-confirmed current service. | Define workflow, read/write needs, permissions, and time-zone behavior. |
| Gmail | Search, summarize, and draft email. | Owner-confirmed current service. | Define workflow, minimum scopes, retention limits, and send confirmation behavior. |
| WhatsApp | Messaging assistance. | Owner-confirmed current service. | Discuss use cases later and check supported interfaces and permissions. |
| Instagram | Social media assistance. | Owner-confirmed current service. | Discuss use cases later and check supported interfaces and permissions. |
| X (Twitter) | Social media assistance. | Owner-confirmed current service. | Discuss use cases later and check supported interfaces and permissions. |
| Spotify | Music and listening-related assistance. | Owner-confirmed frequently used app. | Discuss desired workflow and supported interfaces later. |
| Strava | Activity-related assistance. | Owner-confirmed frequently used app. | Discuss desired workflow, data boundaries, and supported interfaces later. |
| Zomato | Restaurant and food-related assistance. | Owner-confirmed frequently used app. | Discuss desired workflow and any ordering or payment confirmation boundaries later. |
| BookMyShow | Movie and event-related assistance. | Owner-confirmed frequently used app. | Discuss discovery and booking workflows later. Any purchase action would need separate explicit handling. |
| Other social media services | Possible later social workflows. | Deferred for future discussion. | The list can be expanded at any stage after the service and desired workflow are discussed. |
| OpenAI | Possible primary model provider. | Candidate, not selected. | Compare capability, privacy settings, cost, latency, and terms for the chosen use cases. |
| Claude and Gemini | Possible additional model providers. | Optional candidates, not selected. | Add only if they solve a defined need and can be operated safely. |

Apps named by the owner are inputs for later planning. Their inclusion here does not select an API, approve data access, or add them to v0.1. The generic read, draft, write, and offline data-flow boundaries are documented in [`INTEGRATION_DATA_FLOWS.md`](INTEGRATION_DATA_FLOWS.md).

## Workflow currently known

The project planning discussion happens in ChatGPT. Implementation and repository changes are intended to happen through Codex and GitHub. The project tracker and repository documents are the shared record of decisions and progress.

## Confirmed client order

The owner confirmed desktop or web first, then mobile, Galaxy Watch 7, and other compatible gadgets. Specific mobile and wearable capabilities still require platform and use-case checks.

## Pain hypotheses to validate

| Hypothesis | Why it may matter | What to ask or observe |
|---|---|---|
| Project context may be repeated between planning and implementation tools. | Decisions can be lost between conversations and code changes. | Identify which facts or decisions Akhil has to restate and where they are currently kept. |
| Personal tasks and daily plans may be split across services. | Reviewing a day or making a plan may require several manual steps. | Confirm which calendar, task, and reminder apps are used and describe one routine planning workflow. |
| Some requests may be easier by voice or on a smaller device. | A quick interaction may require opening a full computer interface. | Identify when voice, phone, or watch access would be useful and what information is safe to show there. |
| Repeated tool actions may take time or be error-prone. | An assistant could prepare steps, while approvals protect consequential actions. | Provide one repeated workflow and indicate which steps may be prepared, approved, or automated. |
| Finding and preparing messages may be repetitive. | Search and drafting could reduce effort while the owner retains control over sending. | Confirm which messaging services are used and which communication tasks are safe to assist with. |
| Development work may need repository context and status checks. | A project-aware assistant could reduce manual lookup across issues, code, and documentation. | Identify the GitHub workflows that matter first and which actions should remain read-only. |

These are hypotheses based on the requested capabilities, not confirmed reports of daily pain. The owner has confirmed the current tool inventory. Specific repeated tasks, pain points, and desired assistant actions remain to be documented as individual workflows in later planning.

## Owner input needed

- What are two or three repeated tasks that currently take unnecessary effort?
- Which tools or actions must remain local or require your approval?
- Should GitHub assistance start with reading and explaining, or include proposing code changes?
- Which workflows should Gmail, Google Calendar, WhatsApp, Instagram, and X support in later phases?
- Which workflows should Spotify, Strava, Zomato, or BookMyShow support if they are added later?
