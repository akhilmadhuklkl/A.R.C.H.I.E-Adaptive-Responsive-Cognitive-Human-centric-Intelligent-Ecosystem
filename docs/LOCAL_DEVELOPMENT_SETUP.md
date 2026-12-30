# Local Development Setup

## Current status

The repository has its JavaScript and Python manifests and committed lockfiles. The API has a FastAPI entry point, readiness and versioned status routes, local bearer sessions, request validation, normalized errors, request IDs, structured logging, and a bounded, opt-in Ollama response service. The browser app has a responsive shell, local conversation/reset controls, a page-session conversation list, read-only settings/privacy information, and informational integration and automation status screens. Inference remains disabled by default. These foundations do not mean that A.R.C.H.I.E. is ready for real personal content or verified offline parity.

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

The runner reads validated settings from process environment variables and the ignored `services/api/.env` file. Its host is restricted to loopback and its log level, port, local web origins, and optional Ollama settings are validated. Inference is disabled by default. To enable the local Ollama adapter, ensure Ollama is running with the configured model and set `ARCHIE_INFERENCE_ENABLED=true` in the ignored API `.env`. The adapter makes one bounded non-streaming call, has no automatic retry or hosted fallback, and maps timeout, unavailable, and malformed-service outcomes to normalized errors. `GET /ready` performs a content-free, bounded loopback check when enabled. It reports whether Ollama responds and lists the configured model tag. This does not prove that the model is loaded or that generation will succeed. A live synthetic API request has passed. Network-disabled offline operation and broader quality/performance validation remain pending. The API also uses bearer-session authorization, content-free structured request logs, and a 128 KiB total body limit for `/api/v1/` requests.

## Checks available now

| Command                                            | Current use                                                 |
| -------------------------------------------------- | ----------------------------------------------------------- |
| `pnpm exec prettier --check <paths>`               | Check formatting for the paths you name                     |
| `pnpm --filter @archie/web lint`                   | Run ESLint for the web package                              |
| `uv run --locked ruff check services/api`          | Lint API Python files                                       |
| `uv run --locked ruff format --check services/api` | Check API Python formatting                                 |
| `pnpm --filter @archie/web build`                  | Build the current Next.js web application                   |
| `pnpm --filter @archie/web typecheck`              | Type-check the current TypeScript web application           |
| `pnpm typecheck:api`                               | Type-check API Python source                                |
| `pnpm --filter @archie/web test`                   | Run once frontend tests exist                               |
| `pnpm --filter @archie/web test:e2e:chrome`        | Run desktop and mobile end-to-end tests in installed Chrome |
| `uv run --locked pytest`                           | Run the API foundation tests and later API tests            |

The E2E wrapper starts the Next.js test server separately and lets Playwright reuse it, which avoids the managed-server teardown hang observed with a directly managed server. The `test:e2e:chrome` command runs the Chrome desktop and mobile projects. To run the bundled Chromium projects, install their browser with `pnpm --filter @archie/web exec playwright install chromium`. GitHub Actions runs locked installs, formatting checks, web lint, Ruff, Pyright, and API tests. The local web build, lint, and TypeScript checks pass under Node 26.15.1. Browser-to-live-Ollama interaction remains dependent on local runtime configuration and offline verification.

## Environment files and secrets

The API reads validated settings from the ignored `services/api/.env` file and process environment. The API example documents non-secret local Ollama settings. Inference stays disabled unless explicitly enabled in the ignored file. The web `.env.example` remains a client template. Never commit API keys, tokens, credentials, personal data, local databases, or model weights. Treat `NEXT_PUBLIC_*` values as public because Next.js exposes them to the browser.

No provider, database, remote deployment, or external account is configured by this setup. Installing dependencies does not establish online/offline feature parity.

## Troubleshooting

- **Wrong Node version:** In the project root, activate fnm for the PowerShell session, then run `fnm use`. Recheck `node --version` and `Get-Command node`.
- **pnpm version mismatch:** Check `Get-Command pnpm` and `pnpm --version`. Ensure the project-selected pnpm is 11.25.0 before running a frozen install. Do not regenerate the lockfile to work around a version mismatch.
- **Frozen install reports a lockfile mismatch:** Do not remove the frozen flag. Check that the current branch includes both the manifest and its corresponding lockfile, and use the pinned package-manager version.
- **uv cannot find the project Python:** Run `uv python install` at the repository root, then `uv sync --locked`.
- **uv reports hardlink limitations:** This can occur when the cache and project virtual environment are on different filesystems. Retry with `uv sync --locked --link-mode copy` if needed.
- **Build, type-check, or test fails:** Check the pinned Node and pnpm versions, then review the first source or configuration error before changing dependencies.
- **A local environment value appears ignored:** Confirm the matching code path has been implemented. The example files are templates and currently have no consumer.

## Verified workstation notes

The setup baseline was verified on the project workstation with fnm 1.39.0, Node.js 26.15.1, pnpm 11.25.0, uv 0.14.0, and Python 3.15.3. pnpm 12's native executable was blocked by the managed execution policy, so the project uses the JavaScript-based pnpm 11.25.0 baseline. No policy bypass was used. This workstation record is evidence for this environment, not a claim that a clean setup on a second machine has been verified.

P03-18 clean-clone verification was completed in a disposable Linux container using the official `node:26.15.1-bookworm-slim` image. A shallow clone of public `main` at `b4621ce43b016af16ce1a60267d7a68f24320feb` reported Node.js 26.15.1, pnpm 11.25.0, uv 0.14.0, and Python 3.15.3. `pnpm install --frozen-lockfile`, `uv sync --locked`, the CI-scoped Prettier check, web ESLint, Ruff lint, and Ruff format checks passed. This verifies that historical clean Linux clone and install. The current app lint, type-check, and build have since passed locally under Node 26.15.1. It does not verify live Ollama availability or offline parity.

## Official references

- [fnm project and PowerShell setup](https://github.com/Schniz/fnm)
- [pnpm installation](https://pnpm.io/installation)
- [Corepack documentation](https://github.com/nodejs/corepack)
- [uv installation](https://docs.astral.sh/uv/getting-started/installation/)
- [uv Python version management](https://docs.astral.sh/uv/guides/install-python/)
