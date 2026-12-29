# Phase 8 provider integration change checklist

**Task:** P08-18  
**Status:** Complete as a change review and release record  
**Current integration:** Local Ollama adapter only

## Purpose

Use this checklist before changing an inference provider, model, runtime, endpoint, request or response mapping, route, credential mechanism, or provider capability. The review should make the change and its evidence clear before it is enabled. A model update and a runtime update are separate changes and should be recorded separately when both occur.

This checklist describes the current A.R.C.H.I.E. integration and a review path for later candidates. It does not itself select a new provider, connect an account, authorize paid use, enable a new capability, or allow personal-content use.

## Current integration baseline

The API accepts the `ollama` provider identifier and validates the Ollama base URL as a plain HTTP loopback origin. The configured model defaults to `qwen3:0.6b` and cloud-style model tags are rejected. The response service sends non-streaming chat requests to `/api/chat`. The health check sends a content-free GET to `/api/tags`. The provider service makes one attempt and does not retry or change route. There is no hosted provider configuration or provider credential field. See [`PHASE8_PROVIDER_CONFIGURATION_VALIDATION.md`](PHASE8_PROVIDER_CONFIGURATION_VALIDATION.md), [`PHASE8_PROVIDER_HEALTH_CHECKS.md`](PHASE8_PROVIDER_HEALTH_CHECKS.md), [`PHASE8_TIMEOUT_AND_RETRY_POLICY.md`](PHASE8_TIMEOUT_AND_RETRY_POLICY.md), and [`PHASE8_MODEL_FALLBACK_RULES.md`](PHASE8_MODEL_FALLBACK_RULES.md).

## Review checklist

### 1. Describe the proposed change

- [ ] Record the change owner, date, issue or task ID, and intended outcome.
- [ ] Name the exact provider, runtime version, model tag and digest when available, endpoint, and application commit.
- [ ] State whether this changes configuration, request/response behavior, routing, capability claims, data handling, credentials, cost exposure, or deployment.
- [ ] Identify affected clients, API routes, schemas, logs, stored data, and operational procedures.
- [ ] Record the current behavior and the proposed behavior in plain language.

### 2. Check current provider documentation and terms

- [ ] Review the provider's current API reference and release notes for the exact endpoint and version in use.
- [ ] Confirm request fields, response fields, streaming behavior, tool or structured-output behavior, error responses, usage counters, and cancellation semantics that the application relies on.
- [ ] For a hosted candidate, review the exact API product, model, account type, region, retention and training settings, rate limits, quotas, and terms. Record links and the review date.
- [ ] Distinguish local inference from cloud inference in the provider's product. Confirm the configured endpoint and model cannot silently use a hosted route.
- [ ] Record unknown or account-specific terms as unresolved. Do not treat general provider claims as proof of the project's exact account settings.

### 3. Review privacy, security, and credentials

- [ ] Map what data is sent, where it is processed, what the provider retains, and what may appear in operational telemetry.
- [ ] Check data minimization, consent, retention, deletion, backup, and user-visible route disclosure against the relevant project decisions.
- [ ] Keep credentials server-side in an approved secret mechanism. Check rotation, access scope, redaction, error handling, and log behavior.
- [ ] Confirm endpoint validation, TLS requirements where applicable, certificate behavior, proxy use, redirect behavior, and network egress boundaries.
- [ ] Update the privacy and security reviews when data flows, trust boundaries, deployment, or credential handling changes.
- [ ] Keep real personal-content processing disabled while the separate Phase 7 release gate is NO-GO.

### 4. Check the provider contract and capability claims

- [ ] Verify the adapter sends only the explicitly selected route and that a route mismatch fails before dispatch.
- [ ] Validate request limits, response bounds, schema handling, and unexpected or malformed responses.
- [ ] Report only capabilities supported by current provider evidence and tests. Keep unknown limits and behaviors marked unknown.
- [ ] Confirm model output and proposed tool calls remain untrusted data. Provider capability does not grant action permissions.
- [ ] Check provider identity, model identity, actual route, usage provenance, and error category in the normalized result.

### 5. Check reliability and cost behavior

- [ ] Verify timeouts cover the request path and incomplete or unknown outcomes are represented accurately.
- [ ] Confirm retries, replay, model switching, and route changes follow the approved policy. A timeout must not trigger an unapproved second dispatch.
- [ ] Check rate-limit and quota responses, bounded `Retry-After` handling, and user-facing recovery guidance.
- [ ] Confirm usage counters and cost are provider-reported, estimated, or unavailable with clear provenance. Missing cost must not be shown as zero.
- [ ] Before any paid request, confirm the owner has approved the named service, credentials, and spending limit. No paid request is authorized by this checklist.

### 6. Verify the proposed change with synthetic data

- [ ] Run the relevant adapter contract, configuration, route, response schema, secret/error, timeout, rate-limit, and health checks.
- [ ] Run the approved synthetic quality set when model output behavior changes. Keep the same prompt, case set, settings, and scoring rules for comparisons.
- [ ] Check local-only behavior and offline behavior when the change affects route, network, runtime, or model loading. Clearly label checks that cannot run.
- [ ] Confirm logs and API errors do not expose prompts, responses, credentials, raw provider bodies, or sensitive exception details.
- [ ] Record commands, result summaries, environment, model digest, and any skipped or failed checks. Do not retain transcripts unless a separate retention decision permits them.

### 7. Plan release, rollback, and communication

- [ ] State the rollout scope, configuration changes, monitoring signals, and stop conditions.
- [ ] Preserve a known-good configuration and document how to restore it. Do not remove the rollback path before the change is accepted.
- [ ] Describe user-visible behavior changes, limitations, and route or cost implications.
- [ ] Update the relevant provider docs, support-version record, configuration example, API contract, decision records, progress notes, and tracker.
- [ ] Record the review outcome as `ready`, `blocked`, or `deferred`, with each unresolved item and its owner.

## Stop conditions

Keep the change disabled or deferred if the actual route is unclear, provider behavior needed by the adapter is undocumented or unverified, privacy or credential controls are unresolved, cost or quota exposure is unknown for a paid route, a required safety check fails, or rollback cannot be performed. A blocked checklist item must identify the evidence or owner decision needed to continue.

## Change record template

```text
Task / issue:
Change owner and review date:
Application commit:
Provider and exact product:
Runtime version:
Model tag and digest:
Endpoint and route:
Configuration changes:
Data sent and provider retention:
Capabilities changed:
Cost and quota behavior:
Checks run and results:
Skipped or failed checks:
Rollback method:
Unresolved items and owners:
Outcome: ready / blocked / deferred
```

## Official references

- [Ollama local API and quickstart](https://docs.ollama.com/quickstart)
- [Ollama chat API](https://docs.ollama.com/api/chat)
- [Ollama model-list API](https://docs.ollama.com/api/tags)
- [Ollama release history](https://github.com/ollama/ollama/releases/)

The provider's documentation and release history can change. Recheck the links as part of each provider change and record the review date in its change record.

## P08-18 completion evidence

This checklist covers provider, runtime, model, endpoint, route, credential, capability, privacy, reliability, cost, synthetic verification, release, rollback, and evidence updates. It defines a change record and explicit stop conditions. It is a documentation and governance artifact. No provider, model, endpoint, credential, account, runtime setting, application behavior, or payment was changed as part of P08-18. The Phase 7 personal-content release gate remains separate and unchanged.
