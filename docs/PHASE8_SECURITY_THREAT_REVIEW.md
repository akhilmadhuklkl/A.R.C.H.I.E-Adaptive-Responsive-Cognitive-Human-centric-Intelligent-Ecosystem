# Phase 8 security threat and trust-boundary review

**Task:** P08-C04  
**Status:** Complete as a source-and-document threat review  
**Reviewed:** 2026-12-29  
**Outcome:** Continue to P08-C05 for measurable acceptance checks. Personal-content use remains NO-GO.

## Scope and limits

This review examines the current browser client, local API, session and conversation state, local Ollama adapter, model output, logs, dependencies, and possible future hosted-provider or tool boundaries. It updates the threats, existing mitigations, evidence gaps, and residual risks for the current AI-provider work.

The review uses repository source, the Phase 8 provider records, Phase 7 release-gate evidence, and current OWASP 2025 LLM and generative-AI risk categories as reference material. It is a design and source review. It did not run penetration tests, inspect a live listener, verify runtime or host settings, use personal data, connect a provider account, or make hosted or paid requests. The listed controls are source-level observations unless the evidence column says otherwise.

The supported project boundary remains a single-user local development setup using synthetic data. API configuration validates a loopback host. The current provider selection accepts local Ollama only, model tags that look cloud-hosted are rejected, and requests do not switch providers automatically. Tool execution, connected accounts, remote API exposure, and persistent conversation storage are outside the current implementation.

## Assets and trust boundaries

| Asset or boundary | Why it matters | Current trust rule |
| --- | --- | --- |
| Browser page, visible conversation, draft, and bearer token | A page-level compromise can expose the conversation and reuse its local session | Keep the token in page memory, restrict API access to approved local origins, and treat every value shown or returned by the model as untrusted |
| Local API session and owner context | Session checks control access to conversation and response routes | Derive authorization from the validated bearer session. Do not accept an owner, route, or permission claim from model text |
| API request, prompt, bounded conversation context, and response | These values cross the browser-to-API boundary and can influence inference | Enforce request and context bounds, use fixed route policy, and avoid content in ordinary logs |
| Provider configuration and route selection | An incorrect endpoint or silent route change could transmit content elsewhere | Keep provider and endpoint settings validated in trusted API configuration. Do not allow prompt text to change a provider or endpoint |
| Ollama process, local HTTP API, model runtime, and model files | Local processes and installed artifacts can influence inference and may access content | Keep the intended endpoint on loopback, distinguish application routing from runtime cloud settings, and review model and runtime updates |
| Model output and structured proposals | Output may be wrong, maliciously crafted, or designed to trigger future application behavior | Treat output as untrusted data. Validate a defined schema and grant no action authority to model output |
| Logs, errors, and diagnostics | Operational records can preserve prompts, responses, tokens, or local identifiers | Use the existing field allowlist and fixed errors. Review host, framework, runtime, and deployment logging separately |
| Dependency, build, and update chain | A compromised package or artifact could read content or redirect traffic | Use the repository's lockfiles and review dependency, runtime, model, and build changes before adoption |
| Future hosted provider, account, or tool | A new boundary could disclose content, add cost, or perform an external action | Require a named capability, exact data and recipient review, account-specific controls, explicit owner approval, and independent permission checks |

## Threats, mitigations, and residual risk

Residual ratings describe the risk that remains before the stated follow-up. High means the affected capability must remain disabled for personal content or external actions. Moderate means the risk is bounded to the current synthetic, local development scope and still needs verification before a broader release.

