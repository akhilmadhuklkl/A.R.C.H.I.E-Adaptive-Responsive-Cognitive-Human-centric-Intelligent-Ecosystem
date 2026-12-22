# Phase 5 Assistant Intelligence Scope and Dependency Review

## Assessment

This review was first recorded while Phase 4 still had three tracker tasks open. Those tasks are now complete within the local-only/no-personal-persistence boundary. P04-C08 remains the predecessor for P05-01. Phase 5 decisions and open questions were reviewed in P05-C02 and recorded in `DECISIONS.md`. Thirteen Phase 5 tracker tasks are complete, including the P05-06 decision to defer streaming implementation until browser and latency evidence is available. Thirteen implementation/release tasks remain open, so the full phase is not complete. Physical offline verification remains open and is required before parity claims or real personal-content use.

The local-only path now has two useful checks. An authenticated synthetic request reached the installed Qwen3 0.6B runtime through the `offline_local` route, and a new integration test completed a real HTTP exchange with a loopback-only Ollama-compatible test server. The physical network-disabled check remains open. Windows denied the attempt to disable the Wi-Fi adapter with “Access is denied,” and the adapter was confirmed still up. The local checks do not establish that the full machine is disconnected from the internet, so do not claim verified offline parity or full offline availability yet. This evidence gap does not block local-only Phase 5 work.

## Confirmed boundary and current evidence

- First client is browser-based, with later platforms considered after the desktop/web workflow is validated.
- The API remains loopback-only and single-user. No database, persistent personal memory, hosted model, external account, or remote deployment is included in this scope.
- Local inference is opt-in through the FastAPI API and Ollama. Qwen3 0.6B is the initial small development/evaluation model. It is not a production-model approval.
- The adapter makes one bounded, non-streaming loopback request, applies a timeout and output cap, refuses hosted-route selection, and does not automatically retry.
- A live authenticated `POST /api/v1/responses` request returned HTTP 200 with a synthetic prompt and Qwen3 0.6B through `offline_local`. Wi-Fi was on for this live test.
- A loopback-only integration test starts a local Ollama-compatible HTTP server and verifies that the inference service sends one bounded non-streaming request and returns its synthetic response. This test does not need or contact an internet service.
- The API suite now passes 131 tests, with Ruff and Pyright passing. Physical network-disabled operation remains unverified because Windows denied disabling the Wi-Fi adapter. Do not process real personal content or claim full online/offline feature parity based on the current evidence.

## Phase 5 task dependency review

