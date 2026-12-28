# Local Model Data Handling

## Scope and status

This record describes the current synthetic-only local inference path for the Phase 5 API foundation. P05-17 is complete as a documented data-flow and retention baseline. It does not approve real personal-content use. P05-18, the offline verification, model/runtime review, and the applicable security and privacy checks remain prerequisites before that use.

The selected evaluation baseline is Ollama with `qwen3:0.6b`. A.R.C.H.I.E. inference is disabled by default. When enabled, the API accepts only an HTTP loopback Ollama origin and now rejects explicit Ollama cloud model tags. The API continues to refuse hosted routing and has no automatic hosted fallback.

## Data flow

1. A local browser sends a prompt to the loopback FastAPI service over HTTP. The current browser client is not implemented.
2. FastAPI validates the request and, for an active conversation, assembles bounded user/assistant history in process memory. Conversations are session-bound, expire, and can be reset. No prompt or response is written to the A.R.C.H.I.E. database because personal-content tables do not exist in this scope.
3. The response service sends the system instruction, bounded conversation context, and current prompt to the configured Ollama loopback endpoint. It uses a fixed context size, output cap, timeout, and temperature. The API does not intentionally send request content to a hosted inference provider.
4. Ollama loads local model weights and performs inference. Its response returns to FastAPI and then to the local client. The API returns optional provider-reported token and duration metadata with the response.

## Data categories and retention

| Data                                    | Current handling                                                                                                             | Retention and limits                                                                                                                                                                                                |
| --------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Prompt and conversation context         | Held in A.R.C.H.I.E. process memory and sent to the configured local Ollama endpoint when inference is enabled.              | Active conversation is bounded and expires or can be reset. Restart clears process-local state. Host memory, swap/pagefile, crash dumps, security software, and external diagnostics are outside the API guarantee. |
| Model response                          | Held transiently by the API and returned to the client. It may be retained in the active in-memory conversation for context. | No application database or transcript log is used. Reset/restart clears the application-managed context only.                                                                                                       |
| Operational API metadata                | The explicit API logger uses an allowlist for route, method, status, duration, timestamp, event, and request ID.             | Does not include prompt, response, authorization header, or provider payload. Host-level and runtime logs are not covered by the application logger guarantee.                                                      |
| Runtime counters                        | Valid token counts and model duration may be returned to the caller as response metadata.                                    | Not persisted or logged by A.R.C.H.I.E. They are not billing estimates or a complete device performance measure.                                                                                                    |
| Model weights and runtime configuration | Stored and managed by the local Ollama installation, outside the repository.                                                 | These remain on disk until removed by the operator. Verify local file permissions, downloads, backups, and deletion separately. Never commit weights or runtime state.                                              |
| Runtime model memory/cache              | The Ollama process may keep a model loaded after an answer. Ollama documents a default five-minute keep-alive.               | This is runtime-managed and is separate from A.R.C.H.I.E. conversation persistence. Cache behavior can depend on platform/runtime settings and must be checked for the installed version.                           |

## Local-only controls and remaining verification

- Keep `ARCHIE_INFERENCE_ENABLED=false` until a local runtime and model have been deliberately configured.
- Use a loopback-only `ARCHIE_OLLAMA_BASE_URL`. The application validates the base URL and model tag. Explicit tags containing `:cloud` or ending in `-cloud` are rejected by the API.
- Disable Ollama cloud features in the Ollama server process before any future personal-content test. Current Ollama documentation describes `OLLAMA_NO_CLOUD=1` or `disable_ollama_cloud: true` in the server configuration, followed by restarting the server. Confirm the server log says cloud is disabled. The API cannot set or independently verify the configuration of an Ollama process managed outside the application.
- Confirm the requested model is present locally and is the intended model. Do not infer offline operation merely from a loopback API URL.
- Keep synthetic content as the only test input until P05-18 and network-disabled verification are complete. Network-disabled operation and online/offline feature parity are not verified.
- Do not treat the vendor's local-privacy statement as independent security evidence. Review Ollama and model terms at the time of use. The local-only claim here describes the intended configured data route, not host-level isolation.

## Bounded synthetic verification summary

A process-scoped test passed one synthetic local-inference request while external egress was blocked for the tested application processes and local loopback remained available. Wi-Fi stayed connected, so this does not establish whole-device disconnection or product-wide offline parity. Temporary test rules were removed. Current host protection and recovery status is not verified in this public record. No system settings were changed, and no personal content was used.

## Review triggers

Revisit this record before real personal data, hosted inference, model changes, persistent storage, browser-side caching, remote access, or new logging/telemetry is introduced. Recheck Ollama's current cloud, keep-alive, logging, cache, and model-storage behavior when the runtime version changes.

## References

- [Ollama FAQ](https://docs.ollama.com/faq), including update behavior, cloud disabling, loopback binding, model storage, and model keep-alive.
- [Ollama Windows documentation](https://docs.ollama.com/windows), including model directories and runtime logs.
- [Ollama CLI reference](https://docs.ollama.com/cli), including model pull, list, remove, and stop commands.
- [Ollama Qwen3 0.6B model listing](https://ollama.com/library/qwen3:0.6b), including the current tag identifier prefix, quantization, size, and license.
- [Qwen's official Qwen3-0.6B model card](https://huggingface.co/Qwen/Qwen3-0.6B), identifying the upstream model family and license.
- [Microsoft Windows Client system failure and recovery options](https://learn.microsoft.com/en-us/windows/client-management/system-failure-recovery-options), including crash-dump types and paging-file behavior.
- [Ollama privacy policy](https://ollama.com/privacy), a vendor statement about local processing and its cloud service. This is not an independent audit.
- [`PHASE5_PRIVACY_REVIEW.md`](PHASE5_PRIVACY_REVIEW.md)
- [`PHASE5_SECURITY_REVIEW.md`](PHASE5_SECURITY_REVIEW.md)
- [`QUALITY_EVALUATION_PROTOCOL.md`](QUALITY_EVALUATION_PROTOCOL.md)
