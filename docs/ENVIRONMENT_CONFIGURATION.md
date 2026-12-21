# Environment Configuration Examples

## Scope

The committed examples under `apps/web/.env.example` and `services/api/.env.example` contain non-secret local development values only. They document a proposed interface for the future scaffold. No application code currently reads these variables, and the names must be implemented and validated before they are treated as a runtime contract.

## Web client example

`NEXT_PUBLIC_ARCHIE_API_BASE_URL` is a public browser setting. Next.js bundles variables with the `NEXT_PUBLIC_` prefix into client assets, so never place credentials, tokens, private URLs, personal information, or sensitive deployment details in it. The loopback URL is only a local development placeholder. Production and offline local-service discovery remain open architecture decisions.

## API example

The FastAPI example contains only non-secret settings for a future local development server. Binding to `127.0.0.1` limits the intended listener to the local machine. The configured origin list is a development proposal and must be enforced by the API. It is not authorization by itself. Log level and origin parsing need validation in the scaffold.

## Local use

- Copy each example to the local ignored file expected by its framework, such as `apps/web/.env.local` and `services/api/.env`.
- Keep local files untracked. `.gitignore` ignores `.env` and `.env.*` files while allowing only files named `.env.example` to be tracked.
- Use safe placeholder values for development. Do not add API keys or real account credentials until provider selection, data handling, and credential storage are approved.
- Do not print full environment contents in logs, error pages, screenshots, issue reports, or pull requests.
- Keep runtime configuration validation in the trusted API boundary. Do not rely on browser controls for secrets, route policy, or authorization.

## Intentionally omitted settings

There is no provider key, authentication secret, signing key, database URL, hosted API URL, production origin, model name, or spending configuration in these examples. The owner has not selected a hosted provider, deployment topology, authentication mechanism, model, or monthly spending limit. Add a variable only when the related design and handling requirements are decided.

## Validation after scaffold

The application setup task must confirm the framework reads the intended local file, rejects invalid host/origin/port values, and fails safely when required configuration is absent. Tests and logs must confirm secrets and conversation text are not exposed. These checks are not yet possible because the application scaffold does not exist.
