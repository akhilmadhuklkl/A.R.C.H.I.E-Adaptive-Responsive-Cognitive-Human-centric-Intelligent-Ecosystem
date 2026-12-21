# Static Type Check Configuration

## Frontend

`apps/web/tsconfig.json` configures the Next.js app for strict TypeScript checking. It targets modern JavaScript, uses bundler module resolution, and sets `noEmit` because Next.js handles application builds. The Next.js TypeScript plugin is enabled. Generated files and build output are not treated as application source.

Run the type checker from the repository root after dependencies are installed

```powershell
pnpm exec tsc --noEmit --project apps/web/tsconfig.json
```

## Backend

`pyrightconfig.json` targets Python 3.15 and enables Pyright strict mode for API source and tests. The local `.venv` is selected as the Python environment. Pyright runs on Node.js and avoids the native Windows extension that the managed Application Control policy blocked when mypy was tested.

Run the backend type checker after the API scaffold and dependencies are installed

```powershell
pnpm typecheck:api
```

## Validation and dependency note

Both TypeScript and Pyright configuration files parse successfully as JSON. TypeScript and Pyright are declared in the locked project dependencies. The app/API source files do not exist yet, so the current checks confirm tool installation and configuration only. Run actual source checks when the scaffold is available, then resolve findings before treating typing as an enforced build gate.

Pyright 1.1.414 is selected in the JavaScript workspace lockfile. The Python manifest remains focused on API runtime, tests, and Ruff tools.

## References

- [TypeScript TSConfig reference](https://www.typescriptlang.org/tsconfig/)
- [TypeScript `noEmit` option](https://www.typescriptlang.org/tsconfig/noEmit)
- [Pyright configuration reference](https://microsoft.github.io/pyright/#/configuration)