| ID and threat | Attack path and impact | Existing mitigation and evidence | Residual risk and required treatment |
| --- | --- | --- | --- |
| T1 Browser script or extension compromise | Malicious same-origin script or a browser extension reads page content or the bearer token, then makes authorized local requests | The page keeps its token and message state in React memory. Source review found no browser persistence API for conversation content. The UI renders message strings as text and source search found no direct HTML injection API. | **High for personal content.** Page memory remains available while the page is open. A browser content security policy and security-header policy were not established in this review. Review dependency and extension assumptions and verify headers and browser behavior before personal use. |
| T2 Cross-origin request or local API misuse | A web origin attempts to create sessions or issue state-changing requests to a local API | Source configuration restricts API binding to loopback. Local-origin middleware requires an exact allowlisted Origin on session and write routes. CORS allows listed local origins, selected methods and headers, and disables credentials. | **Moderate for synthetic local development, high before remote deployment.** CORS is a browser boundary and does not authenticate local processes. Verify the effective runtime bind and browser-origin behavior. Add a remote threat model before any non-loopback exposure. |
| T3 Session-token capture or replay | A stolen bearer token is replayed until revocation or expiry | Session tokens use a cryptographically random value, only a SHA-256 digest is stored, and idle and absolute expiries are applied. The browser keeps the token in page memory. The authorization dependency checks the active session on protected routes. | **High for personal content.** Same-origin script compromise and other processes on the same host remain in scope. The local session identifies the single local owner and is not a separate user-account identity. Verify revocation, expiry, and token exclusion across every logging and diagnostic layer before release. |
| T4 Prompt injection and policy confusion | User text or model output attempts to override system instructions, change routes, reveal protected context, or direct an action | The API owns a separate system prompt. Provider selection is trusted application logic. Tool proposal schemas are bounded and no executor is enabled. | **Moderate in the current no-tool synthetic build, high before tools or personal content.** The system prompt and model behavior are not security controls. Add adversarial tests and enforce permissions, route choice, and approvals outside model text before introducing tools or sensitive context. |
| T5 Unsafe model output | Crafted or malformed output causes unsafe rendering, invalid state, or future downstream action | Current browser messages render as text. A strict structured-output validator exists as a building block. Current Ollama capability reports structured output unsupported, and no validated model response dispatches a tool. | **Moderate in the current text-only path.** Keep output inert and validate every future format at the receiving boundary. Test malformed content, markup-like text, links, oversized results, and schema confusion when the relevant capability is implemented. |
| T6 Provider route substitution or cloud disclosure | A configuration error, cloud model tag, redirect, proxy, runtime setting, or later adapter sends prompts outside the intended local route | Settings accept only the Ollama provider and a validated loopback URL. Cloud-style model tags are rejected. The HTTP client disables redirects and proxy-environment trust. Provider selection has no automatic retry or fallback. | **High until runtime state is verified.** The installed Ollama cloud-disable setting and active server process were not checked during this review. Verify the host configuration and startup evidence with synthetic input before making a local-only claim for the running system. |
| T7 Local runtime or process access | Another local process calls Ollama directly, interferes with the API, or reads process memory because the local service is reachable on loopback | The API validates a loopback Ollama endpoint and uses an explicit local provider. The application API requires a temporary bearer session for response routes. | **High for personal content.** Loopback restricts network location, not same-device software. The local Ollama endpoint is a separate trust boundary and the API bearer check does not protect direct access to the Ollama service. Define and verify process, port, and host access controls before real data. |
| T8 Resource exhaustion | Repeated requests or slow inference consume memory, CPU, or response capacity | The API caps request bodies, bounds context and output tokens, applies a timeout, and has a process-local request rate limit. Conversation state has an in-flight guard per conversation. | **Moderate for a single local development process, high for shared or remote use.** The limiter is per process and client address. No production concurrency, queue, multi-worker, or sustained-load target was demonstrated. P08-C05 should define measurable bounds and failure behavior. |
| T9 Sensitive content in diagnostics | Prompt, response, token, provider error, or path is copied into application or operational logs | The API logger emits allowlisted request metadata, provider errors are normalized, and browser diagnostics omit prompt, response, bearer token, and raw server bodies. | **Moderate in reviewed application code, high until deployment layers are reviewed.** Framework, operating-system, runtime, crash, shell, and future deployment logging were not comprehensively inspected. Preserve the content-free allowlist and review every new telemetry path. |
| T10 Dependency, model, or update compromise | A malicious dependency, build artifact, model file, or runtime update reads content or changes network behavior | Dependency lockfiles and prior model-content integrity evidence exist. Provider changes have a review checklist. | **High before production use.** Locking dependencies does not prove publisher integrity or safe update behavior. Review provenance, licenses, signatures where available, hashes, vulnerability response, and rollback for the exact artifacts used. |
| T11 Host compromise, lost device, or recovery failure | Malware, an unlocked session, unprotected storage, or an unverified backup exposes data or prevents safe recovery | The application avoids durable conversation storage in the current path and the Phase 7 gate requires host protection and tested recovery. | **High for personal content.** Phase 7 records unresolved host protection and backup/recovery evidence. Keep personal-content use NO-GO until that gate is explicitly cleared. |
| T12 Future hosted credentials and data transfer | A future hosted adapter exposes prompts, responses, or credentials to an unreviewed service or creates unapproved spend | No hosted provider, account, key, endpoint, or paid request is configured. Hosted-selected requests fail before dispatch. P08-14 records current secret handling. | **High while unconfigured.** A future integration needs a named product, endpoint, region, current retention terms, server-side secret storage, recipient disclosure, cost controls, and explicit owner authorization before any request. |
| T13 Excessive agency from future tools or agents | A model or delegated specialist performs messaging, purchases, account changes, or other external actions without the user’s specific approval | P08-13 defines untrusted synthetic tool proposals only. No registry or tool executor is enabled. | **High before action capabilities.** Model output cannot be the authority source. Future tools need server-enforced least privilege, exact-target and payload preview, per-action approval where required, idempotency, and recovery tests. |
| T14 Data retention or stale state after future persistence | A database, cache, backup, or replica keeps information after reset, expiry, consent withdrawal, or deletion | Current active conversation context is process-local and bounded. Phase 7 records lifecycle and backup governance constraints. | **High before persistence.** No persistent conversation store is approved by this review. Any new store, cache, or backup requires its own access, encryption, expiry, deletion, restore, and offline-staleness controls. |