| Task or area                                                      | Current finding                                                                                                                                    | Gate or next step                                                                                                                          |
| ----------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ |
| P05-C01 scope and dependencies                                    | Complete in this review.                                                                                                                           | No predecessor.                                                                                                                            |
| P05-C02 decisions and open questions                              | Complete.                                                                                                                                          | Recorded in `DECISIONS.md`.                                                                                                                |
| P05-C03 privacy impact review                                     | Complete.                                                                                                                                          | Recorded in `PHASE5_PRIVACY_REVIEW.md`.                                                                                                    |
| P05-C04 security and trust-boundary review                        | Complete.                                                                                                                                          | Recorded in `PHASE5_SECURITY_REVIEW.md`.                                                                                                   |
| P05-C05 measurable acceptance checks                              | Complete.                                                                                                                                          | Recorded in `PHASE5_ACCEPTANCE_CRITERIA.md`.                                                                                               |
| P05-C06 implementation notes reconciliation                       | Complete.                                                                                                                                          | `IMPLEMENTATION_NOTES.md` now matches the opt-in Ollama route, current limits, state boundaries, and release gates.                        |
| P05-C07 failure and recovery review                               | Complete.                                                                                                                                          | Recorded in `PHASE5_FAILURE_RECOVERY_REVIEW.md`.                                                                                           |
| P05-C08 completion evidence and lessons                           | Complete.                                                                                                                                          | Recorded in `PHASE5_COMPLETION_EVIDENCE.md`. Governance sequence is complete.                                                              |
| P05-01 initial model and rationale                                | The owner-approved first evaluation baseline is Qwen3 0.6B, with rationale and preliminary comparison recorded in `LOCAL_INFERENCE_EVALUATION.md`. | P04-C08 is complete. Track as complete for the initial development baseline, with production selection still open.                         |
| P05-02 model client adapter                                       | The local Ollama adapter and protected API route are implemented and tested under P04-16.                                                          | Track as complete for the current local adapter. Hosted-provider support remains out of scope.                                             |
| P05-03 provider keys                                              | No hosted provider or credential is configured.                                                                                                    | Defer until a hosted provider is selected and its data, security, and cost review is complete.                                             |
| P05-04 conversation request and response schemas                  | Complete as Pydantic contract models in `services/api/src/archie_api/schemas/conversations.py`.                                                    | P05-05 implemented session-bound ephemeral orchestration, expiry, reset, and server-owned context assembly.                                |
| P05-05 conversation orchestration                                 | Complete for process-local session-bound state. No database, streaming, cancellation, or browser UI is implemented.                                | P05-06 decision is recorded. Preserve the no-persistence boundary.                                                                         |
| P05-06 streaming                                                  | Decision complete: keep v0.1 non-streaming until browser workflow and first-visible-response latency are measured.                                 | Revisit after browser UI baseline if latency warrants streaming and cancellation/partial-output recovery can be tested end to end.         |
| P05-07 through P05-10 usage, cancellation, failures, and metadata | Timeout, basic error mapping, request ID, duration logging, and model name are present. Token usage and cancellation are not implemented.          | Reuse completed controls. Keep cancellation, precise usage, and richer metadata open until requirements are specified.                     |
| P05-11 through P05-13 prompts and context                         | No versioned system prompt or token-aware context-window manager exists.                                                                           | Define trusted instruction ownership and token-aware limits before expanding the current bounded history. Treat user content as untrusted. |
| P05-14 cost visibility                                            | Local-only inference is the current baseline.                                                                                                      | No paid route is enabled. Reopen with any hosted/paid provider proposal.                                                                   |
| P05-15/P05-16 examples and quality                                | Only preliminary single-prompt smoke observations exist.                                                                                           | Build a small representative synthetic evaluation set and define correctness/usefulness checks.                                            |
| P05-17/P05-18 data handling and pre-user-data review              | Local inference is implemented, while privacy and offline-parity evidence is incomplete for real personal content.                                 | Reopen privacy/security review and complete offline verification before real personal content is used.                                     |

## Dependencies that remain deferred

- P04-12/P04-13 infrastructure is complete with an empty local SQLite schema. Any future personal-data tables still require an approved data need, retention boundary, and privacy review.
- P04-15 is complete for the current loopback API. A distributed limiter is required before future multi-worker or remote deployment.
- Physical network-disabled verification is still needed before accepting offline parity. The current execution context received Access Denied when asking Windows to disable the Wi-Fi adapter. The loopback integration test and live local-model request verify the local route, while a true network-off run still needs to execute in an environment allowed to disconnect networking.

These boundaries do not block the next local-only Phase 5 task. They do block the specific capabilities they govern.

## Next planned work

P05-C08 closes the Phase 5 governance sequence, not the full Assistant Intelligence phase. P05-05 is complete for the current ephemeral API boundary. P05-06's decision is recorded in `DECISIONS.md`: retain non-streaming responses until the browser interaction and local response latency can be measured, then revisit streaming together with cancellation and partial-output recovery. P05-03 remains deferred until a hosted-provider decision. Keep the initial model choice scoped to development/evaluation and do not enable hosted inference.

## Related records

- [`PHASE4_COMPLETION_EVIDENCE.md`](PHASE4_COMPLETION_EVIDENCE.md)
- [`PHASE4_ACCEPTANCE_CRITERIA.md`](PHASE4_ACCEPTANCE_CRITERIA.md)
- [`LOCAL_INFERENCE_EVALUATION.md`](LOCAL_INFERENCE_EVALUATION.md)
- [`INFERENCE_PROVIDER_ABSTRACTION.md`](INFERENCE_PROVIDER_ABSTRACTION.md)
- [`PROGRESS.md`](PROGRESS.md)
