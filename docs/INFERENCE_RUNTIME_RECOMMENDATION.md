# Inference Runtime Recommendation

## Recommendation

Evaluate **Ollama as the first local inference runtime** for A.R.C.H.I.E. on the current Windows desktop. FastAPI can call a local Ollama API while the browser client talks only to the A.R.C.H.I.E. API boundary. Keep local and hosted inference adapters separate. Do not make hosted processing the fallback when local inference is unavailable.

This is a recommendation for a controlled technical evaluation, not a commitment to ship Ollama or a specific model. No model has been selected.

## Why Ollama is a reasonable first candidate

- Ollama publishes Windows support and documents a local API at `http://localhost:11434`.
- Local requests can run without an Ollama cloud account or API key once the runtime and model are installed.
- A local HTTP API fits the selected FastAPI backend boundary and can be exercised through the existing provider-neutral contract.
- Model selection can be tested against representative A.R.C.H.I.E. prompts on the actual device before committing to one.

## Important limitations and security checks

- A local runtime does not guarantee that every model fits the computer’s available RAM/VRAM or meets acceptable quality and latency.
- Installing and updating the runtime and model require network access unless artifacts have already been obtained. Plan offline setup and update behavior separately.
- Keep the local endpoint loopback-only. Do not expose the runtime API to the network. Validate requests at FastAPI and account for malicious websites attempting requests to local services.
- Verify local telemetry, logs, model storage, and cloud features/settings. Keep offline requests from contacting hosted services.
- Web-based access to a locally running API needs a browser-compatible and secured local connection approach. This is a design and test task, not assumed to work automatically.
- Ollama is not an answer for live third-party data. Gmail, messaging, calendar, social, ordering, booking, or other connected services cannot provide live updates while the device is disconnected unless local/cached data and a separate authorized offline behavior exist.

## Hosted online provider

Keep the hosted provider undecided for now. A hosted provider can be evaluated for online requests after documenting data handling, retention, model quality, account setup, and current prices. Since the owner has not set a monthly spending limit, do not enable paid API use without discussing a spending cap or an explicit test budget first.

## Evaluation plan

1. Confirm the Windows computer’s RAM, GPU/VRAM, free disk space, and supported drivers.
2. Choose a small set of current local models that fit those resources and have licenses suitable for this personal project.
3. Test a synthetic prompt suite for quality, refusal/uncertainty, context handling, latency, and memory/resource use.
4. Run network-disconnected tests and inspect outbound traffic to verify the local route stays local.
5. Test browser-to-FastAPI-to-local-runtime requests, cancellation, reset, and concurrent-session isolation.
6. Compare results against the acceptance checks before deciding whether Ollama is suitable for release.
7. Evaluate an online provider separately only after cost and privacy review.

## Current official references

- [Ollama Windows documentation](https://docs.ollama.com/windows) describes Windows support, local operation, and API access.
- [Ollama API introduction](https://docs.ollama.com/api/introduction) distinguishes local and cloud API routes.
- [Hugging Face Transformers.js](https://huggingface.co/docs/transformers.js/index) and [WebLLM](https://github.com/mlc-ai/web-llm) are browser-local alternatives worth revisiting if a separate local service is undesirable. Transformers.js documentation notes WebGPU support is experimental in many browsers, so browser-only inference needs compatibility testing.
- [OpenAI API data controls](https://developers.openai.com/api/docs/guides/your-data) and [pricing](https://developers.openai.com/api/docs/pricing) are references if OpenAI is considered for the optional hosted route. They do not imply selection.

Recheck these references, model licenses, runtime versions, and provider prices during implementation because they can change.
