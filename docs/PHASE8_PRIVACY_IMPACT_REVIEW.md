# Phase 8 privacy impact review

**Task:** P08-C03  
**Status:** Complete as a source-and-document review  
**Reviewed:** 2026-12-29  
**Decision:** Development and synthetic-data use only. Real personal-content use remains NO-GO.

## Purpose and assessment

This review maps the information handled by the current browser conversation and local inference path, records controls visible in the repository, and identifies gaps that must be closed before the system handles personal information. It is based on source and project-document review plus current public Ollama documentation. No live provider, runtime, device, account, or host setting was checked for this task. No personal information, credential, hosted request, or paid service was used.

The design has a useful privacy boundary because the browser sends requests to the local API, the configured provider identifier is restricted to Ollama, the endpoint must be loopback, and the current route has no hosted fallback. The application also keeps conversation state in memory and avoids writing prompts or responses to browser storage. These controls reduce routine external disclosure in the intended local path. They do not establish that the running Ollama instance has cloud features disabled, that all host-level copies disappear, or that the workstation is adequately protected. Earlier Phase 5 evidence records unresolved host-protection and backup/recovery gaps. The host-protection and recovery concerns remain material.

**Overall privacy disposition:** acceptable only for synthetic development and evaluation data under the current documented controls. The residual confidentiality risk is not acceptable for personal content until the Phase 7 personal-content gate is explicitly cleared and the P08 follow-ups below are addressed. This is an engineering privacy assessment, not legal advice or a formal regulatory assessment.

## Data-flow inventory

| Stage | Information involved | Current handling and observed control | Remaining exposure or evidence gap |
| --- | --- | --- | --- |
| Browser entry | Draft prompt, visible user and assistant messages, conversation labels, and temporary bearer token | page.tsx and conversation-panel.tsx keep these in React page memory. Source review found no browser storage API for conversation data. Settings describes refresh or page close as clearing the visible list. | Content remains available to scripts and extensions with page access while the page is open, and may be affected by browser crash/session recovery or OS memory handling. Those host behaviors were not tested. |
| Browser to API | Prompt, bounded prior-turn context, route mode, request identifier, and bearer token | Requests target the configured local API base URL. Conversation and response routes require the local session token. The web interface selects offline_local. | A loopback default is not by itself proof that a running service is unreachable from other local processes or that deployment configuration cannot change. This review did not inspect a live listener or browser/network trace. |
| API handling | Prompt, selected context, generated response, and session/conversation identifiers | The API stores active conversation turns in process memory, limits context size and turn count, and associates context with a session. Reset and session revocation delete application-managed entries. Session and conversation expiry removes entries when accessed or when a new conversation triggers cleanup. | Content may exist in process memory while active. This application-level deletion is not secure erasure from RAM, operating-system paging, crash dumps, or other host artifacts. The expiry cleanup behavior and restart loss were reviewed in source, not exercised in a live test here. |
| Local inference | System prompt, current prompt, bounded context, model parameters, and resulting text | The local adapter sends a non-streaming chat request to a configured loopback Ollama URL. Configuration accepts only ollama, rejects cloud model tags, and has inference disabled by default. Redirects are disabled and the HTTP client does not trust proxy environment variables. There is no automatic provider fallback or retry. | The installed Ollama cloud-disable setting and runtime log were not inspected in this review. Official Ollama guidance says local-only mode requires disabling cloud features and restarting. Local model calls should not be described as externally isolated until that runtime state is verified. |
| Model readiness check | Loopback request metadata and model-tag list | When inference is enabled, a bounded content-free /api/tags check verifies whether the configured model is listed. The response list is used for the check and is not returned as conversation history. | A readiness result does not prove model quality, private host state, cloud-disable configuration, or whole-device offline behavior. |
| Logs and errors | Request identifiers, method, route, status, duration, normalized error code | Application logging uses a fixed metadata allowlist. Safe browser diagnostics omit prompt, response, bearer token, and raw server content. API errors use fixed messages. | Framework, reverse proxy, OS, runtime, crash, and deployment logs were not comprehensively inspected. Future diagnostics must preserve the content-free allowlist. |
| Provider and account data | Hosted prompt/response content, account identifiers, and billing metadata if a hosted route is added | No hosted provider, account, credential, hosted endpoint, or paid request is configured or authorized. A hosted-selected route returns unavailable before dispatch. | A future provider requires a separate product decision and a current review of the exact product, endpoint, region, retention configuration, contract, security controls, and cost. Existing public terms review is not an account-specific approval. |
| Model files and updates | Downloaded model weights, manifests, runtime updates, and associated network metadata | Current model is a local development/evaluation model. Model files live on the host. Official Ollama docs distinguish local inference from model downloads and cloud features. | Download and update traffic is separate from inference. Model provenance, licensing, update integrity, local file protection, and runtime cloud state remain relevant. This review did not perform downloads or inspect local model files. |

## Data minimization, retention, and deletion

The current browser does not persist the conversation list or prompt/response text in localStorage or IndexedDB. The browser holds the visible content and bearer token in page memory. The API retains only bounded active conversation context in process memory. Source constants cap a conversation at 12 stored turns and bound the input context; the idle lifetime is 30 minutes and the conversation cannot outlive its owning session. Reset and session revocation remove the corresponding API-managed content. API restart also loses the in-memory state.

