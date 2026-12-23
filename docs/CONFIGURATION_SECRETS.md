# Configuration and Secrets Management

## Status

Phase 2 policy design for Next.js/React and FastAPI/Python. Deployment, hosting, local model runtime, and hosted provider remain unselected. No credentials or paid services are configured by this document.

## Configuration classes

| Class | Examples | Allowed location | Handling
|---|---|---|
| Public build/runtime configuration | UI feature flags, non-sensitive API base path, app version | Browser bundle only when intended to be public | Treat as visible to every user. Do not put secrets in `NEXT_PUBLIC_*` or equivalent public variables.
| Server configuration | Bind address, request limits, enabled route names, log level | Server-side configuration for FastAPI/hosting | Validate at startup and fail closed for unsafe or unknown route settings. Avoid printing full config in logs.
| Local runtime configuration | Ollama endpoint, local model name, local model directory | Owner-controlled local environment/config | Bind local runtime to loopback only. Verify no exposed network listener or cloud route when offline-only mode is selected.
| Secret material | Hosted-provider API keys, signing keys, auth credentials | Server-side secret store or OS-protected credential store appropriate to deployment | Never embed in browser assets, source control, command-line args, URLs, screenshots, or logs.
| User authorization grants | Future integration tokens/scopes | Dedicated protected server/OS credential mechanism after integration design | Store only if a workflow is approved. Use narrow scopes, expiry, revocation, and encryption appropriate to deployment.

## Environment examples

Safe local development examples and the meaning of the browser-public variables are documented in [`ENVIRONMENT_CONFIGURATION.md`](ENVIRONMENT_CONFIGURATION.md).

## Development handling

- Use a documented `.env.example` containing variable names and safe placeholders only.
- Keep real `.env` files and local secret files ignored by Git. Check tracked files and staged diffs before every commit.
- The current browser client keeps the bearer token and conversation content in React page memory. A source review found no use of localStorage, sessionStorage, IndexedDB, or Cache Storage in `apps/web`. Its only `NEXT_PUBLIC_*` setting is the non-secret local API base URL from `apps/web/.env.example`.
- Do not paste secrets into issue descriptions, prompts, test snapshots, or sample config.
- Use separate development/test credentials if a provider is later approved. Restrict projects, quotas, and scopes.
- Provide a secret-scanning check in CI before accepting changes that add source files.
- Rotate any credential that is accidentally exposed and remove it from active configuration. A Git history rewrite is a separate coordinated operation and does not replace rotation.

## Runtime rules

- Browser client never receives hosted-provider keys. All hosted requests pass through the trusted FastAPI server boundary.
- Read secrets only at runtime from the approved server/OS secret source. Do not bake them into container images or static builds.
- Redact Authorization headers, cookies, keys, and provider payloads from logs and errors.
- On missing/invalid secrets, fail the hosted route with a safe configuration error. Do not fall back to a different provider or expose the secret name/value to the browser.
- Keep local and hosted route configuration separate. Offline mode must refuse hosted routing even if credentials are present.
- Keep secret scope limited to the required provider project/endpoint and rotate/revoke on owner request or incident.

## Configuration validation

At startup, validate known settings, allowed route values, bind interfaces, size/time limits, and required secret presence. Never log secret values. In production/remote mode, refuse unsafe defaults such as broad local API exposure or debug error pages. Exact validation and secret-store integration depend on the deployment selected later.

## Open decisions

- Which OS credential store or hosting secret manager is appropriate for local and remote modes?
- How will signing keys be generated, rotated, and backed up if a remote session service is chosen?
- What CI secret scanning and dependency/security checks will be enabled?
- What credential retention and deletion are required for future third-party integrations?
