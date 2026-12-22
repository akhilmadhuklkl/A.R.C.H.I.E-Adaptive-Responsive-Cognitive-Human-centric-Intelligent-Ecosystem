# Dependency Management

## Package managers and lockfiles

- The browser workspace uses pnpm 11.25.0. The root `package.json` pins the package manager, and `pnpm-lock.yaml` records the resolved workspace graph.
- The Python workspace uses uv with root `pyproject.toml` and `uv.lock`. Runtime and development dependencies are separated in the manifest.
- Runtime versions are recorded in `.node-version` and `.python-version`. The manifests also state the supported runtime ranges.
- Direct JavaScript dependencies are pinned to exact versions. Python runtime dependencies are pinned where a reviewed baseline exists, while the lockfile records exact resolutions for every dependency.

## Reproducible commands

Run these commands from the repository root

```powershell
pnpm install --frozen-lockfile
uv sync --locked
```

The Python development group is included by default with `uv sync`. To install only runtime dependencies, use

```powershell
uv sync --locked --no-dev
```

Regenerate lockfiles only after intentionally changing a manifest

```powershell
pnpm install
uv lock
```

Review and commit the matching lockfile in the same change as its manifest. CI and contributor setup should use frozen/locked installs so dependency changes cannot be resolved implicitly.

## Dependency selection notes

The frontend uses the supported Next.js 16 line, React 19, TypeScript 5.9, and ESLint 10. Next.js 16.4 and later support ESLint 10, although some bundled plugins still declare peer ranges ending at ESLint 9. The standard workspace install allows those peer-range warnings. TypeScript 5.9 remains below the `eslint-config-next` supported TypeScript ceiling. Next.js 16.5.3 and the selected React packages were resolved together in the workspace lockfile.

The Python manifest includes FastAPI, Uvicorn, Pydantic Settings 2.16.4, pytest, httpx2 for Starlette's test client, and Ruff. Plain httpx support in the current Starlette test client is deprecated, so the test dependency follows Starlette's recommended package. Pydantic Settings loads the non-secret API settings from process environment variables and the ignored API `.env` file. Pyright 1.1.414 runs from the existing Node.js workspace for API type checks. This avoids mypy's compiled Windows extension, which the managed Application Control policy blocked during verification. No model provider, database, authentication service, external integration, or paid service is introduced by these dependencies.

The lockfiles are checked against the manifests by CI. A clean-clone install was verified during Phase 3 before the API foundation and Pydantic Settings dependency were added. Recheck a clean clone after implementation scaffolding grows.
