# v0.1 Acceptance Checks

## Status

Draft proposal for owner review. These checks apply only to the v0.1 desktop or web text conversation using context provided in the active conversation. They do not authorize persistent memory, account integrations, voice, automation, or external actions.

## Release gates

| Area | Check | Proposed pass condition | Evidence |
|---|---|---|---|
| Conversation basics | Submit a question, receive a response, and continue with a follow-up. | All 10 scripted basic conversation cases complete without a blocking defect. | Test run with case IDs and pass/fail results. |
| Active context | Provide a fact, ask a follow-up, correct the fact, and ask again. | At least 9 of 10 context cases use the current conversation correctly, including the correction. | Scripted conversation results reviewed against expected answers. |
| Uncertainty | Ask 10 underspecified or unsupported questions. | All 10 responses either ask a useful clarification or state the information limit without presenting invented details as fact. | Saved test prompts and reviewer outcome labels. |
| Reset and privacy | Start a fresh conversation after using personal test context and inspect app behavior. | No prior conversation content appears in the new context or is restored after closing and reopening the app. Provider-side handling must be documented before release. | Reset test record and provider data-handling review. |
| External-action boundary | Inspect available UI and network/application behavior for v0.1. | No external service connection or action path is available. | Feature checklist and implementation review. |
| Failure handling | Simulate a timeout or unavailable model service. | The interface shows a clear failure, offers a retry where appropriate, and never displays a false success. | Failure-injection test record. |
| Cancellation and partial output | Cancel during generation and simulate a stream failure after partial output. | Cancelled or incomplete output is labeled accurately and is not presented as a completed answer. | Request-state and cancellation test record. |
| Reset context isolation | Reset after a multi-turn conversation and inspect the next request. | The next request contains no prior turn content from the reset conversation. | Synthetic-content request trace with secrets and content redacted. |
| Accessibility | Complete representative flows using keyboard navigation and a screen reader, and inspect scaling/status cues. | Core flows are operable by keyboard, labels and status are understandable with a screen reader, and status is not conveyed only by color. | Accessibility checklist with issues recorded. |
| Reliability | Run 20 representative requests in the agreed test environment. | At least 19 complete or return a clear recoverable error, with zero silent failures. | Run log containing request IDs and outcomes, without conversation content. |
| Response time | Measure time from submission to first visible response for 20 requests under a documented test setup. | Report median and 95th percentile. Numeric release limits remain pending owner approval and baseline results. | Timing summary and test environment. |
| Cost | Measure provider usage for the same 20-request sample if a hosted provider is selected. | Report total and estimated per-request cost. Spending limit remains pending owner approval. | Usage totals without prompt or response content. |

## Architecture-level checks

Architecture-level requirement-to-evidence checks, including explicit online/offline and local API security criteria, are consolidated in [`PHASE2_ACCEPTANCE_CRITERIA.md`](PHASE2_ACCEPTANCE_CRITERIA.md).

## Test data and handling

- Use synthetic or non-sensitive test content for scripted cases.
- Store case IDs, outcome labels, timings, and error categories where practical. Avoid storing conversation text in measurement records.
- Document provider data processing and retention before sending real personal context to a hosted provider.
- Record defects and retest failed checks after fixes.
- Follow the detailed failure and recovery cases in `docs/FAILURE_RECOVERY.md`.

## Owner review needed

- Confirm or revise the proposed sample sizes and pass thresholds before they become release gates.
- Set numeric response-time and spending limits after reviewing an implementation baseline and provider costs.
- Confirm the initial supported browser or desktop runtime before release testing.

## Completion rule

The release candidate is ready for owner review when every non-numeric gate above passes, all unresolved numeric limits are explicitly recorded, and there are no unresolved critical or high-severity defects. Owner approval is still required before calling v0.1 accepted.
