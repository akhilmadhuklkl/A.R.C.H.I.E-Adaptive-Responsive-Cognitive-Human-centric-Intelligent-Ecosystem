# Security and Privacy

Phase 4 implementation security and failure-path evidence is recorded in [`PHASE4_SECURITY_RECOVERY_REVIEW.md`](PHASE4_SECURITY_RECOVERY_REVIEW.md). That review is limited to the current local API foundation and records the enforced 128 KiB total request-body limit and runtime/provider checks that remain before release. The matching privacy review is in [`PHASE4_PRIVACY_REVIEW.md`](PHASE4_PRIVACY_REVIEW.md), which inventories current request, session, logging, and repository data handling and defines review triggers for future data flows.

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

Memory and storage boundaries for active context, diagnostics, and future personal memory are detailed in [`MEMORY_BOUNDARIES.md`](MEMORY_BOUNDARIES.md).

Phase 2 architecture-specific privacy impacts and release gates are recorded in [`PHASE2_PRIVACY_REVIEW.md`](PHASE2_PRIVACY_REVIEW.md).

Phase 3 repository, dependency, CI, tracker, and developer-setup privacy impacts are recorded in [`PHASE3_PRIVACY_REVIEW.md`](PHASE3_PRIVACY_REVIEW.md). This initialization review does not approve application processing of personal conversations.

Phase 2 architecture-specific security threats, boundaries, priorities, and verification gates are recorded in [`PHASE2_SECURITY_REVIEW.md`](PHASE2_SECURITY_REVIEW.md).

Phase 3 repository and developer-pipeline threats, current controls, residual risks, and follow-up gates are recorded in [`PHASE3_SECURITY_REVIEW.md`](PHASE3_SECURITY_REVIEW.md). This is a setup-stage review and does not establish application security.

## v0.1 privacy impact review

**Status:** Draft planning review for the owner-confirmed desktop or web conversation. Revisit after the client, deployment, and model provider are selected.

### Intended data flow

| Data                                       | v0.1 use                                                                       | Storage and access boundary                                                                                                                                                                                                                           | Open item                                                                                                                                                                   |
| ------------------------------------------ | ------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| User prompt and earlier conversation turns | Used to answer and handle follow-up context in the active conversation.        | Keep in active session memory only. Do not add application database, browser local storage, analytics, or content-bearing logs.                                                                                                                       | Confirm exact session behavior and inspect implementation before release.                                                                                                   |
| Model request and response                 | A provider may receive the prompt and context needed for the current response. | Provider processing is outside the app’s own memory boundary and may involve provider-side retention or safety processing.                                                                                                                            | Review the selected provider’s current terms, settings, processing location, retention, and deletion behavior before real personal data is sent.                            |
| Operational metadata                       | Diagnose failures and measure latency/reliability.                             | The local API emits JSON logs with an allowlist of method, route template, status, duration, level, timestamp, and fixed event name. It excludes request/response content, bearer tokens, headers, query strings, client IPs, and arbitrary messages. | Request-wide UUIDv4 correlation IDs are carried in API response headers, normalized errors, and structured logs. Review logging and telemetry configuration before release. |
| Credentials                                | Authenticate the app to its model provider if applicable.                      | Keep server-side or in an approved secret store. Never embed in browser code or commit to Git.                                                                                                                                                        | Decide deployment and secret-management approach.                                                                                                                           |

### Main risks and required controls

| Risk                                                                                      | Required control before release                                                                                                                                       |
| ----------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Sensitive text is sent to a hosted provider without the owner understanding the handling. | Select a provider only after documenting data sent, provider processing, retention, relevant settings, and cost. Clearly disclose the provider boundary to the owner. |
| Conversation text remains after a reset or app restart.                                   | Keep app-managed conversation state ephemeral, clear it on reset, and test storage, crash, and restart behavior. Do not claim provider-side deletion unless verified. |
| Logs or analytics expose conversation content or secrets.                                 | Use content-free operational metadata by default and inspect error reporting, tracing, and analytics settings.                                                        |
| A malicious or misleading prompt causes unsafe behavior.                                  | v0.1 has no external action tools. Treat user content as input, keep uncertainty visible, and do not add action capabilities through hidden routes.                   |
| A browser or deployment is accessed by someone else.                                      | Decide whether authentication is needed based on deployment exposure. Avoid public deployment of a personal assistant without an access-control decision.             |

### v0.1 privacy boundary

