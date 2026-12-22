# Environment Configuration Examples

## Scope

The committed examples under `apps/web/.env.example` and `services/api/.env.example` contain non-secret local development values only. They document a proposed interface for the future scaffold. The API scaffold now reads and validates the API variables described below. The web variables remain a future client contract.

## Web client example

`NEXT_PUBLIC_ARCHIE_API_BASE_URL` is a public browser setting. Next.js bundles variables with the `NEXT_PUBLIC_` prefix into client assets, so never place credentials, tokens, private URLs, personal information, or sensitive deployment details in it. The loopback URL is only a local development placeholder. Production and offline local-service discovery remain open architecture decisions.

## API example

The FastAPI example contains only non-secret settings for the local development server. `ApiSettings` reads process environment variables and `services/api/.env`, with process variables taking priority. It validates the environment name, a loopback-only host, a port from 1024 through 65535, local HTTP(S) web origins, and the log level. The origin list is validated data for later CORS configuration. It does not currently enforce CORS or authorize requests.

## Local use

- Copy each example to the local ignored file expected by its framework, such as `apps/web/.env.local` and `services/api/.env`.
- Keep local files untracked. `.gitignore` ignores `.env` and `.env.*` files while allowing only files named `.env.example` to be tracked.
- Use safe placeholder values for development. Do not add API keys or real account credentials until provider selection, data handling, and credential storage are approved.
- Do not print full environment contents in logs, error pages, screenshots, issue reports, or pull requests.
- Keep runtime configuration validation in the trusted API boundary. Do not rely on browser controls for secrets, route policy, or authorization.

## Intentionally omitted settings

There is no provider key, authentication secret, signing key, database URL, hosted API URL, production origin, model name, or spending configuration in these examples. The owner has not selected a hosted provider, deployment topology, authentication mechanism, model, or monthly spending limit. Add a variable only when the related design and handling requirements are decided.

## Validation and current status

P04-02 verifies `.env` and process-environment loading and rejects invalid host/origin/port settings. The current settings contain no secret or conversation fields. Future changes that add secret settings must review their storage and ensure values are never logged.
