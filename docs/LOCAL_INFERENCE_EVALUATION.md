# Local Inference Evaluation — A.R.C.H.I.E.

## Status

**Preliminary local smoke evaluation completed.** Ollama 0.40.25 was previously installed and Qwen3 0.6B and 1.7B were tested with synthetic prompts. The owner chose to keep only the recommended Qwen3 0.6B model installed. A bounded, opt-in adapter has since been added to the API. A live authenticated API request returned HTTP 200 with Qwen3 0.6B and synthetic input. Qwen3 1.7B was removed and can be downloaded again later. Neither model is selected for production.

The version evidence has since been reconciled in [`PHASE8_SUPPORTED_PROVIDER_VERSIONS.md`](PHASE8_SUPPORTED_PROVIDER_VERSIONS.md). A later startup log observed Ollama 0.40.26, but a fresh inference test against that version is not recorded. No formal runtime compatibility range is claimed.

## Workstation evidence

A read-only Windows hardware inventory on 2026-12-22 reported:

- ASUS ROG Strix G713RM
- AMD Ryzen 7 6800H, 8 cores and 16 logical processors
- 16 GB system memory
- NVIDIA GeForce RTX 3060 Laptop GPU, approximately 4 GB reported dedicated memory

This is enough to justify a small-model evaluation. It does not establish expected speed, available VRAM under normal use, or acceptable response quality. Laptop power, cooling, currently available memory, context length, quantization, and other running applications can change results.

## Owner preference and suggested sequence

The owner wants to begin with a smaller model for testing and leave larger models for later. Ollama was already installed and used for synthetic local smoke tests. Qwen3 0.6B is retained as the evaluation baseline. This evaluation does not select a production runtime or model and does not connect inference to the A.R.C.H.I.E. API.

Following the owner’s small-model-first preference, the recommended first test candidate is `qwen3:0.6b`, with a Q4_K_M download of about 523 MB and Apache 2.0 licensing. `qwen3:1.7b` at about 1.4 GB is the next comparison. These are package sizes, not full runtime memory requirements. Start with short context and one request at a time. Compare 4B and larger models only in a later evaluation stage.

Ollama provides a Windows application with NVIDIA support and serves its local API on `http://localhost:11434`. Its documentation says prompts and responses are not sent back when running locally. For a privacy-focused evaluation, disable cloud features and verify the process binds only to loopback. A model must be downloaded once while online. An already-downloaded model can then be tested offline.

Sources checked 2026-12-22:

- [Ollama Windows documentation](https://github.com/ollama/ollama/blob/main/docs/windows.mdx)
- [Ollama local FAQ](https://docs.ollama.com/faq)
- [Ollama Qwen3 1.7B model listing](https://ollama.com/library/qwen3:1.7b)
- [Ollama Qwen3 0.6B model listing](https://ollama.com/library/qwen3:0.6b)
- [Ollama Qwen3 4B model listing for later comparison](https://ollama.com/library/qwen3:4b)

## Preliminary synthetic smoke results

Both models answered a simple, non-personal task-versus-project prompt locally with thinking disabled and a 2,048-token context limit. They were run on the same machine and reported 100% GPU placement by `ollama ps`.

| Model      | Download size |          One-prompt elapsed time |                       Generation rate | Result                                                                                                                                     |
| ---------- | ------------: | -------------------------------: | ------------------------------------: | ------------------------------------------------------------------------------------------------------------------------------------------ |
| Qwen3 0.6B |  About 523 MB |                     3.25 seconds |            About 164.54 tokens/second | Completed a concise, relevant one-sentence answer.                                                                                         |
| Qwen3 1.7B |  About 1.4 GB | 9.87 seconds on a later warm run | About 42.92 tokens/second on that run | Completed a concise, relevant one-sentence answer. An earlier run took 42.08 seconds, so startup/runtime variation needs more measurement. |

These are single-prompt smoke observations. They do not establish broad quality, sustained speed, offline behavior with network disabled, heat/power impact, or production readiness. The 0.6B result makes it the better first evaluation baseline for the requested small-model-first approach. The 1.7B model was removed after the initial comparison to save disk space. It remains a possible later comparison and can be downloaded again if 0.6B answer quality proves insufficient.

## What the evaluation should measure

1. Confirm the model loads with the owner's usual apps open and does not cause excessive memory pressure or thermal throttling.
2. Run a small synthetic prompt set covering general answers, planning, and code explanation.
3. Record cold-start time, warm response time, tokens per second, peak memory use, and failure behavior.
4. Repeat the same test with network access disabled after the model is downloaded.
5. Confirm the API integration can call only the loopback endpoint, returns a live synthetic answer, times out safely, and does not silently use a hosted provider. The live synthetic API request passed. Verify network-disabled operation separately before making offline-parity claims.
6. Review the Qwen3 license and Ollama telemetry/cloud settings before any real personal content is used.

## Decision still needed

The recommended next evaluation step is a broader synthetic prompt set, a repeatable cold/warm timing run, and an offline test with network access disabled. The authenticated API adapter now supports synthetic local requests with Qwen3 0.6B. Network-disabled verification cannot run in this Codex session because disabling Wi-Fi disconnects the session. Use a dedicated local session or an offline test harness before claiming offline parity. No personal content has been used, and no paid provider was involved. Database and remote rate-limiting tasks remain deferred outside the confirmed no-persistence, loopback-only v0.1 boundary.

## Phase 8 P08-16 review

P08-16 reviews these existing timing observations in [`PHASE8_LATENCY_AND_OPERATING_COST.md`](PHASE8_LATENCY_AND_OPERATING_COST.md). They are one-prompt smoke measurements, not a controlled latency benchmark. No current per-request monetary amount or direct electricity cost is available. A current fresh timing run could not be collected because the local Ollama service did not respond on its loopback endpoint. No hosted provider, paid call, or power measurement was used.