The phrase “no persistent memory” means the A.R.C.H.I.E. application does not retain conversation history as personal memory across sessions. It does not mean that text is never processed or retained by a selected model provider, nor does it automatically prevent operating-system, browser, network, or provider records. Those boundaries must be explained and reviewed before the app handles real personal context. Until then, use synthetic or non-sensitive test data.

## v0.1 security threats and trust boundaries

**Status:** Draft threat review for planning. This is not a code audit or penetration test. Revisit after selecting the app architecture, provider, and deployment model.

### Trust boundaries

1. The owner and their browser or desktop client provide prompts and receive responses.
2. The A.R.C.H.I.E. application, if implemented with a server component, handles requests and provider credentials.
3. A model provider may receive conversation text and return generated content.
4. Build dependencies, hosting, and operational tooling may affect the application and its data.

There are no service connectors, action tools, persistent memory stores, or automation paths in the v0.1 scope. Any such capability changes this review and needs a new permission and threat assessment.

### Threats and planned mitigations

| Threat                                                                                  | v0.1 impact                                                         | Planned mitigation and verification                                                                                                                                                   |
| --------------------------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Provider credential exposed in browser bundle, repository, or logs                      | Unauthorized provider use, cost, or account abuse.                  | Keep credentials server-side or in an approved secret store, redact errors, scan changes for secrets, and verify built client assets contain no key.                                  |
| Cross-site scripting or unsafe rendering of model output                                | Malicious content could execute in the client or mislead the owner. | Render responses as text or through a safe renderer, escape untrusted content, avoid unsafe HTML execution, and test with hostile markup examples.                                    |
| Prompt injection or deceptive instructions in conversation content                      | Could manipulate responses or future tools.                         | Treat conversation text as untrusted input, preserve explicit scope constraints, and expose no external action tools in v0.1. Test representative adversarial prompts.                |
| Unauthenticated access to a remotely hosted instance                                    | Another person could use the assistant or consume provider quota.   | Decide deployment exposure and authentication before remote deployment. Do not publish a personal instance until access control is defined and tested.                                |
| Sensitive content retained in logs, crash reports, browser storage, or provider systems | Privacy loss beyond the active session.                             | Apply content-free logging, avoid app-side persistence, test reset/restart behavior, and review provider and telemetry retention before real personal data.                           |
| Request flooding or unusually large prompts                                             | Cost spikes, degraded service, or denial of use.                    | Set request and input-size limits appropriate to the chosen architecture, add usage monitoring, and establish a spending limit before production use.                                 |
| Vulnerable or compromised dependencies/build pipeline                                   | Malicious code or data exposure.                                    | Use maintained dependencies, review lockfile changes, run available dependency and secret checks, and restrict build/deploy credentials. Final controls depend on the selected stack. |
| Network or provider failure reported as a successful answer                             | User may rely on an incomplete or fabricated result.                | Show clear errors, preserve retry behavior, and ensure failures cannot be mistaken for a completed response.                                                                          |

### Residual risks and release gates

- Provider-side data handling cannot be controlled solely by the A.R.C.H.I.E. client. Review and disclose it before sending real personal context.
- A web application cannot guarantee deletion of browser, operating-system, network, or provider records. State the boundary accurately.
- Authentication, rate limiting, secure headers, dependency scanning, deployment secrets, and monitoring depend on architecture decisions that are still open.
- Before release, inspect the actual implementation, run security and dependency checks supported by the chosen stack, test the reset and failure cases, and resolve all critical or high-severity findings.

## Decisions still needed

- Which data can be sent to model or speech providers?
- What local processing is required, if any?
- How long should conversations and operational records be retained?
- Which actions require confirmation, and what evidence should be kept after execution?
- What export and deletion behavior is required for account data and backups?
- Which model-provider processing and retention terms are acceptable for active conversation text?

Configuration and secret-handling rules for the selected web/API stack are detailed in [`CONFIGURATION_SECRETS.md`](CONFIGURATION_SECRETS.md).

## Ongoing security controls

- Never commit credentials, API keys, tokens, or private user data.
- Request only the permissions needed for an approved capability.
- Keep the user informed about data collection, processing, and retention.
- Provide clear controls for inspecting and deleting stored personal data.
- Require suitable user confirmation for consequential external actions.
- Treat external content as untrusted input when it can influence tools or actions.
- Record security-relevant actions without logging secrets or unnecessary personal content.
- Define incident response and dependency update practices before production use.