These are application-level lifecycle controls. They do not prove that data is absent from operating-system paging, memory dumps, browser crash recovery, endpoint-security products, or other host-level systems. They do not constitute secure deletion. No durable conversation database, user memory store, analytics history, or persistent provider-usage store is part of the reviewed path. If any of those are introduced, retention periods, user access/export, deletion, backups, and recovery must be reviewed before implementation.

## External processing and runtime boundary

The current application configuration and request path support a local Ollama adapter only, and there is no silent local-to-hosted fallback. Ollama’s current public documentation states that it does not see prompts or data when Ollama runs locally. It documents disabling cloud features through disable_ollama_cloud or OLLAMA_NO_CLOUD=1, followed by an Ollama restart, and says logs show whether cloud was disabled. The same documentation separates cloud-hosted models from local models and describes model downloads as Internet activity. These statements describe the vendor’s published behavior. They do not verify this workstation’s running configuration or account state.

A local-only application route and an Ollama local-only runtime are separate conditions. Before personal-content processing, the runtime cloud-disable setting must be verified on the actual host, and a controlled synthetic test must confirm the expected local route and network boundary. Model download/update activity must be treated as a separate online operation. No such host check or network test was conducted for P08-C03.

## Risks and required treatment

| Risk | Current treatment | Required next action or gate |
| --- | --- | --- |
| Another local process, malicious extension, or compromised account can access active page or process memory | Page-memory state, authenticated local API session, process-local context, and bounded lifetime reduce persistence and exposure | Keep real personal content prohibited until Phase 7 host protection and runtime gates are met. Define the supported local threat model and device/session protections. |
| Ollama cloud features or a cloud model could be enabled outside the application’s current configuration | API rejects cloud model tags, uses a loopback endpoint, and does not configure a hosted fallback | Verify the installed runtime’s cloud-disable setting and startup log on the host. Fail closed if local-only mode cannot be confirmed. Record synthetic-only evidence. |
| Content survives outside application memory | Reset/revocation clear app-managed context; browser storage is not used | Close the host encryption, backup, paging/crash-dump, and recovery gaps in the Phase 7 gate. Do not claim secure erasure. |
| Logs or diagnostics capture content through an unreviewed layer | Application logger and browser error report use restricted metadata | Review actual deployment/server/runtime logging before broader use. Preserve allowlisted, content-free diagnostics. |
| Future hosted adapter exposes content or incurs charges | No hosted route, credentials, account, or paid use exists; route selection fails before hosted dispatch | Require a separate named-provider review, account-specific retention/security review, data-transfer disclosure, explicit owner authorization, and an approved spend limit before any request. |
| Model file or runtime update introduces integrity, licensing, or network risk | Current model is evaluation-only; no update was made in this review | Record source, digest, license, update process, and rollback evidence before production approval or use with personal content. |

## Decisions and boundaries

- Continue Phase 8 provider design and source review using synthetic information only.
- Keep hosted providers, provider accounts, paid requests, connected personal accounts, and real personal-content processing disabled or unauthorized.
- Do not interpret local inference as a guarantee that every host-level copy is protected or removed.
- Do not advertise secure deletion, whole-device offline behavior, or provider privacy beyond the evidence recorded here.
- Preserve the Phase 7 personal-content NO-GO gate until its host protection, runtime, backup/recovery, lifecycle, and online/offline evidence is explicitly closed.

## Follow-ups

1. In P08-C04, review the security threat model for browser, API, local runtime, host, logs, and future provider boundaries.
2. Before any real personal content, verify Ollama cloud-disabled state and the effective local endpoint on the workstation using synthetic input only.
3. Resolve the Phase 7 device-protection and recovery findings. Prior Phase 5 evidence records unresolved host-protection and backup/recovery gaps.
4. Re-review application and operational logging if deployment, diagnostics, telemetry, or a persistent data store changes.
5. If hosted inference is later proposed, name the provider product, model, endpoint, account, region, retention settings, and spend limit, then obtain explicit owner approval before connecting or sending data.

## Evidence reviewed

- Repository source review of apps/web/app/page.tsx, apps/web/app/conversation-panel.tsx, apps/web/app/settings-panel.tsx, services/api/src/archie_api/conversations.py, services/api/src/archie_api/routes/conversations.py, provider configuration, provider health, response service, and safe logging.
- Project evidence in PHASE8_PROVIDER_CONFIGURATION_VALIDATION.md, PHASE8_PROVIDER_SECRET_HANDLING.md, PHASE8_PROVIDER_TERMS_AND_DATA_REVIEW.md, PHASE8_DECISIONS_AND_OPEN_QUESTIONS.md, PHASE7_EXIT_GATE_RECONCILIATION.md, PHASE7_PROTECTED_STORAGE_AND_BACKUP.md, and P05_MODEL_INTEGRATION_REVIEW.md.
- Current public Ollama documentation, checked 2026-12-29: [Local FAQ](https://docs.ollama.com/faq) and [Quickstart](https://docs.ollama.com/quickstart).

## P08-C03 completion evidence

Completed a source-and-document privacy impact review, mapped the browser-to-API-to-local-provider flow, recorded application-level retention and deletion behavior, separated documented vendor statements from unverified local runtime state, and listed residual risks and prerequisites for any personal-content or hosted-provider use. No application code, runtime setting, account, provider, device configuration, credential, or data was changed. No live host/provider check or runtime test was performed. P08-C04 is next for the Phase 8 security threat review. Personal-content use remains NO-GO.

