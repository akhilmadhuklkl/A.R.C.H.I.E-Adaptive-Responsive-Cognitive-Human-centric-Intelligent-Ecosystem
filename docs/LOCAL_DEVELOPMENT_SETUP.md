# Local Development Prerequisites

## Status

The application scaffold and dependency manifests are not yet present. This guide records the runtime baseline and setup commands for the browser/API monorepo. Exact application package versions and start/test commands will be added with the scaffold and lockfile tasks.

## Required tools

| Tool | Project baseline | Purpose |
|---|---|---|
| Git | Supported stable version | Source control and task workflow. |
| Node.js | `26.15.1` | Next.js development and frontend scripts. |
| fnm | Current supported release | User-scoped Node version management so project Node versions can coexist with other projects. |
| pnpm | `12.30.1` | Frontend workspace package manager, pending execution-policy compatibility verification. |
| Python | `3.15.3` | FastAPI development and API tests. |
| uv | `0.14.0` or later compatible stable release | Python version and dependency management. |

Exact versions are pinned in `.node-version` and `.python-version`. Recheck supported versions and framework compatibility before changing these files. The dependency lockfile task will pin packages and record the project package-manager version.

## Windows setup

1. Install Git from its official Windows distribution if it is not already available.
2. Install fnm for the current user and restart the terminal so the updated user PATH is loaded.
3. From the repository root, run `fnm install` and `fnm use` to install and select the version in `.node-version`.
4. Install or update uv using the official Astral installer or a trusted package manager.
5. From the repository root, run `uv python install` to install the version in `.python-version`.
6. Verify `node --version`, `pnpm --version`, `uv --version`, and `uv run --no-project python --version`. The final command should report Python 3.15.3.
7. Install project dependencies only after `package.json`, `pnpm-workspace.yaml`, `pyproject.toml`, and committed lockfiles are added.

Do not install a global package-manager version just to work around a project or workstation execution restriction. Use the package-manager version permitted by the environment and documented in the project manifest.

## Verified workstation status

During Phase 3 setup, the following were verified on the development workstation

- Git 2.56.0 is available.
- fnm 1.39.0 was installed for the current user. Node.js 26.15.1 was installed side-by-side. The previous Node.js 24 installation was retained.
- uv was updated from 0.11.6 to 0.14.0. Python 3.15.3 was installed through uv, alongside the existing Python 3.14 installation.
- The Node.js 26.15.1 executable reported its expected version when invoked directly. uv successfully ran Python 3.15.3.
- pnpm 12.30.1 was downloaded for a version check, but its executable was denied by the managed execution policy. No bypass was attempted. The current Codex session exposes pnpm 11.25.0, which does not match the selected pnpm 12 baseline.

Because pnpm 12 could not be executed, `P03-09` remains blocked until an approved execution route is available or the project owner revises the package-manager decision. The framework/runtime installation does not authorize application dependencies or external services.

## Safety and configuration

- Copy `.env.example` to an ignored local environment file only when working on the scaffold.
- Never commit `.env` files, API keys, tokens, private user data, local databases, or model weights.
- Keep `NEXT_PUBLIC_*` values non-sensitive because Next.js exposes them in browser assets.
- Do not select a hosted inference provider, paid plan, database, or remote deployment as part of prerequisite setup.
- Do not claim online/offline parity from a successful tool installation.

## References

- [Node.js releases](https://nodejs.org/en/about/previous-releases)
- [fnm documentation](https://github.com/Schniz/fnm)
- [uv installation](https://docs.astral.sh/uv/getting-started/installation/)
- [uv Python installation and management](https://docs.astral.sh/uv/guides/install-python/)
- [pnpm installation and compatibility](https://pnpm.io/installation)
