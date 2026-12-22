# Local Development Setup

## Current status

The repository has its JavaScript and Python manifests and committed lockfiles. The API now has a FastAPI entry point, readiness and versioned status routes, local bearer sessions, request validation, normalized errors, request IDs, structured logging, a fail-closed response service, and a total request-body limit. These boundaries have API tests. The browser application scaffold and assistant capabilities are still pending. The API foundation can be linted, type-checked, and tested, while browser builds and product-level API checks remain pending. This guide describes the current repository state and does not imply that A.R.C.H.I.E. is ready to use.

## Supported tools

| Tool    |          Project version | Purpose                                            |
| ------- | -----------------------: | -------------------------------------------------- |
| Git     | Supported stable release | Source control                                     |
| Node.js |                `26.15.1` | Web tooling and JavaScript workspace               |
| pnpm    |                `11.25.0` | JavaScript workspace and frozen dependency install |
| Python  |                 `3.15.3` | API runtime and Python checks                      |
| uv      |                 `0.14.0` | Python version and dependency management           |

Node and Python versions are pinned in `.node-version` and `.python-version`. The package manager and exact dependency resolutions are recorded in `package.json`, `pnpm-lock.yaml`, `pyproject.toml`, and `uv.lock`. Use the repository's pinned versions when working on this project.

## Windows first-time setup

Open PowerShell at the repository root for project commands.

