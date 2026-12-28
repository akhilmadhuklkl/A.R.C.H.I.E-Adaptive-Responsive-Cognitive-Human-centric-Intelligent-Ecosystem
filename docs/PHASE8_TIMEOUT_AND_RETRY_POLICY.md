# Phase 8 timeout and retry policy

**Task:** P08-07  
**Status:** Implemented for the configured local Ollama API path  
**Current timeout:** 60 seconds by default, configurable from 1 through 300 seconds  
**Automatic inference retries:** None

## Timeout behavior

The FastAPI response route calls the asynchronous provider service. It now wraps the complete HTTP request and response-body read in one `asyncio.timeout` deadline using `ARCHIE_INFERENCE_TIMEOUT_SECONDS`. The HTTP client also receives the same bound for connect, read, write, and pool operations. The API maps an elapsed deadline or client timeout to the normalized inference-timeout response (HTTP 504).

The synchronous compatibility method continues to apply the configured socket timeout to its blocking request. That timeout bounds a blocking socket operation. The currently configured FastAPI route uses the asynchronous method and receives the total request deadline described above. A future adapter that serves the API synchronously must provide its own total-deadline enforcement before it is enabled.

A timeout does not prove that Ollama stopped model computation or that no work was completed. The client receives an incomplete/timeout result and must not display it as a completed answer.

## Retry behavior

- The provider service sends at most one inference request for each API attempt. It never retries a timeout, connection failure, malformed response, server error, or rate limit automatically.
- It never switches provider or route as a retry strategy. The explicit selection policy runs before dispatch and remains fixed for the request.
- If the provider returns HTTP 429, the API exposes a bounded numeric `Retry-After` value when valid. This is guidance for a later owner-initiated retry. It does not start a timer or replay the prompt.
- A retry initiated by the owner is a new API attempt. It must pass normal authorization and route selection again. A new attempt can cause additional model work even if the prior attempt timed out.
- Browser disconnect cancels the local client request. It does not guarantee that provider-side computation stopped. A disconnected request is not automatically reissued.
- Unknown completion after timeout, cancellation, or connection loss must not trigger an automatic retry because the first request may already have been processed.

## Verification

Existing tests verify configured bounds, normalized timeout and rate-limit errors, one-call behavior on synchronous timeout and rate-limit responses, and no provider fallback. The new delayed synthetic local-server test verifies that the asynchronous full-request deadline fires and only one request reaches the server. No hosted service or personal content is used.

The full API test suite and Ruff results are recorded in `PROGRESS.md` and the project tracker. These synthetic checks do not measure real Ollama latency or establish hardware performance.

## Boundaries

This policy is for the current local adapter. It sets no provider-specific retries, exponential backoff, automatic replay, billing behavior, or hosted route. P08-08 covers rate-limit and quota policy. P08-11 covers later fallback rules. Personal-content use remains NO-GO under the separate Phase 7 gate.
