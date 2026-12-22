# Phase 3 Project Initialization Failure and Recovery Review

## Status and scope

Review of failures that can affect repository initialization, developer setup, dependency installation, CI, public Git operations, documentation, and the project tracker. This is an operating/recovery design review, not an application runtime test. No conversation data or external account data is processed by these setup tasks.

Application request, stream, session, and inference failures remain covered by [`FAILURE_RECOVERY.md`](FAILURE_RECOVERY.md) and [`PHASE2_FAILURE_RECOVERY_REVIEW.md`](PHASE2_FAILURE_RECOVERY_REVIEW.md). Those behaviors require implementation and provider/runtime tests later.

## Recovery principles

- Preserve the user’s local changes and commits while diagnosing a failed operation.
- Do not bypass a policy, disable a frozen/locked install, force-push, or silently regenerate a lockfile to make an error disappear.
- Distinguish a failed check from a check that is intentionally skipped because its source scaffold does not exist.
- Retry network operations only after checking whether the first operation succeeded remotely. Verify the resulting branch head before retrying a write.
- Keep recovery logs and tracker evidence free of secrets, conversation content, and unrelated personal data.
- Update the phase task row, progress record, and tracker rollups together, then verify the workbook/archive and local/remote Git heads.

## Failure scenarios and recovery steps

| Failure                                                   | Likely effect                                                             | Recovery                                                                                                                                                                                                                                                                                                                                         | Completion evidence                                                                                                                      |
| --------------------------------------------------------- | ------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------- |
| Wrong or unavailable Node/pnpm/Python/uv version          | Install or checks fail, or run under unsupported versions                 | Inspect resolved executable paths and versions. Activate the repository-pinned runtime, install the pinned package manager/Python through an approved method, then rerun the version checks. Do not bypass workstation execution policy.                                                                                                         | Exact pinned versions are reported before install/check commands run.                                                                    |
| Frozen pnpm or locked uv install fails                    | Dependency graph cannot be reproduced, or package download is interrupted | Check that manifest and lockfile belong to the same branch and use the pinned tool version. Retry transient network failures. If a manifest intentionally changed, review the change and regenerate the matching lockfile in a separate deliberate edit. Do not remove `--frozen-lockfile` or `--locked` from CI.                                | Both installs exit successfully and no unintended manifest/lockfile diff remains.                                                        |
| Package/cache filesystem permission or link error         | uv/pnpm cannot read or write cache/virtual-store data                     | Use a cache directory inside the permitted workspace or uv’s documented copy link mode where needed. Keep credentials and unrelated home-directory data out of the workaround.                                                                                                                                                                   | Re-run the same locked command and record any persistent environment limitation.                                                         |
| GitHub DNS, network, or credential failure during push    | A local commit exists but remote main does not advance                    | Keep the commit and clean working tree. Check GitHub connectivity and authentication, then retry through an authorized route. Before a second write, inspect remote `main` to avoid publishing duplicate or divergent commits. Verify local and remote SHAs match after success. Never force-push.                                               | Remote main contains the intended commit and local `main`/`origin/main` match.                                                           |
| CI job fails                                              | Main or a pull request reports a failed check                             | Read the exact failing job/step and classify it as source/config, dependency, or transient runner/network failure. Reproduce locally where possible, fix the cause, run the relevant check, and push a focused commit. Rerun or await CI and verify the new commit’s result. Do not mark the task complete based on an unrelated green workflow. | Relevant workflow run for the task’s commit concludes successfully, or the blocker is documented with evidence.                          |
| Source-dependent check is skipped                         | Build/type/test has no corresponding app/API/test files to inspect        | Confirm the workflow’s file-existence condition and expected scaffold boundary. Record it as pending/skipped, not passed. Enable and verify it when source is added.                                                                                                                                                                             | CI shows the intended skip, and no product implementation claim is made.                                                                 |
| Documentation link or reference is stale                  | Guidance points to a missing file or outdated platform/security page      | Check local relative paths and verify current official docs before changing version-sensitive advice. Replace the link and record the review date where useful.                                                                                                                                                                                  | Local links resolve and the changed Markdown passes Prettier.                                                                            |
| Tracker edit, workbook ZIP, or summary cache update fails | Workbook may retain stale counts or become unreadable                     | Leave the original workbook untouched until a complete temporary archive has been produced. Validate the XLSX ZIP, target row, formulas, and cached totals before replacing it. If validation fails, preserve the original, discard only the known temporary file, and retry from the original.                                                  | Workbook opens as a ZIP, the task row contains status/evidence, summary formulas exist, and cached values match phase statuses.          |
| Tracker summary looks stale after status change           | Overview/Progress Report display counts that do not match task rows       | Check formula presence and Excel recalculation settings. Verify caches for immediate display. Recalculate/reopen in a spreadsheet engine if available, then compare counts from the phase tabs.                                                                                                                                                  | Total and phase counts match task statuses, including both `Done` and `Complete` labels.                                                 |
| Tool or review output contains sensitive details          | Public issue/log/commit could expose credentials or personal data         | Stop publication. Revoke or rotate exposed credentials, remove the disclosure where possible, and follow incident handling. Treat Git history and platform records as potentially retained; deleting the latest file is not sufficient.                                                                                                          | Credential is revoked/rotated, disclosure response is recorded without repeating the secret, and a clean replacement change is reviewed. |

