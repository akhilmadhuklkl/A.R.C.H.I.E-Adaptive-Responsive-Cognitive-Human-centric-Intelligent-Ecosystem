# Phase 2 Architecture Acceptance Criteria

## Purpose and status

This document turns the current architecture promises into checks that can be demonstrated during implementation and release testing. It defines evidence, while the system is still unimplemented. Passing this planning task means the checks are specified, not that A.R.C.H.I.E. has passed them.

The owner-confirmed requirement that all in-scope assistant functionality work online and offline is preserved. Exact supported features, devices, browser versions, model/runtime, and numeric performance targets need implementation evidence and, where indicated, owner review. The current v0.1 boundary remains text conversation with active-session context only, no persistent personal memory, no integrations, and no external actions.

## Acceptance matrix

| ID | Requirement | Verification method | Pass condition | Evidence and status |
|---|---|---|---|---|
| ARC-01 | Basic conversation and follow-up context work. | Scripted functional suite with fresh and multi-turn sessions. | All release-blocking cases pass; corrections in active context are reflected in follow-ups. | Case IDs and outcome report. Detailed sample proposal is in `ACCEPTANCE.md`; owner review remains pending. |
| ARC-02 | The same in-scope user goal works in online and offline modes. | Run each supported capability against an explicit route/capability matrix on declared hardware and browsers. | Every supported capability has a successful, route-appropriate result in both modes, or is visibly marked unsupported and excluded from the supported scope. No feature is claimed as parity without a passing test. | Capability matrix, environment record, test results. Local inference choice and hardware validation remain open. |
| ARC-03 | Offline mode makes no hosted or third-party calls. | Disconnect network, use instrumented fake endpoints and network capture, and exercise all supported offline flows. | Zero hosted-provider or external-service requests are emitted. Unavailable local dependencies produce an explicit error. | Network trace and route tests. |
| ARC-04 | No silent route migration occurs. | Force local failure, hosted failure, and mid-request connectivity change. | Each request stays bound to its selected route. Any hosted route change requires a new, visible user choice before prompt dispatch. | Server and network traces showing selected route and calls. |
| ARC-05 | Session isolation and reset work. | Substitute IDs, expire sessions, reset, and restart the app using synthetic marker text. | No other session’s context is returned. Reset/new session requests contain no reset marker. App does not restore prior conversation content after restart. | Redacted request traces and storage inspection. Provider-side retention is reviewed separately. |
| ARC-06 | Conversation content is not persistently stored by the app in v0.1. | Inspect browser storage, API storage, logs, analytics, crash reports, and restart behavior. | No app-managed persistent prompt/response history or memory is found. Any intentionally retained provider/OS/network records are disclosed accurately. | Storage/log inspection checklist and provider review. |
| ARC-07 | No external integration or action is reachable in v0.1. | Inspect UI, API routes, tool registry, outbound calls, and authorization configuration. | No connector, message, booking, purchase, publishing, or other external action can be invoked. | Route inventory and outbound-call test. |
| ARC-08 | Local API is protected from hostile browser origins. | Test disallowed origins, DNS-rebinding-style host changes, unauthenticated calls, and unexpected interface bindings. | Untrusted origins and unauthenticated requests cannot use the local API. Only intended interfaces are bound. | Browser/network security test report. Exact local topology remains open. |
| ARC-09 | Untrusted model output cannot execute as active markup or script. | Render hostile HTML/Markdown payloads and inspect security headers. | Payload is escaped or safely rendered. No script execution or unsafe navigation occurs. | Rendering test results and header review. |
| ARC-10 | Failures, cancellation, and partial output are reported truthfully. | Inject timeout, disconnect, cancellation, provider errors, and partial stream failure. | No failed/unknown/incomplete request is presented as completed. Retry is explicit and does not silently change route or blindly repeat uncertain external actions. | Failure injection results mapped to `FAILURE_RECOVERY.md`. |
| ARC-11 | Secrets and sensitive content are absent from browser assets and routine telemetry. | Scan source/build artifacts and inspect synthetic-marker logs and error paths. | No provider secret or prompt/response content appears in public client bundles, logs, or user-facing errors. | Scan report and log samples. |
| ARC-12 | Request and resource limits prevent unbounded work. | Test oversized bodies, concurrency, timeout, and rate limits against selected runtime/provider. | Configured limits reject or bound requests with documented safe errors. Numeric limits are set after hardware/provider baseline and cost review. | Limit/load test results and recorded configuration. |
| ARC-13 | Keyboard and assistive technology can complete core flows. | Keyboard-only and screen-reader review at supported viewport/scaling settings. | Core conversation, route selection, reset, and error recovery are operable; focus and status are announced and status is not color-only. | Accessibility checklist and defect outcomes. |
| ARC-14 | Performance and reliability are measured reproducibly. | Run a documented sample on declared hardware/browser/provider and report latency and outcomes. | Report median and p95 first-response latency and completion/recoverable-error rate. Numeric thresholds remain unselected until baseline results and owner review. | Timing, environment, and reliability report. |
| ARC-15 | Dependency and build integrity checks run. | Review lockfile changes, run available vulnerability/secret scans, and inspect CI permissions/artifacts. | No unresolved critical/high findings; CI credentials are least privilege and build outputs do not expose secrets. | Scan output and pipeline review. |

## Test record format

For each run, record the criterion ID, build identifier, date, operating system, browser, route/runtime, synthetic test case ID, expected result, observed result, pass/fail, defect reference, and reviewer. Keep prompts, responses, credentials, and personal content out of routine evidence. Attach network or storage traces only after redaction.

## Numeric targets and open decisions

`ACCEPTANCE.md` contains proposed sample sizes and draft pass thresholds for product-level checks. Treat those as proposals until the owner reviews them and implementation baselines exist. No monthly spending limit is set. Do not infer approval for paid usage from this matrix. Response-time, availability, concurrency, and rate-limit values require measurements on the selected hardware and any selected provider.

## Exit interpretation

Architecture acceptance criteria are complete as a design artifact when every in-scope requirement has a verification method and an evidence type, and unresolved numeric or environment decisions are visible. Product release acceptance requires passing applicable checks on the implementation, resolving critical/high findings, and obtaining the required owner review.

## Related documents

- [`ACCEPTANCE.md`](ACCEPTANCE.md) — product-level draft checks
- [`REQUEST_ROUTING.md`](REQUEST_ROUTING.md) — online/offline route invariants
- [`PHASE2_SECURITY_REVIEW.md`](PHASE2_SECURITY_REVIEW.md) — security threats and gates
- [`PHASE2_PRIVACY_REVIEW.md`](PHASE2_PRIVACY_REVIEW.md) — privacy impacts
- [`FAILURE_RECOVERY.md`](FAILURE_RECOVERY.md) — failure and recovery behaviors
- [`PHASE_GATES.md`](PHASE_GATES.md) — phase completion evidence
