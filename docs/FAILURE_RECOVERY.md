# v0.1 Failure and Recovery Behavior

## Scope

Draft behavior for the desktop or web text conversation. v0.1 has no persistent memory, external integrations, or consequential actions. Provider cancellation and retention behavior are provider-dependent and must be verified after selection.

## Architecture review

Architecture-level review of race conditions, ambiguous dispatch, local-runtime failures, and partial-stream recovery is recorded in [`PHASE2_FAILURE_RECOVERY_REVIEW.md`](PHASE2_FAILURE_RECOVERY_REVIEW.md).

Current local Ollama and API failure mappings, retry limits, privacy-safe recovery guidance, and cancellation evidence are recorded in [`PHASE5_FAILURE_RECOVERY_REVIEW.md`](PHASE5_FAILURE_RECOVERY_REVIEW.md). Browser/API cancellation closes the synthetic upstream request, while actual Ollama computation-stop behavior and restart during inference remain unverified.

Repository, developer setup, dependency, CI, Git operation, and tracker failure/recovery guidance for Phase 3 is recorded in [`PHASE3_FAILURE_RECOVERY_REVIEW.md`](PHASE3_FAILURE_RECOVERY_REVIEW.md).

## Request lifecycle

| State                     | Expected interface behavior                                                                                                             | Recovery                                                                                |
| ------------------------- | --------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------- |
| Ready                     | Accept a text prompt and indicate where the response will appear.                                                                       | User may submit a request.                                                              |
| Sending or responding     | Show that work is in progress and keep controls available where practical.                                                              | User may cancel. Do not imply a completed answer until a complete response is received. |
| Completed                 | Show the response and return to a ready state.                                                                                          | User may continue in the same active conversation or reset it.                          |
| Network or provider error | Show a plain-language error and indicate that no successful answer was received. Do not expose credentials or raw provider diagnostics. | Offer retry when appropriate, or allow the user to revise the request.                  |
| Timeout                   | State that the request took too long and whether the app received a complete response.                                                  | Offer an explicit retry. Do not automatically resubmit indefinitely.                    |
| Cancelled                 | Stop displaying new output, clearly mark the response as cancelled, and avoid treating partial text as a completed answer.              | User can retry or reset the conversation.                                               |
| Reset                     | Clear app-managed active conversation state and visible prior turns.                                                                    | Start a new context. Verify no old context is included in subsequent requests.          |

## Retry and cancellation rules

- A retry is a new model request and may incur additional provider usage. Do not hide this behavior if usage or billing information is available.
- Before retrying after an ambiguous network failure, explain that the earlier request may have reached the provider. v0.1 has no external side effect, but duplicate inference may still consume cost.
- Cancellation must immediately stop the client from presenting additional output. Whether the provider stops processing or billing must not be promised unless the selected API documents and verifies it.
- Do not silently retry requests in a loop. Use a bounded, explicit retry path and preserve the user's ability to edit or reset.
- If a stream fails after partial text, identify it as incomplete. Do not silently append a retry to partial output as though it were one complete response.

## Privacy and diagnostics

- Keep prompt and response text out of routine logs, telemetry, and error messages.
- Record only the minimum operational metadata needed, such as a random request identifier, timestamps, status category, and retry/cancel outcome.
- Do not include provider keys, authorization headers, or full provider error payloads in user-visible errors or logs.
- Reset clears application-managed context. It does not guarantee deletion from provider, browser, operating-system, network, or crash-report records.
- Test reset and failure paths with synthetic or non-sensitive content until provider and deployment handling is reviewed.

## Verification cases

1. Simulate a connection failure before the request is accepted and confirm the interface reports failure and offers a safe retry.
2. Simulate a timeout after request submission and confirm the user is told the outcome may be unknown before retry.
3. Simulate an error during streaming and confirm partial output is marked incomplete.
4. Cancel during generation and confirm no later content is presented as completed.
5. Reset after a multi-turn conversation and inspect the next request to confirm previous turns are absent.
6. Inspect logs and user-facing errors for prompts, responses, credentials, and raw provider diagnostics.

Implementation behavior must be checked against the selected provider's current API documentation and the release tests in `docs/ACCEPTANCE.md`.
