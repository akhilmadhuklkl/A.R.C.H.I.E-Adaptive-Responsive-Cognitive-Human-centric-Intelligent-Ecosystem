# Phase 2 Architecture Security Review

## Status and scope

This is a design-stage threat review of the current browser-first A.R.C.H.I.E. architecture. It uses the Next.js/React/TypeScript and FastAPI/Python baseline, explicit online/offline route policy, ephemeral v0.1 conversation context, and deferred future integrations and agents. It is not an implementation audit, penetration test, or production security approval. Revisit it when deployment, inference providers, authentication, or capabilities change.

The v0.1 boundary contains one owner, a browser client, an API, and a selected inference route. It has no app-managed persistent memory, integrations, external action tools, or agent orchestration. The owner’s online/offline feature-parity requirement remains unproven.

## Assets and security goals

| Asset | Security goal | Current design boundary |
|---|---|---|
| Prompt and response content | Confidentiality and session isolation | Active conversation only in application memory; provider processing is a separate boundary. |
| Provider credentials and local service access | Prevent theft, misuse, and unauthorized requests | Secrets remain outside browser bundles and source control. Local endpoint controls are not yet implemented or tested. |
| Route choice and request authorization | Preserve user intent and prevent silent disclosure | FastAPI validates the explicit route. Connectivity alone does not authorize hosted processing. |
| Session context | Prevent cross-session exposure and unintended retention | Context is bound to one session and cleared on reset/end. Storage and restart behavior require implementation tests. |
| Service grants and consequential actions | Prevent unauthorized reads/writes | No grants or tools exist in v0.1. Future access is deny-by-default and requires scoped authorization and action confirmation. |
| Build and dependency chain | Preserve software integrity | Lockfile, dependency, secret, and deployment controls depend on the actual implementation pipeline. |

## Trust boundaries

1. **Browser to application API.** Browser state and requests are attacker-controlled. The UI cannot enforce route, session, or permission policy by itself.
2. **Application API to inference runtime/provider.** Prompts cross a processing boundary. Local and hosted routes have different network, retention, and credential risks.
3. **Browser to local API/runtime.** A local service can still be targeted by hostile websites or local processes. Loopback access must use origin checks, request authentication or an equivalent control, and safe binding. Exact controls require a selected topology.
4. **Application to future integrations/tools.** External content is untrusted input. Any future connector introduces account tokens, scopes, service availability, and possible write effects. None are enabled in v0.1.
5. **Source/build/deployment pipeline.** Dependencies, CI credentials, artifacts, hosting configuration, and logs can affect confidentiality and integrity. The deployment design is open.

## Threat review

| Threat scenario | Likely impact | Design control | Evidence required before release |
|---|---|---|---|
| Malicious website sends requests to a local FastAPI/Ollama endpoint (DNS rebinding, cross-origin request, or local network probing) | Unauthorized inference use, local service exposure, or access to local resources | Bind only to intended interfaces; validate `Origin`/host and request authenticity; use restrictive CORS; avoid trusting browser CORS as the sole control; do not expose broad local filesystem or shell tools | Malicious-origin tests from multiple browsers, network binding inspection, and confirmation that unauthenticated local calls fail |
| Route tampering or local failure causes a prompt to reach a hosted model | Confidentiality breach and unexpected cost | Enforce route policy server-side; bind each request lifecycle to one route; require a separate explicit user route change before hosted dispatch | Automated tests proving offline and local-failure paths generate zero hosted calls |
| XSS or unsafe rendering of model output | Script execution, session theft, misleading UI | Treat model output as untrusted; render escaped text or vetted safe markup; use CSP and secure headers where applicable; avoid unsafe HTML insertion | Hostile HTML/Markdown rendering tests and production-header inspection |
| Session fixation, guessing, or cross-session identifier access | Conversation disclosure or unauthorized use | Generate high-entropy session identifiers; bind context to authorization; avoid placing sensitive identifiers in URLs/logs; reject cross-session access | API authorization tests for guessed, expired, reset, and substituted session identifiers |
| Prompt injection or deceptive text influences future tools | Unsafe or unauthorized external action | No action tools in v0.1; future tool calls must be allow-listed and separately authorized; retrieved text cannot grant permissions | Confirm no tool/action endpoints are exposed in v0.1; later adversarial tests around tool boundaries |
| Credential leakage through browser assets, exceptions, telemetry, or Git | Provider account abuse, cost, or data access | Server-side secrets only; redact errors; content-free telemetry; secret scanning and least-privilege CI credentials | Built-asset inspection, secret scan, and log/error-path tests |
| Oversized prompts, concurrency, or request flooding | Resource exhaustion, degraded service, or cost spikes | Enforce body/token/concurrency/time limits and per-session controls; set operational alerting and budget controls before paid production use | Load/limit tests and documented operational thresholds for selected hardware/provider |
| Compromised dependency, package lifecycle script, or build credential | Malicious code, data theft, altered release | Pin through lockfiles, review updates, scan dependencies, minimize CI permissions, protect release credentials | Reproducible build/dependency review and pipeline access review |
| Logs, crash reports, or browser storage retain private conversation text | Privacy exposure after reset or restart | Exclude prompt/response from normal logs and analytics; avoid app-side durable content storage; define crash-report behavior | Storage inspection, log sampling with synthetic markers, and reset/restart tests |
| Provider/network outage is presented as a completed answer, or a retry crosses routes | Misleading output or unapproved disclosure | Normalize failure states; surface incomplete/unknown status; retries remain on the original route unless the user explicitly changes mode | Contract tests for timeout, cancellation, partial response, disconnect, and retry |

## Priority and residual risk

The highest-priority architecture risks are local endpoint exposure, silent hosted-route fallback, and session/context leakage. They directly affect the privacy promises and need explicit tests before a real-user release. XSS, credential handling, logging, and dependency integrity are standard implementation gates. Future integrations and agents remain outside v0.1 and require a new threat review before any capability is enabled.

Residual risks remain because local runtime, browser support, authentication model, deployment topology, provider, and CI pipeline have not been selected or tested. Provider-side retention and operating-system/network records are outside the app’s direct control. No claim of security validation or complete online/offline safety is made by this architecture review.

## Security gates

Before implementation is exposed beyond local synthetic testing, require: (1) selected deployment and session/authentication design; (2) local API origin/loopback threat tests; (3) verified server-side route enforcement with no silent fallback; (4) safe rendering and response-header review; (5) content-free logging and reset/storage checks; (6) request-size, timeout, and concurrency limits; (7) dependency and secret checks; and (8) resolution of critical/high findings. Before any connector or agent is implemented, add a capability-specific review for token scopes, untrusted data, delegated authorization, action confirmation, revocation, and duplicate/partial failures.

## Related architecture records

- [`SECURITY.md`](SECURITY.md) — product security baseline and initial threat list
- [`AUTHORIZATION_MODEL.md`](AUTHORIZATION_MODEL.md) — deny-by-default access rules
- [`REQUEST_ROUTING.md`](REQUEST_ROUTING.md) — online/offline routing guarantees
- [`CONFIGURATION_SECRETS.md`](CONFIGURATION_SECRETS.md) — credential boundaries
- [`PHASE2_PRIVACY_REVIEW.md`](PHASE2_PRIVACY_REVIEW.md) — privacy impacts and data handling
- [`TOOL_EXECUTION_APPROVAL.md`](TOOL_EXECUTION_APPROVAL.md) — future action confirmation and agent safeguards
