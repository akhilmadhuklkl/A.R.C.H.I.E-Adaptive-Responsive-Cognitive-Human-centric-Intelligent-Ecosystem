# Static Type Check Configuration

## Frontend

`apps/web/tsconfig.json` configures the Next.js app for strict TypeScript checking. It targets modern JavaScript, uses bundler module resolution, and sets `noEmit` because Next.js handles application builds. The Next.js TypeScript plugin is enabled. Generated files and build output are not treated as application source.

Run the type checker from the repository root after dependencies are installed

```powershell
pnpm exec tsc --noEmit --project apps/web/tsconfig.json
```

## Backend

The root `mypy.ini` targets Python 3.15 and enables mypy strict mode, unreachable-code warnings, unused-config checks, and readable error output. Strict mode requires annotated application functions and catches common type errors.

Run the backend type checker after the API scaffold and dependencies are installed

```powershell
uv run mypy services/api/src services/api/tests
```

## Validation and dependency note

Both configuration files parse successfully as JSON/INI. The TypeScript compiler and mypy are not installed in the project yet, and the app/API source files do not exist. These are configuration checks only. Run actual type checks when the scaffold and dependencies are available, then resolve findings before treating typing as an enforced build gate.

Mypy 2.4 supports running on Python 3.15. During P03-12, select a compatible mypy release and pin it in the Python dependency lockfile.

## References

- [TypeScript TSConfig reference](https://www.typescriptlang.org/tsconfig/)
- [TypeScript `noEmit` option](https://www.typescriptlang.org/tsconfig/noEmit)
- [Mypy configuration reference](https://mypy.readthedocs.io/en/stable/config_file.html)
- [Mypy Python 3.15 support](https://mypy.readthedocs.io/en/stable/changelog.html#python-3-15-support)
