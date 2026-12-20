# Initial Web and Backend Stack Decision

## Status

**Selected for the Phase 2 architecture baseline.** Recheck stable versions and security advisories before implementation begins. This decision selects frameworks, not a hosting provider or paid plan.

## Selected stack

| Layer | Choice | Version information checked 2026-12-20 |
|---|---|---|
| Browser UI and web application framework | Next.js with React and TypeScript | Next.js 16.5 release series and React 19.3 release series are current stable lines shown by official release information. Pin exact compatible stable patch versions when initializing the project. |
| Backend API and local orchestration | FastAPI with Python | FastAPI 0.168.3 appeared as the latest official release in the release notes during this review. Recheck package metadata and security advisories before installation. |

Streamlit is explicitly excluded. Native Windows is not part of the initial client plan.

## Why this combination

- Next.js and React provide a widely adopted, actively released ecosystem for a distinctive browser UI and structured application routing. The Next.js repository reports more than 143,000 GitHub stars, while React reports more than 251,000, as an imperfect but visible ecosystem-interest signal.
- FastAPI is actively released and provides a separate typed HTTP API boundary. Python is useful to evaluate for local model runtimes and inference libraries, which may be important for offline capability.
- Separating the browser interface from the inference/API layer keeps UI design independent from local-versus-hosted inference choices.
- “Trending” is not enough to select a production stack by itself. Stable releases, compatibility, security maintenance, accessibility, offline feasibility, and supportability are also part of this decision.

## Required architecture constraint

This stack does not automatically provide full online/offline feature parity. A browser UI still needs a local inference path and local data for offline operation. A FastAPI service can run locally on the computer or be deployed remotely, but a remote-only instance is unreachable without internet. The implementation must choose and test how the browser reaches a local service while offline, how local model/runtime requirements are installed and updated, and how requests are prevented from silently switching to online processing.

Do not mark offline feature parity as implemented until every in-scope feature has an offline design and passes offline tests. Live third-party data and external actions remain unavailable without connectivity unless a separately designed, authorized local/cached behavior exists.

## Deployment remains open

- Browser app delivery may be remote, locally hosted, or packaged as an installable web app. No hosting provider is selected.
- FastAPI may run locally for offline inference, remotely for online features, or in both modes after local/remote boundaries are designed.
- No model provider, local inference engine, storage system, authentication scheme, or paid service is selected by this stack decision.
- No monthly spending limit is set. This does not authorize unlimited spending. Discuss a limit before enabling paid services.

## Version and maintenance policy

Use supported stable releases and lock exact versions during project setup. Avoid canary, experimental, or prerelease packages for core behavior unless a written architecture decision justifies them. Review framework and dependency security advisories regularly, update deliberately, and rerun tests after upgrades. Recheck versions at implementation start because releases can change.

## Sources checked

- [Next.js release blog](https://nextjs.org/blog)
- [React versions and releases](https://react.dev/versions)
- [FastAPI release notes](https://fastapi.tiangolo.com/release-notes/)
- [Next.js GitHub repository](https://github.com/vercel/next.js)
- [React GitHub repository](https://github.com/facebook/react)
- [FastAPI GitHub repository](https://github.com/fastapi/fastapi)
