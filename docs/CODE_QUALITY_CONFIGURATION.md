# Code Formatting and Lint Configuration

## Selected tools

- **EditorConfig** defines UTF-8, LF line endings, final newlines, and indentation defaults. Python uses four spaces.
- **Prettier** formats supported JavaScript/TypeScript, JSON, CSS, Markdown, and YAML files using `.prettierrc.json`. `.prettierignore` excludes build output, dependency lockfiles, the workbook, and local model/data directories.
- **ESLint** uses the Next.js flat config in `apps/web/eslint.config.mjs`, including the Core Web Vitals and TypeScript rule sets. The flat `eslint-config-prettier` entry is last to disable conflicting formatting rules.
- **Ruff** reads `ruff.toml` for Python linting and formatting. It enables pycodestyle error groups, Pyflakes, import sorting, pyupgrade, and bugbear rules, with Python 3.15 as the target.

These are initial project-wide style choices. Do not apply a mass-format to existing planning documents as part of adding the configuration.

## Static type checks

Static type-check settings for the browser app and API are documented in [`TYPE_CHECK_CONFIGURATION.md`](TYPE_CHECK_CONFIGURATION.md).

## Commands after dependency setup

Run from the repository root after installing the locked dependencies

```powershell
pnpm exec prettier --check .
pnpm exec eslint apps/web
uv run ruff check services/api
uv run ruff format --check services/api
```

For intentional formatting changes, use `pnpm exec prettier --write <paths>` or `uv run ruff format <paths>`. Review the resulting diff before committing. Lint fixes should be applied selectively with `pnpm exec eslint --fix <paths>` or `uv run ruff check --fix <paths>`, followed by the full checks.

## Dependencies and validation status

The config files reference tool packages declared in `package.json` and root `pyproject.toml`, with exact dependency graphs recorded in their lockfiles. Next.js 16 uses the ESLint CLI. Do not rely on the removed `next lint` command.

The configurations are syntactically reviewed, and the tool dependencies are now declared and locked. ESLint, Prettier, and Ruff have not yet run against application source because the scaffold is pending. TypeScript 5.9.3 is used because the current Next.js ESLint configuration supports TypeScript below 6.1. Run the commands after the scaffold and dependencies are installed, then adjust only for verified compatibility issues.

## References

- [Next.js ESLint configuration](https://nextjs.org/docs/app/api-reference/config/eslint)
- [Next.js v16 upgrade guidance](https://nextjs.org/docs/app/guides/upgrading/version-16)
- [Ruff configuration](https://docs.astral.sh/ruff/configuration/)
- [Prettier options](https://prettier.io/docs/options)
- [eslint-config-prettier flat config](https://github.com/prettier/eslint-config-prettier)
