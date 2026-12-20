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

| Service or provider | Possible role | Current status | Key validation needed |
|---|---|---|---|
| Google Calendar | Calendar summaries, scheduling, reminders. | Owner-confirmed future target. | Define workflow, read/write needs, permissions, and time-zone behavior. |
| Gmail | Search, summarize, and draft email. | Owner-confirmed future target. | Define workflow, minimum scopes, retention limits, and send confirmation behavior. |
| WhatsApp | Messaging assistance. | Owner-confirmed future target. | Define use cases and check supported interfaces and permissions. |
| Instagram | Social media assistance to be discussed later. | Owner-confirmed future target. | Define allowed workflows and check supported interfaces and permissions. |
| X (Twitter) | Social media assistance to be discussed later. | Owner-confirmed future target. | Define allowed workflows and check supported interfaces and permissions. |
| Other social media services | Possible later social workflows. | Deferred for future discussion. | Identify the service and user need before adding it to the integration plan. |
| OpenAI | Possible primary model provider. | Candidate, not selected. | Compare capability, privacy settings, cost, latency, and terms for the chosen use cases. |
| Claude and Gemini | Possible additional model providers. | Optional candidates, not selected. | Add only if they solve a defined need and can be operated safely. |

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

These are hypotheses based on the requested capabilities, not confirmed reports of daily pain.

## Owner input needed

- What are two or three repeated tasks that currently take unnecessary effort?
- Which tools or actions must remain local or require your approval?
- Should GitHub assistance start with reading and explaining, or include proposing code changes?
- Which workflows should Gmail, Google Calendar, WhatsApp, Instagram, and X support in later phases?
