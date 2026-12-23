# A.R.C.H.I.E

**Adaptive Responsive Cognitive Human-centric Intelligent Ecosystem**

A.R.C.H.I.E. is a personal AI assistant project inspired by J.A.R.V.I.S. and F.R.I.D.A.Y. The long-term product scope includes everyday assistance, productivity, voice across supported devices, safe automation, email and messaging help, and software development workflows.

## Project status

🚧 **Development in progress. A.R.C.H.I.E. is not ready for use.**

Product planning, Phase 2 architecture planning, and Phase 3 project initialization are complete. **Phase 4, Core Backend, is underway.** P04-01, P04-02, P04-03, P04-07, and P04-C02 are complete. P04-04 identity modeling and P04-05 ephemeral session lifecycle are complete under the owner-confirmed local-only v0.1 access boundary. P04-06 session authorization and local-origin controls are complete. P04-08 request validation and a 128 KiB total API body limit are enforced at the protected boundary. P04-09 normalized error responses are complete. P04-10 structured logging is complete. P04-11 request correlation IDs is complete. P04-14 repository/service boundaries is complete. P04-17 local API authentication behavior is documented; P04-18 security and recovery review and P04-C03 privacy review are complete for the current local-only boundary. P04-C05 backend acceptance criteria and the current-boundary P04-C04 security review are complete. P04-C06 implementation notes and references are current. P04-C07 current-API recovery behavior and P04-C08 checkpoint evidence are recorded. Phase 4 remains in progress while inference runtime selection and local-model evaluation are pending. Database persistence and remote rate limiting are outside the current v0.1 boundary. Remote sign-in remains deferred. The protected response route delegates to an explicit application service, which remains unconfigured until inference is approved. The API foundation exists, while assistant features remain unimplemented. Architecture and product decisions that require workflow, hardware, provider, deployment, or security evidence remain open and are listed in the project documentation.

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
- [Implementation notes](docs/IMPLEMENTATION_NOTES.md)
- [Security and privacy](docs/SECURITY.md)
- [Decisions](docs/DECISIONS.md)
- [Tasks and progress](docs/PROGRESS.md)
- [Phase 4 checkpoint evidence](docs/PHASE4_COMPLETION_EVIDENCE.md)
- [Local inference evaluation](docs/LOCAL_INFERENCE_EVALUATION.md)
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
- [Phase 3 completion evidence and lessons](docs/PHASE3_COMPLETION_EVIDENCE.md)

## Development

See [Local Development Setup](docs/LOCAL_DEVELOPMENT_SETUP.md) for the supported Windows toolchain, locked dependency installation, available checks, and current local API/web-app setup. Do not put API keys, tokens, credentials, or personal data in the repository. See [`.gitignore`](.gitignore) for excluded local files.

## License

A.R.C.H.I.E. is licensed under the MIT License. See [`LICENSE`](LICENSE). Third-party dependencies and assets may have separate licenses.
