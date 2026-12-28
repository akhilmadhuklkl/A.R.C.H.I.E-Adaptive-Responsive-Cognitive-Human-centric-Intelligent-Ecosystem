# Environment Configuration Examples

## Scope

The committed examples under `apps/web/.env.example` and `services/api/.env.example` contain non-secret local development values only. The API reads and validates its server settings. The web variables remain a future client contract.

## Web client example

`NEXT_PUBLIC_ARCHIE_API_BASE_URL` is a public browser setting. Next.js bundles variables with the `NEXT_PUBLIC_` prefix into client assets, so never place credentials, tokens, private URLs, personal information, or sensitive deployment details in it. The loopback URL is only a local development placeholder. Production and offline local-service discovery remain open architecture decisions.

## API example

The FastAPI example contains only non-secret settings for the local development server and optional local Ollama inference. `ApiSettings` reads process environment variables and `services/api/.env`, with process variables taking priority. It validates the environment name, loopback-only API and Ollama addresses, a port from 1024 through 65535, local HTTP(S) web origins, the log level, model tag, inference timeout, and output-token bound. Inference remains disabled unless `ARCHIE_INFERENCE_ENABLED=true` is explicitly set. `ARCHIE_INFERENCE_PROVIDER` currently accepts only `ollama`, and its URL must resolve to a plain HTTP loopback origin. The model setting must be a bounded local model tag. Unknown or hosted provider names fail validation. Hosted inference is not configured and there is no fallback.

## Local use

- Copy each example to the local ignored file expected by its framework, such as `apps/web/.env.local` and `services/api/.env`.
- Keep local files untracked. `.gitignore` ignores `.env` and `.env.*` files while allowing only files named `.env.example` to be tracked.
- Use safe placeholder values for development. Do not add API keys or real account credentials until provider selection, data handling, and credential storage are approved.
- Do not print full environment contents in logs, error pages, screenshots, issue reports, or pull requests.
- Keep runtime configuration validation in the trusted API boundary. Do not rely on browser controls for secrets, route policy, or authorization.

## Intentionally omitted settings

There is no provider key, authentication secret, signing key, database URL, hosted API URL, production origin, or spending configuration in these examples. The explicit provider identifier is `ollama`, the only configured provider accepted by the current API settings. The owner selected Qwen3 0.6B as the first local evaluation model. This is a configurable development baseline, not a production model approval. Add hosted settings only after the related data-handling, credential, and spending requirements are decided.

## Validation and current status

P04-02 verifies `.env` and process-environment loading and rejects invalid host/origin/port settings. Phase 8 P08-04 also verifies that only the configured `ollama` provider name is accepted and that unsupported or hosted names fail settings validation. P08-14 hides rejected inputs from the string form of settings validation errors. The current settings contain no secret or conversation fields. Future changes that add secret settings must review their storage and ensure values are never logged. See [`PHASE8_PROVIDER_SECRET_HANDLING.md`](PHASE8_PROVIDER_SECRET_HANDLING.md) for the current log/error allowlist and the Pydantic structured-error caveat.
