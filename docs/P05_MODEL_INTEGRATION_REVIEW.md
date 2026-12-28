# P05-18 Model Integration Review Before Personal Data

## Review decision

**Review complete, with a NO-GO for real personal-content use.** Synthetic local development and evaluation may continue. This review does not approve connecting personal accounts, processing real prompts/responses, or claiming offline parity.

The current integration is a bounded, opt-in local development path. It is not yet independently verified as an offline-only or host-isolated service. The review found no evidence of intentional hosted fallback in A.R.C.H.I.E., and it also found open controls that must be verified before personal data is considered.

## Evidence reviewed

- [`LOCAL_MODEL_DATA_HANDLING.md`](LOCAL_MODEL_DATA_HANDLING.md)
- [`PHASE5_PRIVACY_REVIEW.md`](PHASE5_PRIVACY_REVIEW.md)
- [`PHASE5_SECURITY_REVIEW.md`](PHASE5_SECURITY_REVIEW.md)
- [`AUTHORIZATION_MODEL.md`](AUTHORIZATION_MODEL.md)
- [`REQUEST_ROUTING.md`](REQUEST_ROUTING.md)
- [`QUALITY_EVALUATION_PROTOCOL.md`](QUALITY_EVALUATION_PROTOCOL.md)
- `services/api/src/archie_api/config.py`
- `services/api/src/archie_api/services/responses.py`
- `services/api/src/archie_api/safe_logging.py`
- `services/api/src/archie_api/conversations.py`
- API configuration, response, logging, and conversation tests

## Review findings

| Area                          | Finding                                                                                                                                                                                                                              | Decision                                                                                                                                                  |
| ----------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Inference opt-in              | Inference defaults to disabled and the API calls the explicitly configured Ollama loopback origin only when enabled.                                                                                                                 | Pass for the current local development boundary.                                                                                                          |
| Hosted routing                | The service refuses `online_hosted_selected`; it does not automatically fall back to a hosted provider. Explicit Ollama cloud model tags are now rejected by settings validation.                                                    | Pass for these application checks. This does not control an externally managed runtime.                                                                   |
| Ollama cloud mode             | A.R.C.H.I.E. cannot inspect or change the cloud setting of a separately managed Ollama process. Its current cloud-mode state was not verified for this review.                                                                       | Open blocker before any personal-content test. Disable cloud features, restart Ollama, and verify the runtime log.                                        |
| Network isolation | One synthetic local API chat passed during a process-scoped external-egress block while loopback remained available. | Limited result for that test only. Wi-Fi stayed connected, so whole-device offline operation and product-wide parity remain unverified. |
| API authorization and binding | API host and Ollama origin configuration are restricted to loopback, and response routes require a process-local bearer session. Other processes running as the same operating-system user remain within the local trust boundary.   | Pass within documented single-user local scope. Re-review for remote access.                                                                              |
| Prompt and response retention | Application conversation history is bounded in process memory and expires or resets. No prompt/response database tables exist.                                                                                                       | Pass for the current ephemeral application state only. Host memory, pagefile/swap, crash diagnostics, and runtime-level state are outside this guarantee. |
| Logging and telemetry         | The explicit A.R.C.H.I.E. logger allowlists route and operational metadata and excludes prompt/response content.                                                                                                                     | Pass for the application logger. Host, runtime, endpoint-protection, and crash logs are not independently audited.                                        |
| Model files                   | Qwen3 0.6B is the small evaluation baseline. File integrity, local file access, backups, model updates, and deletion behavior were not independently verified here.                                                                  | Open before personal-content use or broader distribution.                                                                                                 |
| Quality and safety            | The limited synthetic evaluation passed twice at 71/72 points, 11/12 fully correct, and zero observed critical failures. SYN-03 remains partial. The output guard only covers the observed direct first-person action-claim pattern. | Limited synthetic screening pass only. No broad quality, injection-resistance, or safety claim.                                                           |

## Conditions before personal-content use

1. Set `OLLAMA_NO_CLOUD=1` or `disable_ollama_cloud: true` for the actual Ollama server process, restart it, and verify its log reports cloud disabled. Follow the current [Ollama FAQ](https://docs.ollama.com/faq). A.R.C.H.I.E. does not set or verify this external runtime control.
2. Confirm the selected model is installed locally and that the intended local tag is active. Keep hosted route selection unavailable.
3. Complete a network-disabled local inference check in an environment that can block external networking without interrupting the user’s active session. Record the exact tested capability and do not generalize beyond it.
4. Review the model’s applicable license and verify model-file origin, integrity, permissions, update, backup, and deletion handling.
5. Recheck OS/runtime logs, crash and paging behavior, and any enabled cache settings for the installed runtime version.
6. Revisit the privacy and security review if client-side storage, remote access, hosted inference, persistent application storage, integrations, or tool actions are added.

Ollama’s [privacy policy](https://ollama.com/privacy) and [FAQ](https://docs.ollama.com/faq) are vendor statements. They are not independent verification of this workstation’s configuration or behavior.

## Subsequent synthetic verification summary

Later synthetic checks confirmed a bounded local-chat path with process-scoped external-egress blocks and loopback inference. Temporary test rules were removed. Wi-Fi remained connected, and the checks do not establish whole-device disconnection or product-wide offline parity. One isolated request-cancellation test supports prompt stop behavior for that tested runtime setup. Current host protection, model-copy handling, provider configuration, and recovery evidence remain separate gates. No personal content was used.

## Status

P05-18 is complete as a review task, with the NO-GO conditions above. The process-scoped local-chat offline check and one loaded-model cancellation test are evidenced. P05-08 browser/API cancellation handling and P05-03 local-only credential scope are complete. Source provenance, backup scope, active cloud mode, full-machine disconnection, and product-wide offline parity remain open or unverified.