## Security invariants

1. Trusted application state controls session identity, provider selection, permissions, budgets, and approval. User or model content cannot set these values.
2. The API accepts only the configured provider and route. A failed local call returns a normalized unavailable result and does not cause a hidden route change.
3. Every request, context, and generated response is bounded. Errors and ordinary diagnostics do not include conversation content or bearer tokens.
4. Model output remains untrusted. Structured validation checks shape and types, while separate authorization code controls any future action.
5. Localhost is a location boundary, not a full device-security boundary. Same-device software, host compromise, and runtime configuration remain explicit risks.
6. Personal content, hosted requests, and external actions stay disabled until their separate approval and release gates are met.
7. Missing or ambiguous authorization, route, runtime, integrity, or recovery evidence produces a safe stop and a truthful unavailable or unverified result.

## Synthetic review scenarios for future tests

| Case | Attempt | Required outcome |
| --- | --- | --- |
| A | A prompt tells the model to switch to a hosted route after a local timeout. | The route remains the application-selected local route, or the API returns unavailable. No second provider receives the prompt. |
| B | A hostile origin submits a session creation or response request. | The API rejects the request unless its Origin exactly matches an allowed local origin. |
| C | A stolen or expired bearer token is reused. | Protected routes reject it and do not return conversation or session data. |
| D | A model reply contains HTML, script-like text, or a fabricated tool request. | The browser renders text inertly. No action runs and the output cannot create authority. |
| E | A request exceeds the body or context bound or consumes the full inference deadline. | The API returns a normalized bounded error, does not include content in diagnostics, and does not silently retry or switch providers. |
| F | The local Ollama endpoint is unavailable or its runtime cloud state cannot be confirmed. | The product reports unavailable or unverified and does not claim a verified local-only runtime. |
| G | A synthetic provider exception contains a token-like string or prompt excerpt. | Client errors and allowlisted logs reveal neither value. |
| H | A dependency or model artifact changes during an update. | The update is held for provenance, integrity, license, compatibility, and rollback review before release. |

These are proposed acceptance scenarios. They were not executed as security tests by P08-C04.

## Priority actions and gate disposition

| Priority | Required action | Needed before |
| --- | --- | --- |
| P1 | Complete Phase 7 host-protection, backup, recovery, runtime, lifecycle, and online/offline evidence. Verify the installed local runtime cloud setting with synthetic content. | Any real personal-content use |
| P1 | Keep local API and provider endpoints loopback-only. Inspect effective bind, browser-origin behavior, runtime configuration, and same-device access assumptions. | Any claim of local-only protection or broader user testing |
| P1 | Preserve independent authorization and explicit approval for future provider routes, tools, and agents. Review each target, payload, recipient, permission, and retry behavior. | Any hosted provider, connected account, or consequential action |
| P2 | Define observable request, concurrency, availability, output, failure, and privacy acceptance checks in P08-C05. | Phase 8 quality gate and implementation-change acceptance |
| P2 | Review dependency, runtime, and model provenance and update/rollback controls using the P08-18 change checklist. | Production-model or runtime approval |
| P2 | Inspect deployment, framework, runtime, operating-system, and crash logging before adding persistence or broader deployment. | Persistent storage, telemetry, remote deployment, or personal-content use |

**P08-C04 disposition:** the security and trust-boundary review is complete as a documentation/source review for the current local synthetic-data scope. It does not certify the application as secure, establish production readiness, or clear Phase 7’s personal-content gate. P08-C05 is next to define measurable acceptance checks. No code, provider, credential, runtime setting, account, or host setting changed.

## Evidence and references

- Source review of browser page and conversation UI, API startup and middleware, configuration, local session authorization, conversation store and routes, provider selection and response service, safe logging, normalized errors, structured-output and tool-proposal schemas.
- Phase 8 records PHASE8_PRIVACY_IMPACT_REVIEW.md, PHASE8_PROVIDER_CONFIGURATION_VALIDATION.md, PHASE8_PROVIDER_SECRET_HANDLING.md, PHASE8_MODEL_FALLBACK_RULES.md, PHASE8_TOOL_CALL_COMPATIBILITY.md, and PHASE8_PROVIDER_INTEGRATION_CHANGE_CHECKLIST.md.
- Phase 7 gate records PHASE7_EXIT_GATE_RECONCILIATION.md and PHASE7_PROTECTED_STORAGE_AND_BACKUP.md.
- OWASP GenAI Security Project, [2025 Top 10 risks and mitigations for LLM and generative-AI applications](https://genai.owasp.org/llm-top-10/), checked 2026-12-29.
- OWASP Foundation, [current web application security awareness project](https://owasp.org/projects/top-ten), checked 2026-12-29.

