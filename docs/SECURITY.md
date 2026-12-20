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

## Decisions still needed

- Which data can be sent to model or speech providers?
- What local processing is required, if any?
- How long should conversations and operational records be retained?
- Which actions require confirmation, and what evidence should be kept after execution?
- What export and deletion behavior is required for account data and backups?

- Never commit credentials, API keys, tokens, or private user data.
- Request only the permissions needed for an approved capability.
- Keep the user informed about data collection, processing, and retention.
- Provide clear controls for inspecting and deleting stored personal data.
- Require suitable user confirmation for consequential external actions.
- Treat external content as untrusted input when it can influence tools or actions.
- Record security-relevant actions without logging secrets or unnecessary personal content.
- Define incident response and dependency update practices before production use.
