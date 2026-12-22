# Phase 3 Project Initialization Privacy Review

## Status and scope

Review of the Phase 3 repository, developer setup, dependency manifests, project tracker, and GitHub Actions configuration as of 2026-12-22. This is a project-initialization privacy assessment, not a legal review, application audit, or approval to process personal conversations. It revisits the Phase 2 architecture review for changes introduced by initialization work.

No A.R.C.H.I.E. application source currently collects, stores, or transmits conversation content. The environment templates are placeholders and are not consumed by runtime code. No model provider, account integration, database, telemetry service, or remote application deployment is configured.

## Data and processing introduced by Phase 3

| Data or activity                                       | Phase 3 use                                                        | External boundary and retention                                                                                                                                                                                                                     | Assessment and controls                                                                                                                                                                                                                                                         |
| ------------------------------------------------------ | ------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Public repository files and commits                    | Store documentation, manifests, workflows, and tracker status      | GitHub receives and retains public content and commit metadata according to repository/platform behavior. Published history is not a reliable deletion mechanism.                                                                                   | Low incremental privacy impact because the intended material is public project documentation. Never commit personal conversations, private records, credentials, or secrets. Treat any accidental exposure as a credential/data incident and rotate or revoke affected secrets. |
| GitHub Actions source and workflow metadata            | Run install, formatting, lint, and gated source checks on push/PR  | GitHub-hosted runners and Actions retain run metadata and logs under platform behavior/settings. Workflows have `contents: read`; checkout does not persist a Git credential.                                                                       | Workflows do not need personal conversation data or write access. Keep logs content-free and review any new action permissions before adding them.                                                                                                                              |
| Dependency manifests, lockfiles, and package downloads | Resolve and install pinned JavaScript and Python tools             | npm/PyPI and configured package sources receive package requests and ordinary network metadata. GitHub dependency caches may retain package artifacts. The clean-clone test also retrieved the public repository and official Node container image. | Requests contain project/package metadata, not assistant prompts. Keep registries and source URLs explicit, review lockfile changes, and do not pass user data through install hooks or CI commands. Reassess if private registries or proprietary package sources are added.   |
| Project tracker and public issue templates             | Track task status and gather bug/feature reports                   | Workbook and issue content are public on this repository. GitHub issue reports may be retained in public repository history.                                                                                                                        | The workbook records project tasks and confirmed product direction, not account credentials or private user records. Issue forms instruct reporters to omit sensitive data. Do not solicit conversation transcripts or personal screenshots in public issues.                   |
| Local environment templates and developer setup        | Show non-secret development configuration                          | `.env.example` files are public; local `.env` files are ignored by Git. Runtime does not currently read these values.                                                                                                                               | Current examples contain loopback URLs and non-secret settings only. Keep secrets and private endpoints out of examples and `NEXT_PUBLIC_*` values. Validate actual config handling when scaffolding is implemented.                                                            |
| Disposable clean-clone verification                    | Install dependencies and run checks in an isolated Linux container | Public source and package metadata were fetched from GitHub, Docker Hub, npm, Astral/uv, and Python package sources. Container was disposable.                                                                                                      | No conversation, account, or personal user data was supplied. Avoid mounting private data or host credentials in future validation containers.                                                                                                                                  |

## Consent, access, and minimization

- Phase 3 tooling acts on the public project repository and package metadata only. It does not request consent to access personal accounts because no account connector or application integration is active.
- Repository and workflow permissions are limited to read-only contents for CI. Do not add secrets or broader permissions unless a later task documents why they are needed and reviews the exposure.
- Keep test inputs synthetic. Do not place real prompts, conversation transcripts, messages, calendar data, health/activity data, purchase data, or credentials in issues, commits, screenshots, or logs.
- `README.md`, docs, and the tracker are public project artifacts. Review new content for identifying or sensitive details before committing.

## Retention and deletion boundaries

- Git commits and public issue discussions may remain accessible through repository history or platform records. Deleting a current file does not guarantee removal of previously published content. Prevent sensitive data from entering the repository in the first place.
- CI job workspaces are temporary, while run metadata/log retention follows GitHub settings and policy. Avoid echoing environment values or private data into logs.
- Dependency and container caches contain software artifacts, not conversation content under the current workflow. Revisit this assessment if cache keys or artifacts ever include generated user data.
- Local `.env` files and developer caches are ignored, but ignore rules do not erase data already committed or uploaded. If a secret is exposed, revoke/rotate it and follow incident response rather than relying on deletion from the latest tree.
- Application conversation retention and deletion are unchanged from Phase 2: no application exists yet, and future active context is intended to be ephemeral. Provider, browser, operating-system, network, and local-model retention require separate review before real personal data is processed.

## Findings and required follow-up

**Current Phase 3 privacy impact is low and bounded to public project metadata and ordinary dependency/build traffic. No new personal-data collection or application data flow was introduced.** Existing controls are proportionate for initialization: public repository scope, secret-ignore patterns, non-secret environment examples, read-only CI permissions, disabled credential persistence for checkout, and issue-form warnings.

This conclusion depends on the present scope. Reopen the review before adding hosted inference, local-model telemetry, analytics, authentication, a database, user accounts, private registries, deployment secrets, persistent memory, voice recordings, external integrations, cross-device synchronization, or agents that receive user context. Provider and service privacy reviews are required before those data flows are enabled.

## References

- [`PHASE2_PRIVACY_REVIEW.md`](PHASE2_PRIVACY_REVIEW.md)
- [`SECURITY.md`](SECURITY.md)
- [`CONFIGURATION_SECRETS.md`](CONFIGURATION_SECRETS.md)
- [`ENVIRONMENT_CONFIGURATION.md`](ENVIRONMENT_CONFIGURATION.md)
- [`PHASE3_SCOPE_REVIEW.md`](PHASE3_SCOPE_REVIEW.md)
