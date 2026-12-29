# Phase 8 supported provider versions

**Task:** P08-17  
**Status:** Version evidence documented; formal compatibility range not yet established  
**Provider scope:** Local Ollama only

## Current support statement

A.R.C.H.I.E currently has an Ollama local-provider adapter and a configured Qwen3 0.6B evaluation model. The repository has evidence for specific observations, but it does not define a formally supported Ollama version range. Do not interpret a version listed below as a production support commitment. Hosted providers are not configured or authorized.

| Component | Version or identity | Evidence and status |
| --- | --- | --- |
| Ollama runtime | `0.40.25` | Recorded as installed during the historical local smoke evaluation in [`LOCAL_INFERENCE_EVALUATION.md`](LOCAL_INFERENCE_EVALUATION.md). Synthetic model smoke tests were performed in that evaluation. |
| Ollama runtime | `0.40.26` | A later local startup log reported this version on 2026-12-28. The available record confirms startup observation only. It does not show a repeat inference test on that version. |
| Ollama runtime compatibility range | Undetermined | There is no minimum, maximum, or tested compatibility matrix. The daemon was not reachable for a fresh check during P08-15 and P08-16. |
| Model | `qwen3:0.6b` | Current small-model development/evaluation baseline. Model identity is separate from the Ollama runtime version. The existing synthetic quality evidence is summarized in [`PHASE8_PROVIDER_QUALITY_EVALUATION.md`](PHASE8_PROVIDER_QUALITY_EVALUATION.md). |
| Model | `qwen3:1.7b` | Removed at the owner's direction. Its historical one-prompt smoke result is not a current installed model or a same-set quality comparison. |
| Application runtime | Python `>=3.15,<3.16` | Declared by the project in `pyproject.toml` and locked in `uv.lock`. This is the application runtime constraint, not an Ollama compatibility guarantee. |

## Interfaces used by the current adapter

The local adapter uses Ollama's local chat endpoint for generation and its local model-list endpoint for health checks. The health check verifies that the configured model tag appears in the response. It does not query or certify the Ollama runtime version. The current implementation has no separate hosted-provider adapter and no version-negotiation or compatibility warning feature.

The authoritative references are Ollama's [local API documentation](https://docs.ollama.com/api/chat), [list models API reference](https://docs.ollama.com/api/tags), and [release history](https://github.com/ollama/ollama/releases/). Release history can change after this document is written. Review it at the time of an upgrade.

## Version-change review checklist

Before describing a new Ollama runtime as supported, record the local runtime version reported by the installed CLI or startup log, operating system, hardware class, application commit, configured model tag, and model digest when available. Then review the relevant Ollama release notes and verify the exact local API behavior used by the adapter.

Run the existing synthetic test suite and the provider-specific tests against the candidate runtime. When the local service is available, check model-list health and perform the approved synthetic inference evaluation with the same prompt version, model, settings, and case set. Record unavailable checks as unverified. Verify timeouts and safe errors, and confirm that the request remains on the explicitly selected local route. Do not use personal content or a hosted route as part of this version check.

Update this support record only after evidence is collected. Include the tested version, operating environment, model identity, test results, known limitations, and review date. Preserve the prior known-good runtime installation or documented reinstall path so an upgrade can be reversed. An upgrade or model change must not silently broaden provider routing, enable cloud features, or change personal-content eligibility.

## P08-17 completion evidence and limitation

This task reconciles the repository's `0.40.25` historical smoke-test entry with the later `0.40.26` startup-log observation, separates runtime versions from model tags, states that no formal compatibility range has been established, and defines a repeatable version-change review. No provider was installed or upgraded, no service setting was changed, and no personal or hosted request was made.

The remaining limitation is a fresh runtime check and inference test against the currently installed Ollama version. The local service was unavailable during the latest evidence collection, so this document deliberately does not claim that `0.40.26` passed inference or that any range is supported. P08-18 is complete in `PHASE8_PROVIDER_INTEGRATION_CHANGE_CHECKLIST.md`. P08-C02 is next for Phase 8 decisions and open questions.