## Current recovery readiness

- Pinned setup instructions and troubleshooting are recorded in [`LOCAL_DEVELOPMENT_SETUP.md`](LOCAL_DEVELOPMENT_SETUP.md).
- Locked dependency recovery and lockfile rules are in [`DEPENDENCY_MANAGEMENT.md`](DEPENDENCY_MANAGEMENT.md).
- Branch and push safeguards are in [`BRANCH_AND_COMMIT_CONVENTIONS.md`](BRANCH_AND_COMMIT_CONVENTIONS.md).
- The CI workflows are read-only and use pinned actions. Source-dependent checks are gated until their source exists.
- The tracker summaries are formula-backed with automatic recalculation and current cached values. Manual workbook replacement is verified before commit.
- No deployment, provider, account integration, or application runtime is in this review’s scope.

## Remaining limitations

1. The app/API source scaffolds are not present, so request-level failure recovery, reset races, route failures, storage behavior, and runtime security cannot be exercised yet.
2. Root `docs/` Markdown is not yet covered by the automated Prettier path list. Changed docs are checked locally until that CI path is expanded.
3. GitHub and package registries can be unavailable or credentials can expire. The documented recovery keeps local commits intact, but it cannot make an unavailable external service reachable.
4. The tracker has been inspected at the XML/formula level in this environment. A supported spreadsheet application remains the best final visual check after major layout changes.

## Conclusion

**Project initialization can continue.** The current setup has documented recovery paths for common toolchain, dependency, CI, Git, documentation, and tracker failures. No new initialization-level blocker was identified. This does not mean future application failures or provider behavior have been tested.

## Related records

- [`FAILURE_RECOVERY.md`](FAILURE_RECOVERY.md)
- [`PHASE2_FAILURE_RECOVERY_REVIEW.md`](PHASE2_FAILURE_RECOVERY_REVIEW.md)
- [`LOCAL_DEVELOPMENT_SETUP.md`](LOCAL_DEVELOPMENT_SETUP.md)
- [`DEPENDENCY_MANAGEMENT.md`](DEPENDENCY_MANAGEMENT.md)
- [`BRANCH_AND_COMMIT_CONVENTIONS.md`](BRANCH_AND_COMMIT_CONVENTIONS.md)
- [`PHASE3_ACCEPTANCE_CRITERIA.md`](PHASE3_ACCEPTANCE_CRITERIA.md)
