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

## Workstation verification update on 2026-12-23

The user-level Ollama server configuration was found with `disable_ollama_cloud: true`, and an earlier server start was recorded as logging `Ollama cloud disabled: true`. A later read of the default-port server log showed a startup with cloud disabled set to false. The current default-port application-managed runtime was not started or changed, so its active cloud setting remains unresolved. For the isolated cancellation check, a temporary Ollama 0.40.25 CLI server on loopback port 11445 was explicitly started with `OLLAMA_NO_CLOUD=1`; its own startup log confirmed cloud disabled. The installed manifest path identifies `registry.ollama.ai/library/qwen3:0.6b`. All six local manifest/config/layer blobs exist, match their declared sizes, and match their SHA-256 digests. The local manifest's `7df6b6e09427` layer identifier prefix matches the current [official Ollama Qwen3 0.6B library listing](https://ollama.com/library/qwen3:0.6b), which also identifies the 523 MB Q4_K_M tag and Apache 2.0 license. This is a useful upstream identity cross-check, while the public listing exposes only a shortened identifier and does not establish how or when the original files were downloaded. The model directory and blob ACLs were inspected. The Ollama executable signature was valid. Ollama's current documentation says Windows and macOS clients automatically download updates and apply them after the user chooses “Restart to update.” It documents `%LOCALAPPDATA%\Ollama` logs and downloaded updates, `%HOMEPATH%\.ollama` for models and configuration, and `ollama rm <model>` for removing a model. No model update, backup, or deletion was performed. No Windows scheduled task with a recognizable Windows Backup, File History, OneDrive, Dropbox, or Google Drive name was found. A Windows Backup status query was denied because the shell was not elevated. This limited check does not rule out third-party, enterprise, or externally managed backups. Windows-host checks found an automatically managed `D:\pagefile.sys` allocated at 21,504 MB, with 1,277 MB current and 2,709 MB peak usage. `CrashDumpEnabled=3` means small memory dump according to Microsoft. Microsoft documentation says small dumps contain limited debugging information, while full-memory dumps can include user-mode application memory. Windows Defender service, antivirus, and real-time protection were reported enabled, with tamper protection enabled. These settings do not provide an A.R.C.H.I.E.-specific retention or exclusion guarantee.

A CPU-forced local synthetic inference request completed successfully. With the Qwen model loaded in Ollama, a client abort reached the API cancellation handler and produced HTTP 499, followed by a successful HTTP 200 response in the same conversation. This verified API cancellation and recovery, but did not yet show whether Ollama stopped active computation.

In a later Administrator PowerShell retry, two enabled outbound rules scoped to the API and Ollama were created, but the Python probe still connected to `1.1.1.1:443`. The test stopped before local inference and removed both rules. This confirms the rule setup did not isolate egress. Wi-Fi stayed connected, and the offline check remains incomplete.

A narrower rule for the exact API Python executable, `1.1.1.1`, TCP, and port 443 also failed to block the probe despite PowerShell reporting the expected enabled Block filters. The test removed the rule and reported zero temporary rules remaining. No local inference was attempted. A read-only Windows Filtering Platform filter inventory is the next diagnostic; the offline check remains incomplete.

The read-only inventory later returned 142 filters for each executable query after cleanup. It included Codex-owned outbound and loopback filters associated with a user identifier, but the elevated test account has not been matched to that identifier. This post-cleanup inventory does not determine why the probe succeeded. Offline operation remains unverified.

The elevated test shell SID ends in `1001`, while the Codex-owned filters shown in the inventory target SID suffix `1003`. They therefore do not explain the egress result. The next diagnostic will capture the targeted WFP filters while the temporary rule is active. Offline operation remains unverified.

That live capture confirmed the exact application/address/protocol/port block filter was present at outbound connect authorization, yet Python still reached the external endpoint. The test removed the temporary rule and did not run local inference. The Windows Security WFP connection audit record is needed to determine the action/filter runtime ID seen for the probe. Offline operation remains unverified.

The read-only audit query found Filtering Platform Connection set to No Auditing and no matching Security events. The setting remains unchanged. A temporary success-auditing interval would collect connection metadata beyond the test process while active and needs explicit approval. Offline operation remains unverified.

During the approved brief success-auditing test, Windows recorded a permitted connection to `1.1.1.1:443` from the Python 3.15 base executable. The firewall rule targeted the project virtual-environment executable, whose `sys._base_executable` points to that base interpreter. This is the likely rule-path mismatch. The temporary rule was removed, auditing was restored to No Auditing, and the single connection audit entry remains in the Windows Security log. Verify an exact base-interpreter rule before local inference under egress isolation.

A subsequent temporary rule targeting the base Python executable blocked the same synthetic destination when invoked through the virtual environment. Cleanup reported zero rules remaining. This confirms the executable-path mismatch for one destination. It does not establish general offline operation; broad external-range isolation plus successful loopback local inference remains the next gate.

The latest synthetic check added temporary outbound rules for all non-loopback IPv4 and IPv6 ranges to the WFP-reported base Python executable, Ollama server, and `llama-server.exe`. WFP confirmed each block filter, the external Python probe received `PermissionError`, Ollama and API loopback health passed, and the local API returned HTTP 200 with non-empty `qwen3:0.6b` output. All temporary rules were removed. The Wi-Fi adapter remained enabled, and this single local-chat flow does not establish whole-machine offline operation or full product parity.

On 2026-12-23, a temporary Ollama 0.40.25 CLI server was launched on `127.0.0.1:11445` with the existing local model store and `OLLAMA_NO_CLOUD=1`. Its startup log confirmed cloud-disabled mode. After a synthetic warm-up completed and `/api/ps` confirmed the model was loaded, a longer synthetic `/api/chat` request remained active for 45 seconds before its client socket was cancelled. The Ollama server log recorded `cancel task` and `stop processing`. Runner CPU time advanced by 0.016 seconds in the first samples after cancellation, then stayed unchanged for the following samples. The model remained loaded, as expected with a five-minute keep-alive. The temporary server was stopped and its listener was confirmed closed. This supports prompt cancellation of the tested Ollama 0.40.25 computation path after the request disconnect. It is one run on one runtime/backend setup and does not guarantee identical behavior across versions or hardware. The test did not use the default-port application-managed Ollama instance.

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
