# Phase 8 latency and operating-cost review

**Task:** P08-16  
**Status:** Existing local observations reviewed; current cost remains unmeasured  
**Current configured model:** `qwen3:0.6b`  
**Hosted cost:** Not authorized or available

## Existing local timing observations

The existing local smoke record in [`LOCAL_INFERENCE_EVALUATION.md`](LOCAL_INFERENCE_EVALUATION.md) contains one-prompt observations from the same workstation. Qwen3 0.6B completed the prompt in 3.25 seconds at about 164.54 tokens per second. Qwen3 1.7B completed a later warm run in 9.87 seconds at about 42.92 tokens per second, while an earlier run took 42.08 seconds. The earlier record reports 100% GPU placement for both models.

These are preliminary smoke observations rather than a controlled benchmark. The 1.7B timings vary substantially, and the models are no longer both installed for a repeatable same-session comparison. They do not establish cold-start latency, sustained throughput, peak memory, power use, heat impact, or performance on another device. The owner’s approved current baseline remains Qwen3 0.6B. A fresh timing run could not be collected in this task because the local Ollama service did not respond on its loopback endpoint.

## Operating cost

No hosted provider or paid request is configured or authorized, so there is no provider invoice or hosted usage rate to calculate. Local Ollama does not report a monetary per-request amount through the current API. Electricity use was not measured, and the machine’s power draw and billing rate were not collected. Local operating cost is therefore **unknown**, not zero. No estimate is provided from model size or generation speed alone.

## Current conclusion

- The historical smoke data suggests the smaller Qwen3 0.6B completed the recorded sample prompt faster than the recorded Qwen3 1.7B runs. The evidence is too narrow to claim generally better latency.
- There is no current same-set or repeated multi-model latency comparison because only Qwen3 0.6B is installed/configured.
- There is no measured local electricity cost and no authorized hosted cost to compare.
- No provider quality, latency, or cost ranking is made from unlike or incomplete measurements.

P08-16 is complete as a review of the currently available evidence and unknown cost fields. A controlled comparison remains a future follow-up requiring an approved second candidate, repeated cold/warm runs on the same host, and direct power measurement if electricity cost is to be estimated. Hosted cost comparison additionally requires provider selection, current pricing/terms review, and explicit spending authorization.
