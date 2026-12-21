# Repository Folder Structure

## Status and intent

This is the Phase 3 structure for a small monorepo containing the browser client and one FastAPI service. It is a folder convention, not a commitment to multiple deployable microservices. The layout supports the selected stack while keeping v0.1 boundaries explicit. Create directories when the related implementation task begins instead of committing empty placeholders.

## Proposed structure

```text
A.R.C.H.I.E/
├── .github/
│   ├── ISSUE_TEMPLATE/          # Bug and feature request forms
│   ├── workflows/               # CI checks added in Phase 3
│   └── pull_request_template.md
├── apps/
│   └── web/                     # Next.js browser experience
│       ├── .env.example         # Non-secret public development settings
│       ├── eslint.config.mjs    # Next.js ESLint flat config
│       ├── tsconfig.json        # Strict frontend type-check configuration
│       ├── public/              # Public static assets only
│       ├── src/
│       │   ├── app/             # Routes, layouts, loading/error boundaries
│       │   ├── components/      # Reusable UI components
│       │   ├── features/        # User-facing feature modules
│       │   ├── lib/             # Browser-safe helpers and API client boundary
│       │   └── styles/          # Global styles and design tokens
│       └── tests/               # Frontend unit/component tests
├── services/
│   └── api/                     # FastAPI service, one process boundary initially
│       ├── .env.example         # Non-secret local API settings
│       ├── src/archie_api/
│       │   ├── api/             # Versioned route registration and handlers
│       │   ├── core/            # Settings, errors, and cross-cutting policy
│       │   ├── schemas/         # Request/response models
│       │   ├── conversation/    # Ephemeral v0.1 session/context behavior
│       │   └── inference/       # Provider-neutral contract and adapters
│       └── tests/               # API, unit, and contract tests
├── packages/
│   └── api-client/              # Generated TypeScript client, only after contract stabilizes
├── tests/
│   └── e2e/                     # Playwright end-to-end browser tests
├── scripts/                     # Small repeatable developer/maintenance commands
├── docs/                        # Product, architecture, and contributor documentation
├── outputs/                     # Project tracker and explicitly intended artifacts
├── .editorconfig
├── .prettierignore
├── .prettierrc.json
├── ruff.toml
├── pyrightconfig.json           # Strict Python API type-check configuration
├── .gitignore
├── .node-version
├── .python-version
├── LICENSE
├── README.md
├── package.json                 # pnpm workspace scripts and shared frontend tools
├── pnpm-workspace.yaml          # pnpm workspace membership
├── pnpm-lock.yaml               # Locked JavaScript dependency graph
├── pyproject.toml               # Python workspace configuration
└── uv.lock                      # Python dependency lockfile
```

Use the root `pyproject.toml` and `uv.lock` as the authoritative Python workspace files for the initial monorepo. Keep API-specific source under `services/api`. If later evidence shows a separate Python project is needed, record the reason before introducing another lockfile.

## Ownership boundaries

- `apps/web` contains presentation and browser-safe behavior. It must not contain model-provider secrets, direct provider credentials, or trusted authorization decisions.
- `services/api` validates requests, sessions, capabilities, and route policy. It owns server-side credentials and provider adapters when such providers are approved.
- The API contract is the source of truth for request and response shapes. Generate `packages/api-client` only after the OpenAPI contract is stable and generated output can be checked in CI.
- `tests/e2e` covers browser/API user flows. Unit tests stay near or within their owning app/service.
- `docs` contains design and operating guidance. `outputs` is for intentional project artifacts such as the workbook, not runtime data, logs, credentials, or user conversations.
- Do not add a persistent database or conversation store for v0.1. Ephemeral session state and reset behavior must follow the approved architecture and be verified.

## Deferred directories

Do not create `apps/mobile`, wearable clients, separate tool services, or an agent-orchestration service in this initialization task. Add them only in their planned phase after their workflow, trust boundary, and permission design are approved. The overall product still retains its required future agentic multi-agent direction.

## Naming and dependency rules

- Use lowercase kebab-case for new path names, except framework-conventional names such as `page.tsx`, `route.ts`, or `__init__.py`.
- Keep the web app dependent on a typed API client/contract rather than importing Python implementation details.
- Keep the API provider-neutral above the adapter boundary. Do not import provider SDKs in route handlers.
- Share formatting, scripts, and dependency versions through the root workspace only when tools support the arrangement cleanly.
- Keep tests and fixtures synthetic and non-sensitive. Never commit local databases, model weights, conversation logs, or credentials.

## Validation for this structure decision

The structure is acceptable when the initial scaffold can place the Next.js app and FastAPI API in their owning directories, run each independently in development, run their checks from documented commands, and package them without exposing secrets or adding persistent conversation storage. The actual scaffold and clean-clone verification belong to subsequent Phase 3 tasks.

## Related records

- [`STACK_DECISION.md`](STACK_DECISION.md)
- [`MODULE_RESPONSIBILITIES.md`](MODULE_RESPONSIBILITIES.md)
- [`SYSTEM_CONTEXT.md`](SYSTEM_CONTEXT.md)
- [`PHASE2_ACCEPTANCE_CRITERIA.md`](PHASE2_ACCEPTANCE_CRITERIA.md)
