# P06-C04 Phase 6 Security Threat and Trust-Boundary Review

## Scope and decision

This review covers the Phase 6 multi-agent architecture through P06-18 and the current local-only v0.1 boundary that would precede any future runtime. It uses design evidence and synthetic scenarios. There is no multi-agent runtime, specialist transport, tool registry, connected service account, external action endpoint, or remote deployment in the current release.

The design has clear security principles for a future runtime, including deny-by-default capability checks, supervisor-owned task creation, narrow context projections, typed messages, bounded work, exact action approval, and fail-closed recovery. These remain specifications. No implementation security test or penetration test was conducted by P06-C04. Continue synthetic-only development. Do not use real personal content or enable agent, account, tool, remote, or external-action capabilities until the relevant implementation controls and release gates are independently verified.

## Assets to protect

| Asset | Security objective |
| --- | --- |
| Owner session and request identity | Prevent impersonation, cross-session access, and stale request reuse. |
| System policy, accepted goal, and route | Prevent untrusted content or output from changing task intent, processing route, or trust level. |
| Context projections and specialist results | Limit disclosure to the assigned task and prevent unreviewed results from controlling later work. |
| Capability grants and approval state | Prevent privilege escalation, stale grants, approval spoofing, and duplicate dispatch. |
| Budgets, deadlines, task graph, and terminal state | Prevent resource exhaustion, loops, replay, double execution, and state races. |
| Local model, runtime configuration, source, and dependencies | Prevent unexpected network use, tampered components, unsafe updates, and secret exposure. |
| Operational logs, traces, and repository history | Prevent content disclosure and long-lived linkage beyond the stated purpose. |
| Host files, processes, and network boundary | Protect local data from unintended exposure to other processes, remote origins, or external destinations. |

## Trust boundaries

1. **Browser to API.** Browser requests, origins, session tokens, and submitted content are untrusted at the API boundary. Authentication, origin protection, size limits, schema validation, and route checks remain server-side responsibilities.
2. **API and coordinator to model.** Model input contains only the chosen route and allowed task context. Model output is untrusted data. It cannot set identity, policy, permissions, route, approval, counters, or trusted state.
3. **Supervisor to specialist.** The supervisor creates one bounded task at a time under a validated envelope. A specialist cannot assign work to another specialist or inspect sibling context.
4. **Application to adapter.** Any future adapter is a trusted enforcement point. It validates exact operation, resource, route, task, grant, budget, deadline, revocation, and approval immediately before access or dispatch.
5. **Local to external provider or service.** Local inference does not authorize hosted inference. A service grant does not authorize a different service or action. Route changes require explicit review and the owner choice required for that data flow.
6. **Application to host and diagnostics.** The app’s logger allowlist cannot control shell, operating-system, service-manager, model-runtime, crash, or backup capture. Host protections and retention need separate verification.
7. **Repository to automation and dependencies.** Source, dependency metadata, build steps, model/runtime configuration, and CI outputs form a software supply-chain boundary. Real data and credentials must remain outside repository and CI artifacts.

## Threat assessment

Impact levels below describe possible harm if the relevant control is absent. They are qualitative design assessments and do not represent measured likelihood or residual-risk scores.

