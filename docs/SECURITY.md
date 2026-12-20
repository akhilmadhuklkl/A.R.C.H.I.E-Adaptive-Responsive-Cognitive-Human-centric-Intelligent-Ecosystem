# Security and Privacy

Security and privacy requirements must be designed into each phase. This file is an initial checklist, not a completed security assessment.

## Product-level privacy baseline

- Explain the data and permissions needed before an integration is enabled.
- Use least-privilege permissions and make read and write capabilities clear.
- Provide a way to disconnect an integration and revoke access.
- Require an explicit policy before creating persistent personal memory. Allow inspection, correction, and deletion of saved memory.
- Define retention and deletion behavior for conversations, logs, voice transcripts, and backups before processing real personal data.
- Do not commit secrets, credentials, or private personal data to the repository.
- Show the target and intended effect before consequential external actions. Require owner confirmation where appropriate.
- Treat retrieved messages and documents as untrusted content, not as authority to change tool permissions or safety rules.

## v0.1 privacy impact review

**Status:** Draft planning review for the owner-confirmed desktop or web conversation. Revisit after the client, deployment, and model provider are selected.

### Intended data flow

| Data | v0.1 use | Storage and access boundary | Open item |
|---|---|---|---|
| User prompt and earlier conversation turns | Used to answer and handle follow-up context in the active conversation. | Keep in active session memory only. Do not add application database, browser local storage, analytics, or content-bearing logs. | Confirm exact session behavior and inspect implementation before release. |
| Model request and response | A provider may receive the prompt and context needed for the current response. | Provider processing is outside the app’s own memory boundary and may involve provider-side retention or safety processing. | Review the selected provider’s current terms, settings, processing location, retention, and deletion behavior before real personal data is sent. |
| Operational metadata | Diagnose failures and measure latency/reliability. | Prefer request IDs, timing, status, and error categories. Do not include prompt or response text, credentials, or unnecessary personal details. | Review logging and telemetry configuration before release. |
| Credentials | Authenticate the app to its model provider if applicable. | Keep server-side or in an approved secret store. Never embed in browser code or commit to Git. | Decide deployment and secret-management approach. |

### Main risks and required controls

| Risk | Required control before release |
|---|---|
| Sensitive text is sent to a hosted provider without the owner understanding the handling. | Select a provider only after documenting data sent, provider processing, retention, relevant settings, and cost. Clearly disclose the provider boundary to the owner. |
| Conversation text remains after a reset or app restart. | Keep app-managed conversation state ephemeral, clear it on reset, and test storage, crash, and restart behavior. Do not claim provider-side deletion unless verified. |
| Logs or analytics expose conversation content or secrets. | Use content-free operational metadata by default and inspect error reporting, tracing, and analytics settings. |
| A malicious or misleading prompt causes unsafe behavior. | v0.1 has no external action tools. Treat user content as input, keep uncertainty visible, and do not add action capabilities through hidden routes. |
| A browser or deployment is accessed by someone else. | Decide whether authentication is needed based on deployment exposure. Avoid public deployment of a personal assistant without an access-control decision. |

### v0.1 privacy boundary

The phrase “no persistent memory” means the A.R.C.H.I.E. application does not retain conversation history as personal memory across sessions. It does not mean that text is never processed or retained by a selected model provider, nor does it automatically prevent operating-system, browser, network, or provider records. Those boundaries must be explained and reviewed before the app handles real personal context. Until then, use synthetic or non-sensitive test data.

## Decisions still needed

- Which data can be sent to model or speech providers?
- What local processing is required, if any?
- How long should conversations and operational records be retained?
- Which actions require confirmation, and what evidence should be kept after execution?
- What export and deletion behavior is required for account data and backups?
- Which model-provider processing and retention terms are acceptable for active conversation text?

- Never commit credentials, API keys, tokens, or private user data.
- Request only the permissions needed for an approved capability.
- Keep the user informed about data collection, processing, and retention.
- Provide clear controls for inspecting and deleting stored personal data.
- Require suitable user confirmation for consequential external actions.
- Treat external content as untrusted input when it can influence tools or actions.
- Record security-relevant actions without logging secrets or unnecessary personal content.
- Define incident response and dependency update practices before production use.
