# A.R.C.H.I.E

**Adaptive Responsive Cognitive Human-centric Intelligent Ecosystem**

A.R.C.H.I.E. is a personal AI assistant project inspired by J.A.R.V.I.S. and F.R.I.D.A.Y. The long-term product scope includes everyday assistance, productivity, voice across supported devices, safe automation, email and messaging help, and software development workflows.

## Project status

🚧 **Development in progress. A.R.C.H.I.E. is not ready for use.**

Product planning and Phase 2 architecture planning are complete. The project is now in **Phase 3, project initialization**. The application has not yet been implemented. Architecture decisions that require hardware, provider, deployment, or security evidence remain open and are listed in the project documentation.

The first client is planned as a browser-based web app using a Next.js/React/TypeScript frontend and FastAPI/Python backend. The requirement for online and offline operation is confirmed, while full feature parity has not yet been implemented or validated. No model provider or monthly spending limit has been selected. No external accounts or services are connected.

## Repository metadata

- **Project name:** A.R.C.H.I.E.
- **Expanded name:** Adaptive Responsive Cognitive Human-centric Intelligent Ecosystem
- **Repository:** [`akhilmadhuklkl/A.R.C.H.I.E-Adaptive-Responsive-Cognitive-Human-centric-Intelligent-Ecosystem`](https://github.com/akhilmadhuklkl/A.R.C.H.I.E-Adaptive-Responsive-Cognitive-Human-centric-Intelligent-Ecosystem)
- **Visibility:** Public
- **Default branch:** `main`
- **License:** MIT. See [`LICENSE`](LICENSE) for the terms.

## Guiding principles

- Keep the user in control of consequential actions.
- Protect personal data and use the minimum access needed.
- Make capabilities, data handling, and limitations clear.
- Build in small, reviewable phases.
- Design for accessibility, reliability, and maintainability.
- Do not claim an online/offline capability until it is tested in both modes.

## Planned capabilities

All six areas are required parts of the overall product scope. They will be delivered in phases. The current v0.1 planning boundary is text conversation using active-conversation context, without persistent personal memory, external integrations, or external actions. Later capabilities require their own workflow, permission, privacy, security, and recovery reviews.

## Documentation

- [Product requirements](docs/PRD.md)
- [Software requirements](docs/SRS.md)
- [Roadmap](docs/ROADMAP.md)
- [Use cases](docs/USE_CASES.md)
- [Current tools and integration map](docs/INTEGRATIONS.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Security and privacy](docs/SECURITY.md)
- [Decisions](docs/DECISIONS.md)
- [Tasks and progress](docs/PROGRESS.md)
- [Repository structure](docs/REPOSITORY_STRUCTURE.md)
- [Contributing](CONTRIBUTING.md)
- [Coding agent instructions](AGENTS.md)
- [Branch and commit conventions](docs/BRANCH_AND_COMMIT_CONVENTIONS.md)
- [Environment configuration examples](docs/ENVIRONMENT_CONFIGURATION.md)
- [Local development setup](docs/LOCAL_DEVELOPMENT_SETUP.md)
- [Code quality configuration](docs/CODE_QUALITY_CONFIGURATION.md)
- [Static type-check configuration](docs/TYPE_CHECK_CONFIGURATION.md)
- [Dependency management and lockfiles](docs/DEPENDENCY_MANAGEMENT.md)
- [Project tracker workbook](outputs/archie_project_tracker/ARCHIE_Project_Tracker.xlsx)

## Development

See [Local Development Setup](docs/LOCAL_DEVELOPMENT_SETUP.md) for the supported Windows toolchain, locked dependency installation, available checks, and current scaffold limitations. Do not put API keys, tokens, credentials, or personal data in the repository. See [`.gitignore`](.gitignore) for excluded local files.

## License

A.R.C.H.I.E. is licensed under the MIT License. See [`LICENSE`](LICENSE). Third-party dependencies and assets may have separate licenses.

