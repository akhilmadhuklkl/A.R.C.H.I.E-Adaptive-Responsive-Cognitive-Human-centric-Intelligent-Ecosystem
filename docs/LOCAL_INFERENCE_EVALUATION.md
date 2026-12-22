# Local Inference Evaluation — A.R.C.H.I.E.

## Status

**Recommendation only.** Ollama is the first local-runtime candidate to evaluate. Neither Ollama nor a model is selected for production or connected to the API. No installer or model has been downloaded as part of this review. The response endpoint remains fail-closed with HTTP 503 until a runtime is approved and implementation/reviews are complete.

## Workstation evidence

A read-only Windows hardware inventory on 2026-12-22 reported:

- ASUS ROG Strix G713RM
- AMD Ryzen 7 6800H, 8 cores and 16 logical processors
- 16 GB system memory
- NVIDIA GeForce RTX 3060 Laptop GPU, approximately 4 GB reported dedicated memory

This is enough to justify a small-model evaluation. It does not establish expected speed, available VRAM under normal use, or acceptable response quality. Laptop power, cooling, currently available memory, context length, quantization, and other running applications can change results.

## Owner preference and suggested sequence

The owner wants to begin with a smaller model for testing and leave larger models for later. Record this as a small-model-first evaluation preference. It does not select Ollama or authorize installing software or downloading a model.

If the owner approves a local evaluation, use Ollama as the candidate runtime and start with `qwen3:1.7b`. The Ollama model listing shows a Q4_K_M download of about 1.4 GB and Apache 2.0 licensing. If even smaller is desired or performance is poor, compare `qwen3:0.6b` at about 523 MB. These are package sizes, not full runtime memory requirements. Start with short context and one request at a time. Compare the 4B and larger models only in a later evaluation stage.

Ollama provides a Windows application with NVIDIA support and serves its local API on `http://localhost:11434`. Its documentation says prompts and responses are not sent back when running locally. For a privacy-focused evaluation, disable cloud features and verify the process binds only to loopback. A model must be downloaded once while online. An already-downloaded model can then be tested offline.

Sources checked 2026-12-22:

- [Ollama Windows documentation](https://github.com/ollama/ollama/blob/main/docs/windows.mdx)
- [Ollama local FAQ](https://docs.ollama.com/faq)
- [Ollama Qwen3 1.7B model listing](https://ollama.com/library/qwen3:1.7b)
- [Ollama Qwen3 0.6B model listing](https://ollama.com/library/qwen3:0.6b)
- [Ollama Qwen3 4B model listing for later comparison](https://ollama.com/library/qwen3:4b)

## What the evaluation should measure

1. Confirm the model loads with the owner's usual apps open and does not cause excessive memory pressure or thermal throttling.
2. Run a small synthetic prompt set covering general answers, planning, and code explanation.
3. Record cold-start time, warm response time, tokens per second, peak memory use, and failure behavior.
4. Repeat the same test with network access disabled after the model is downloaded.
5. Confirm the API integration can call only the loopback endpoint, times out safely, and does not silently use a hosted provider.
6. Review the Qwen3 license and Ollama telemetry/cloud settings before any real personal content is used.

## Decision still needed

The owner should approve or decline **installing Ollama and downloading the Qwen3 1.7B evaluation model**. This would be a local evaluation only, with no paid provider and no real personal content. If approved, implementation should keep the runtime disabled from A.R.C.H.I.E. until synthetic-data evaluation and privacy/security/recovery checks pass.

If the owner prefers not to install yet, the API can remain safely unavailable for inference. The database and remote rate-limiting tasks remain deferred outside the currently confirmed no-persistence, loopback-only v0.1 boundary.
