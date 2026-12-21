# Contributing to A.R.C.H.I.E.

A.R.C.H.I.E. is a personal AI assistant project in active development. Product planning and initial architecture planning are complete, while the application itself is still being initialized. Interfaces and design decisions may change.

## Before proposing a change

- Read the [README](README.md), [repository structure](docs/REPOSITORY_STRUCTURE.md), [stack decision](docs/STACK_DECISION.md), and [security and privacy guidance](docs/SECURITY.md).
- Check the [product requirements](docs/PRD.md), [software requirements](docs/SRS.md), [architecture decisions](docs/DECISIONS.md), and [project tracker](outputs/archie_project_tracker/ARCHIE_Project_Tracker.xlsx) for current scope and known work.
- For a substantial or user-visible change, open an issue first to discuss the goal, scope, data access, and acceptance evidence. A discussion does not approve account access, paid services, or external actions.

## Scope and privacy

- Keep all six required product capability areas in the long-term scope.
- Keep v0.1 limited to active-conversation text without app-managed persistent personal memory, external integrations, external actions, or agent orchestration. Later phases need their own reviewed scope and permissions.
- Treat online/offline feature parity as a requirement that needs implementation evidence. Do not describe it as working until the supported capabilities have passed tests in both modes.
- Do not submit real personal data to an unselected model provider or include personal content in issues, pull requests, logs, or test fixtures.
- Never commit credentials, tokens, generated model weights, local databases, or runtime conversation data.

## Pull request expectations

- Follow the [branch and commit conventions](docs/BRANCH_AND_COMMIT_CONVENTIONS.md).

- Keep changes focused and explain the user or maintenance problem they solve.
- Include relevant tests and documentation. Follow the [code formatting and lint guidance](docs/CODE_QUALITY_CONFIGURATION.md), and state the commands run and their results.
- Link the project task or issue and update the tracker and `docs/PROGRESS.md` when a project task is completed.
- Call out architecture changes, new dependencies, data retention, external network calls, security assumptions, and unverified behavior.
- Check that the change follows the MIT License for this repository and preserves applicable third-party notices and license terms.

## Development setup

See the [local development prerequisites](docs/LOCAL_DEVELOPMENT_SETUP.md). The application scaffold is not yet available, so setup and validation commands will continue to expand as Phase 3 work progresses.

## License

Contributions to this repository are offered under its [MIT License](LICENSE), subject to any applicable rights and license terms for third-party materials included in a contribution.
