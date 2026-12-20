# Use Cases

## Status

These use cases describe the six capability areas the owner has made mandatory parts of A.R.C.H.I.E.’s product scope. Their detailed flows will be refined during planning. Delivery can happen in phases, but no area is optional or removed from the overall scope.

## Primary user context

The initial user is the project owner. The planned device context includes a Windows computer, Android phone, and Samsung Galaxy Watch 7, subject to platform validation. The owner has not specified personal accessibility requirements, so the initial product baseline should include keyboard support, screen-reader semantics, readable scaling, non-color-only status cues, and text alternatives for voice.

## UC-001 — Ask a question using personal context

- **Primary actor:** Project owner
- **Goal:** Get a useful answer using relevant context the owner has chosen to provide.
- **Preconditions:** The owner has opened ARCHIE and supplied or approved the context used for the request.
- **Main flow:** The owner asks a question. ARCHIE identifies relevant available context, responds, and makes uncertainty clear.
- **Alternative and failure flows:** ARCHIE asks for missing details, explains that a source is unavailable, or responds without personal context when none is needed.
- **Data and permissions involved:** User request and only the context required for that answer.
- **Acceptance criteria:** The owner can tell what context was used, correct an incorrect assumption, and continue without saving the context as long-term memory.

## UC-002 — Review the day and organize tasks

- **Primary actor:** Project owner
- **Goal:** Understand upcoming commitments and organize tasks or reminders.
- **Preconditions:** A supported productivity service is connected with the required permission.
- **Main flow:** The owner requests a daily overview. ARCHIE summarizes relevant events and tasks, identifies possible conflicts, and offers a draft plan.
- **Alternative and failure flows:** ARCHIE reports missing or stale service data and does not invent calendar or task details.
- **Data and permissions involved:** Approved calendar and task data. Creating or changing an item requires the agreed confirmation flow.
- **Acceptance criteria:** The owner can inspect the source details and approve or reject proposed changes.

## UC-003 — Make a quick voice request

- **Primary actor:** Project owner
- **Goal:** Ask or hear a brief response using a supported device.
- **Preconditions:** The device supports the chosen voice flow and the owner has granted microphone permission.
- **Main flow:** The owner deliberately starts voice input, speaks a request, and receives a spoken or on-screen response.
- **Alternative and failure flows:** ARCHIE indicates when speech was not understood, allows retry, and handles permission or network failure clearly.
- **Data and permissions involved:** Audio needed for the interaction and any transcript required to answer. Retention remains to be decided.
- **Acceptance criteria:** Recording state is visible, the owner can stop the interaction, and an accessible text alternative exists.

## UC-004 — Prepare or run an approved tool workflow

- **Primary actor:** Project owner
- **Goal:** Reduce repetitive steps across an approved tool.
- **Preconditions:** The integration is connected and the requested operation is within its granted permissions.
- **Main flow:** The owner requests an operation. ARCHIE explains the intended action, requests confirmation when required, executes the allowed operation, and reports the outcome.
- **Alternative and failure flows:** ARCHIE refuses an unauthorized action, asks for clarification, or reports partial failure without claiming success.
- **Data and permissions involved:** Minimum integration data and action-specific permission. External content is treated as untrusted input.
- **Acceptance criteria:** The owner can see the recipient or target, review consequential changes, and find the outcome in activity history.

## UC-005 — Find, summarize, or draft email and messages

- **Primary actor:** Project owner
- **Goal:** Get help with communication while retaining control over what is sent.
- **Preconditions:** A supported messaging service is connected with the required permission.
- **Main flow:** The owner asks ARCHIE to locate or summarize content, or to draft a response. ARCHIE presents the source or draft for review.
- **Alternative and failure flows:** ARCHIE reports search or access limitations and does not send when the owner has only asked for a draft.
- **Data and permissions involved:** Approved message content and recipient information. Sending requires the defined action confirmation.
- **Acceptance criteria:** The owner can review recipients and full content before sending and can edit or discard the draft.

## UC-006 — Get help with development and GitHub work

- **Primary actor:** Project owner
- **Goal:** Understand project status or complete an approved repository task.
- **Preconditions:** The relevant repository is accessible and the requested operation is supported.
- **Main flow:** The owner asks about a project task. ARCHIE inspects relevant project information, proposes or makes the requested change within scope, and reports files changed and verification performed.
- **Alternative and failure flows:** ARCHIE explains missing access, uncertain requirements, or failed checks and does not claim a push or deployment succeeded without evidence.
- **Data and permissions involved:** Repository contents and the requested GitHub capabilities.
- **Acceptance criteria:** Changes are reviewable, repository actions are reported accurately, and commits or pushes occur only as directed by the owner.

## Prioritization

All six areas are required in the overall product scope. The first-release use cases and delivery order still need to be chosen. Sequencing determines when an area is built, not whether it belongs in A.R.C.H.I.E.
