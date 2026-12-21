# Initial Web and Backend Stack Decision

## Status

**Selected for Phase 3 project initialization.** The choices below define the application and developer-tool baseline, not a hosting provider, paid plan, model, or completed implementation. Compatible dependency versions and lockfiles are recorded in `package.json`, `pnpm-lock.yaml`, root `pyproject.toml`, and `uv.lock`. Version references below are point-in-time checks made on 2026-12-20, with exact lockfile choices verified during P03-12.

## Selected stack

| Layer | Selection | Version baseline and rationale |
|---|---|---|
| Browser UI framework | Next.js App Router with React and TypeScript | Next.js 16.5.3 is the active LTS line; React 19.3.1 is the locked stable patch. Use supported stable patches compatible with Next.js. |
| JavaScript runtime | Node.js 26 LTS | Use the Active LTS line for local development and CI. Do not use alpha/current prerelease builds for core application behavior. |
| JavaScript package manager | pnpm 11.25.0 | JavaScript-based pnpm release verified with Node.js 26.15.1 and documented as compatible with Node.js 26. pnpm 12 is the latest line, but its native executable is denied by the current managed execution policy. Use pnpm 11 for this project rather than bypassing that policy. |
| UI styling | Tailwind CSS 4 with project-owned components and CSS where needed | Allows a custom visual system and responsive layouts. Do not make a component library the design identity. Check accessibility and browser compatibility in the UI implementation. |
| Backend API | FastAPI with Python 3.15 | FastAPI 0.168.3 is the current release in the official notes, and its release history includes Python 3.15 support. Pin current compatible stable versions in the backend lockfile. |
| Python environment and package management | `uv` with `pyproject.toml` and `uv.lock` | Reproducible Python dependency resolution and environment setup. Install only the runtime and development groups required by each component. |
| Backend development checks | Ruff for lint/format, pytest for tests, Pyright for static typing | Keep checks automated and configured in project files. Pyright shares the Node-based developer toolchain and avoids a managed-Windows policy block encountered with mypy's compiled extension. See `docs/CODE_QUALITY_CONFIGURATION.md`. |
| Frontend checks | ESLint with Next.js Core Web Vitals and TypeScript rules, Prettier formatting, TypeScript strict checking, Vitest/React Testing Library, and Playwright | Separate lint and formatting from type, component, and end-to-end tests. See `docs/CODE_QUALITY_CONFIGURATION.md`; validate package compatibility before exact versions are locked. |
| API serving | Uvicorn ASGI server for local development | Development server choice only. Production process management follows the deployment decision. |

The initial v0.1 application does not need a persistent database because its conversation context is planned to be ephemeral and no app-managed personal memory is in scope. Revisit storage only if a later approved feature requires it.

## Why this stack

- Next.js and React support a distinctive, responsive browser interface and a large ecosystem of UI and testing packages. TypeScript provides static checks for frontend contracts.
- FastAPI keeps a typed API boundary separate from the browser client and uses the Python ecosystem for local inference evaluation.
- Node.js and Python are both actively maintained runtime ecosystems. The chosen LTS/stable baselines avoid prerelease dependencies in core behavior.
- pnpm and uv produce lockfiles so contributor and CI installs can be repeatable.
- Custom project-owned UI components leave room for a unique ARCHIE interface rather than requiring a stock dashboard appearance.
- The user’s multi-agent orchestration goal remains part of the product direction, but no orchestration framework or agent runtime is selected for v0.1.

## Required architecture constraint

This stack does not provide full online/offline feature parity on its own. A browser UI still needs local inference and locally available data for offline use. FastAPI may run locally or remotely, but a remote-only service is unavailable without internet. The browser-to-local API security approach, local runtime installation, and route behavior must be designed and tested before local inference is used with real personal context.

The API must validate route policy. Connectivity alone does not authorize a hosted request, and local failures must not silently send prompts to a hosted provider. Do not mark offline parity as implemented until every in-scope capability has a design and passes offline tests on supported hardware and browsers.

## Deferred choices

- **Hosting and deployment:** No provider or topology selected. Compare local-only, remote, or hybrid approaches after deciding the workflow and access-control model.
- **Inference:** Ollama remains the first local runtime candidate to evaluate. No model or hosted provider is selected.
- **Data store:** None for v0.1. Persistent memory remains excluded.
- **Authentication:** Depends on local versus remote exposure and the selected session topology.
- **Integration and agent frameworks:** Deferred until concrete workflows, permissions, and capability-specific privacy/security reviews are approved.
- **Paid services:** No monthly budget limit is set. This stack decision authorizes no paid usage.

## Version and maintenance policy

Use stable supported releases and exact compatible versions in committed lockfiles. Recheck official release status and security advisories when dependencies are first installed. Avoid prerelease or experimental packages for core behavior unless a separate decision explains the need. Review updates deliberately and rerun tests after upgrades.

## Sources checked

- [Next.js December 2026 security release and supported versions](https://nextjs.org/blog/december-2026-security-release)
- [Next.js support policy](https://nextjs.org/support-policy)
- [React versions](https://react.dev/versions)
- [Node.js releases](https://nodejs.org/en/about/previous-releases)
- [Python 3.15.3 release](https://www.python.org/downloads/release/python-3153/)
- [FastAPI release notes](https://fastapi.tiangolo.com/release-notes/)
- [pnpm installation and Node.js compatibility](https://pnpm.io/installation)
- [TypeScript versions and setup](https://www.typescriptlang.org/download/)
