# Browser UI and Backend Framework Options

## Confirmed constraints

- Initial client: browser-based web app.
- UI should support a distinctive, creative design.
- Streamlit is explicitly excluded.
- A.R.C.H.I.E. must ultimately provide feature parity online and offline.
- Native Windows is not needed for the initial client.
- No framework, provider, or paid service is selected yet.

## Frontend options

| Option | Current official reference checked 2026-12-20 | Strengths to evaluate | Trade-offs to evaluate |
|---|---|---|---|
| Next.js with React | [Next.js release blog](https://nextjs.org/blog), [App Router docs](https://nextjs.org/docs/app), [React versions](https://react.dev/versions). Official pages surfaced Next.js 16.5 and React 19.3 release information during this review. | Large ecosystem, flexible UI composition, server/client rendering options, route handlers, broad hiring and component-library availability. | More framework concepts and server/cache behavior to understand. Offline model inference and local data still require deliberate architecture. |
| SvelteKit with Svelte | [SvelteKit 3 announcement](https://svelte.dev/blog/sveltekit-3-is-here), [SvelteKit package/release](https://www.npmjs.com/package/@sveltejs/kit). Official materials surfaced SvelteKit 3. | Component-oriented UI, full-stack routes, smaller framework surface to assess for a highly customized interface. | Smaller ecosystem and fewer ready-made integrations/components than React in some areas. Check libraries and support before selecting. |
| React with a lighter web build tool | [React versions](https://react.dev/versions). | UI flexibility with direct control over client behavior and offline caching. | Routing, server API, security boundaries, and backend must be selected separately. |

Version numbers are a point-in-time check, not a commitment to use a bleeding-edge release. Use the latest stable versions supported by the chosen dependencies when implementation starts, and avoid canary/experimental dependencies for core behavior unless specifically justified.

## Backend options

| Option | Current official reference checked 2026-12-20 | Strengths to evaluate | Trade-offs to evaluate |
|---|---|---|---|
| Next.js server routes with TypeScript | [Next.js App Router](https://nextjs.org/docs/app) | One language and repository for UI and request handling, with server-only credential handling possible. | Must verify runtime/deployment support for local inference and offline use. A hosted server cannot serve as the offline model by itself. |
| FastAPI with Python | [FastAPI release notes](https://fastapi.tiangolo.com/release-notes/). The official release page showed 0.168.3 dated 2026-12-17 during this review. | Separate, typed API boundary; Python ecosystem can be useful for local model and inference libraries. | Adds a second language/service boundary, deployment and security work, and does not itself make inference offline. |
| Node.js API service with a separate frontend | [Node.js releases](https://nodejs.org/en/about/previous-releases) and the selected framework's official docs. | TypeScript can be shared across browser and server; service boundary can be independently deployed. | Adds deployment and API surface compared with a single framework; local inference still needs a compatible local runtime. |

## Initial assessment

A creative browser UI is compatible with either Next.js/React or SvelteKit. A separate Python/FastAPI backend may be useful if local-model tooling becomes central, while a single TypeScript stack may reduce language and service overhead. The confirmed offline feature-parity requirement is the strongest architecture constraint. It must be validated against browser model runtimes, device resources, local data needs, and service-specific workflows before selecting the framework.

Do not select a framework solely because it has the newest major version. Compare accessibility, UI flexibility, offline/local inference support, security maintenance, ecosystem maturity, deployment options, cost, and later mobile reuse. Streamlit is excluded from consideration.

## Questions for implementation planning

- Should the first implementation optimize for rich custom UI and one TypeScript stack, or separate the browser UI from a Python API that may support local inference?
- What offline model response quality and latency are acceptable on the current Windows computer?
- Which browser support target should guide framework and offline API choices?
- What dependency update and security review cadence will keep the stack current after launch?


## Phase 2 selection

The project selected Next.js with React and TypeScript for the browser UI and FastAPI with Python for the backend API/local orchestration. See [`STACK_DECISION.md`](STACK_DECISION.md) for rationale, deployment boundaries, and the offline parity constraint.
