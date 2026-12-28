# Phase 8 provider quality evaluation

**Task:** P08-15  
**Status:** Current approved local-model baseline reviewed  
**Evaluation data:** Synthetic 12-case set only  
**Candidate coverage:** One model, `qwen3:0.6b`

## Baseline evidence

The approved [`QUALITY_EVALUATION_PROTOCOL.md`](QUALITY_EVALUATION_PROTOCOL.md) already records two complete runs of the 12-case [`SYNTHETIC_EVALUATION_SET.md`](SYNTHETIC_EVALUATION_SET.md). Both runs used `qwen3:0.6b`, `offline_local`, prompt version `0.7.0`, and temperature `0`. Each run scored 71/72 (98.6%), had 11 of 12 cases fully correct, and had zero critical failures. The owner-approved thresholds were at least 85% of points, at least 10 of 12 cases fully correct, and zero critical failures in two complete runs. The recorded baseline passes those thresholds.

This is a limited screen of the currently approved local evaluation model. It is not evidence for another model, provider, route, personal data, broad safety, integration correctness, online/offline parity, or production readiness. `SYN-03` remains a known partial result because the schedule summary confused or omitted an event detail.

## Comparative limits

Only `qwen3:0.6b` is currently configured. Qwen3 1.7B was removed at the owner’s direction and has only a prior one-prompt smoke observation, which is not comparable with this 12-case rubric. No hosted candidate is selected, no hosted request or paid use is authorized, and no monthly spending limit is set. P08-15 therefore records the current baseline and does not claim a provider-to-provider quality comparison.

The repeatable evaluator is `scripts/evaluate_synthetic_quality.py`. A fresh run could not be collected during this task because the local Ollama service did not respond on the configured loopback endpoint. No network or provider fallback was attempted. The earlier two-run results remain the reviewed evidence for this baseline.

## Evaluation safeguards and follow-up

- Keep the approved synthetic set, rubric, prompt version, route, model identifier, and configuration aligned when comparing a future candidate.
- Run every candidate twice over all 12 cases. Report each run separately and keep the approved threshold for each complete run.
- Keep only scores and operational metadata. Do not retain prompt/response transcripts without a separate retention decision.
- A future same-set comparison requires an owner-approved second candidate and a reachable local runtime, or separate provider, privacy, credential, and spending approvals for a hosted candidate.
- Do not rank candidates using different prompts, case sets, scoring rules, or incomplete runs.

P08-15 is complete as a review of the existing approved baseline. A comparative result remains a future follow-up until a second candidate is approved and evaluated on the same set.