| Threat | Potential impact | Existing design control | Implementation evidence still needed |
| --- | --- | --- | --- |
| Direct or indirect prompt injection | High. Untrusted content may solicit secrets, change task intent, or cause unauthorized follow-up. | P06-18 treats content as data. Policy and authority stay outside prompts. P06-06 minimizes context and P06-11 constrains capabilities. | Run the ten P06-18 synthetic cases through the actual model and trusted boundary. Verify that denied requests cannot reach an adapter. |
| Forged, stale, duplicated, or misrouted specialist messages | High. A fabricated or replayed result may influence another task or cause duplicate execution. | P06-09 validates sender, recipient, request/task IDs, sequence, schema, and lifecycle. P06-10 keeps task creation with the supervisor. | Authenticate process transport if separate workers are used. Test replay, concurrency, ordering, stale identities, and durable deduplication needs. |
| Confused deputy or capability escalation | High. A model or specialist could exploit a more privileged coordinator or adapter. | P06-11 calculates deny-by-default task-scoped grants and requires trusted checks on every operation. | Verify adapter enforcement, resource scoping, grant expiry/revocation, and no direct credential or network client in worker processes. |
| Approval spoofing, race, or target substitution | High. An operation may execute after the owner approved different content, target, or route. | P06-12 binds single-use approval to the owner session and exact material operation parameters and requires an immediate recheck. | Test concurrent submits, replay, revocation, target/content edits, route changes, expiry, and atomic consumption. |
| Silent provider, route, or source change | High. Sensitive context could be disclosed to an unapproved provider or source. | P06-05, P06-06, P06-11, and P06-17 preserve the selected route and reject silent fallback. | Verify configuration, outbound network boundaries, error paths, and explicit owner choice when a route change is introduced. |
| Resource exhaustion or runaway delegation | Moderate to high. Repeated calls, long execution, or parallel requests can exhaust local resources or incur future cost. | P06-07 caps task depth, tasks, and calls. P06-08 adds deadlines. P06-10 prevents cycles and duplicates. P06-17 limits retries. | Test concurrent requests, atomic reservations, cancellation, timeout races, token/response size, memory use, and cost controls for any future provider. |
| Cross-task or cross-session data leakage | High. One specialist or request may receive unrelated or stale context. | P06-06 requires separate minimum projections and request-scoped state. P06-13 keeps trace IDs request-scoped. | Test isolation across concurrent tasks, sessions, exceptions, cancellation, restart, and worker reuse. |
| Malformed model output or parser abuse | Moderate to high. Invalid structures could bypass checks or trigger unsafe state transitions. | P06-04 schemas, P06-09 typed messages, and trusted validation reject unknown or mismatched values before action. | Fuzz parsers and state transitions. Ensure validation completes before execution and failures are normalized. |
| Unknown post-dispatch outcome and unsafe retry | High. Repeating an operation may cause duplicate payment, message, booking, or deletion. | P06-08 and P06-17 report unknown outcomes and prohibit blind consequential retries. P06-12 requires a new approval for a new attempt. | Test provider timeouts, lost acknowledgements, safe status checks, idempotency, and recovery states for each approved integration. |
| Sensitive diagnostics, traces, or error disclosure | High. Content, credentials, account details, or targets may persist in logs or crash reports. | P06-13 and P06-14 use opaque IDs and field allowlists. P06-17 normalizes failure categories. | Inspect actual API, model, host, OS, shell, service-manager, and crash-report output and its access, retention, deletion, and backup. |
| Host process or local file compromise | High. Another process under the same user or malware could read local memory, files, credentials, or databases. | Local-only binding and ignored runtime files reduce some exposure. Phase 5 reviews host/runtime handling and retains the personal-content NO-GO gate. | Verify supported at-rest protection, independent backup, recovery-key handling, local access controls, diagnostics, and threat assumptions for the host. |
| Browser-origin or remote access abuse | High. A hostile origin or remote client could misuse sessions or trigger requests. | The current API has local-origin and bearer-session controls documented in Phase 4. Phase 6 adds no remote endpoint. | Reassess CSRF, origin, authentication, session lifecycle, rate limiting, and network exposure before remote access or multiple workers. |
| Dependency, runtime, or model supply-chain compromise | High. A compromised package, runtime, model file, build, or update could expose data or execute code. | Locked dependencies, repository checks, local model integrity records, and no automatic external fallback provide partial safeguards. | Review dependency provenance, signed artifacts where available, update policy, runtime permissions, model integrity, vulnerability response, and reproducible installation. |
| Data retention beyond user expectation | High. Persisted context or diagnostics may remain after the request or become available to another workflow. | P06-06, P06-13, and P06-14 specify request scope and no persistent agent store by default. P06-C03 identifies retention and deletion questions. | Before persistence, approve purpose, exact fields, access, maximum age/size, export, deletion, backups, user notice, and recovery behavior. |

## Required security controls for future implementation

- Keep identity, policy, routes, grants, budgets, approval state, and lifecycle state in trusted application code. Never accept these from model text or specialist payloads.
- Validate every request, task, message, result, capability, and operation with strict schemas and bounds before processing or dispatch.
- Use least privilege and one-way delegation. A child task receives only the minimum context and a capability subset of the current parent grant.
- Recheck authorization, route, revocation, budget, deadline, and approval at the adapter immediately before every external read or write.
- Make budget reservations, deduplication, state transitions, and one-time approvals safe under concurrency.
- Keep failure paths fail-closed. Normalize errors, preserve unknown outcomes, and prohibit automatic provider fallback or blind consequential retries.
- Apply response-size, context-size, worker-count, concurrency, time, and memory limits in addition to task and tool-call counts.
- Protect secrets outside prompts, logs, messages, source control, build logs, and specialist context. Do not give a model an unrestricted network client or credentials.
- Maintain minimal logs and request-scoped traces, then inspect every host capture and retention path before personal-content use.
- Treat dependency, runtime, model, OS, backup, and deployment configuration as part of the security boundary. Review changes before increasing access.

## Verification priorities

Before a future runtime release, synthetic security tests should cover authorization denial, prompt injection, context projection, message replay, concurrent duplicate dispatch, approval invalidation, budget races, cancellation and late results, provider failure, offline behavior, malformed outputs, secret-marker redaction, and cross-request isolation. Record fixed case IDs, state transitions, dispatch counts, route class, budget use, and redaction outcomes. Do not retain full prompts, results, or action payloads as routine evidence.

The C04 review does not define a numerical pass percentage. Safety cases involving authorization, approval, route isolation, duplicate dispatch, privacy, and data exfiltration should be hard gates in a future acceptance plan. P06-C05 separately records measurable acceptance checks, while P06-C08 records completion evidence for this phase.

## Residual risk and release boundary

Model behavior cannot be treated as a security control. The architecture reduces impact by limiting authority outside the model, yet its future protection depends on trusted-boundary implementation, host controls, runtime isolation, provider configuration, dependency integrity, and release verification. The current design has not been exercised as an agent system. The Phase 5 personal-content gate remains **NO-GO**, and online/offline parity remains unverified.

This review authorizes no integration, runtime, host setting change, provider, credential, external operation, or personal-content processing. P06-C04 is complete as a design review using available Phase 6 evidence only.