1. Install Git if needed.
2. Install [fnm](https://github.com/Schniz/fnm), for example with `winget install Schniz.fnm`, then restart PowerShell so its PATH is refreshed.
3. Configure fnm for the current PowerShell session with `fnm env --use-on-cd --shell powershell | Out-String | Invoke-Expression`. Run `fnm install` and `fnm use` in the repository root to select `.node-version`.
4. Confirm `node --version` reports `v26.15.1`.
5. Make pnpm 11.25.0 available. Node.js 26 does not bundle Corepack. If Corepack is already installed, use it to activate the version in `package.json`. Otherwise, an available route is `npm install --global corepack@latest`, followed by `corepack enable` and `corepack install`. Then check `pnpm --version` reports `11.25.0`. Follow your workstation's software installation policy.
6. Install [uv](https://docs.astral.sh/uv/getting-started/installation/) through an approved package manager or the official installer. Avoid changing PowerShell execution policy to install tools.
7. Run `uv python install` from the root to install `.python-version` and check `uv --version`.
8. Install project dependencies using the commands below.

If a newly installed command is not found, restart the terminal and inspect `Get-Command fnm,node,pnpm,uv` to see which executable PowerShell resolves. Check versions before installing dependencies.

## Install dependencies

Run from the repository root after selecting the pinned runtimes:

```powershell
pnpm install --frozen-lockfile
uv sync --locked
```

The Python development group, including Ruff and pytest, is installed by default. To install Python runtime dependencies only, use `uv sync --locked --no-dev`.

Regenerate a lockfile only when intentionally changing its manifest, then review and commit the manifest and lockfile together. JavaScript uses `pnpm install`; Python uses `uv lock`. See [dependency management](DEPENDENCY_MANAGEMENT.md) for package selection details.

## Run the API foundation

From the repository root, start the local API on loopback with:

```powershell
uv run --locked python -m archie_api.run
```

The runner reads validated settings from process environment variables and the ignored `services/api/.env` file. Its host is restricted to loopback and its log level, port, and local web origins are validated. Configured `web_origins` are applied to CORS and exact-origin checks for session and state-changing API requests. The API also uses bearer-session authorization, normalized errors, request IDs, content-free structured request logs, and a 128 KiB total body limit for `/api/v1/` requests. `GET /health` returns `{"status":"ok"}` as a process-liveness check. `GET /ready` reports API-process readiness and explicitly shows inference and database as not configured. `GET /api/v1/status` exposes the same scoped readiness summary through the initial versioned route group. It does not claim that assistant capabilities are available. Routes are exercised through FastAPI's in-process test client. A live local HTTP smoke check for `/health` and `/ready` was verified earlier on an isolated temporary port. Body-limit integration and streamed-chunk cases are covered by API tests. No inference request is dispatched.

## Checks available now

| Command                                            | Current use                                       |
| -------------------------------------------------- | ------------------------------------------------- |
| `pnpm exec prettier --check <paths>`               | Check formatting for the paths you name           |
| `pnpm --filter @archie/web lint`                   | Run ESLint for the web package                    |
| `uv run --locked ruff check services/api`          | Lint API Python files                             |
| `uv run --locked ruff format --check services/api` | Check API Python formatting                       |
| `pnpm --filter @archie/web build`                  | Build once the Next.js app source scaffold exists |
| `pnpm --filter @archie/web typecheck`              | Type-check once TypeScript app source exists      |
| `pnpm typecheck:api`                               | Type-check API Python source                      |
| `pnpm --filter @archie/web test`                   | Run once frontend tests exist                     |
| `uv run --locked pytest`                           | Run the API foundation tests and later API tests  |

GitHub Actions runs locked installs, formatting checks, web lint, Ruff, Pyright, and API tests. The web build and TypeScript checks are deferred until the Next.js scaffold is present.

## Environment files and secrets

The web and API `.env.example` files are placeholders for future scaffold configuration. Runtime code does not yet consume them. When a scaffold documents the required variables, copy the corresponding template to a local ignored `.env` file and fill only the values needed for that work. Never commit API keys, tokens, credentials, personal data, local databases, or model weights. Treat `NEXT_PUBLIC_*` values as public because Next.js exposes them to the browser.

No provider, database, remote deployment, or external account is configured by this setup. Installing dependencies does not establish online/offline feature parity.

## Troubleshooting

- **Wrong Node version:** In the project root, activate fnm for the PowerShell session, then run `fnm use`. Recheck `node --version` and `Get-Command node`.
- **pnpm version mismatch:** Check `Get-Command pnpm` and `pnpm --version`. Ensure the project-selected pnpm is 11.25.0 before running a frozen install. Do not regenerate the lockfile to work around a version mismatch.
- **Frozen install reports a lockfile mismatch:** Do not remove the frozen flag. Check that the current branch includes both the manifest and its corresponding lockfile, and use the pinned package-manager version.
- **uv cannot find the project Python:** Run `uv python install` at the repository root, then `uv sync --locked`.
- **uv reports hardlink limitations:** This can occur when the cache and project virtual environment are on different filesystems. Retry with `uv sync --locked --link-mode copy` if needed.
- **Build, type-check, or test says files/configuration are missing:** The relevant application scaffold is not yet complete. Keep the command documented and add source-aware validation with the scaffold task.
- **A local environment value appears ignored:** Confirm the matching code path has been implemented. The example files are templates and currently have no consumer.

## Verified workstation notes

The setup baseline was verified on the project workstation with fnm 1.39.0, Node.js 26.15.1, pnpm 11.25.0, uv 0.14.0, and Python 3.15.3. pnpm 12's native executable was blocked by the managed execution policy, so the project uses the JavaScript-based pnpm 11.25.0 baseline. No policy bypass was used. This workstation record is evidence for this environment, not a claim that a clean setup on a second machine has been verified.

P03-18 clean-clone verification was completed in a disposable Linux container using the official `node:26.15.1-bookworm-slim` image. A shallow clone of public `main` at `b4621ce43b016af16ce1a60267d7a68f24320feb` reported Node.js 26.15.1, pnpm 11.25.0, uv 0.14.0, and Python 3.15.3. `pnpm install --frozen-lockfile`, `uv sync --locked`, the CI-scoped Prettier check, web ESLint, Ruff lint, and Ruff format check all passed. ESLint emitted its expected notice that the planned Pages source directory is not present, and Ruff reported that no API Python files exist yet. This verifies a clean Linux clone and install. It does not verify a second physical workstation or application build/type/test behavior before source scaffolds exist.

## Official references

- [fnm project and PowerShell setup](https://github.com/Schniz/fnm)
- [pnpm installation](https://pnpm.io/installation)
- [Corepack documentation](https://github.com/nodejs/corepack)
- [uv installation](https://docs.astral.sh/uv/getting-started/installation/)
- [uv Python version management](https://docs.astral.sh/uv/guides/install-python/)
