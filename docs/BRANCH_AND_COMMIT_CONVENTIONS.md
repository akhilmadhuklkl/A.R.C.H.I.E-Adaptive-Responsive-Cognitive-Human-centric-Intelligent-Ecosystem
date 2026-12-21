# Branch and Commit Conventions

## Branches

- `main` is the default branch and should remain buildable once automated checks are available.
- Use short-lived branches for independent contributor work and multi-commit changes.
- Use `feature/<short-description>` for product capabilities, `fix/<short-description>` for defects, and `docs/<short-description>` for documentation-only work.
- AI coding agents creating a branch use the `codex/` prefix, for example `codex/add-api-health-route`.
- Use lowercase kebab-case after the prefix. Keep the name short and focused on one outcome.
- The project owner may request a completed, focused task to be committed directly to `main`. Follow that explicit workflow when the worktree is clean and the task is authorized. For external contributions, use a pull request so the owner can review and merge the change.
- Do not force-push `main`, rewrite published history, or delete another contributor’s branch without explicit authorization.

## Commits

Use a concise Conventional Commit-style subject

```text
<type>(optional-scope): imperative summary
```

Examples

```text
docs(p03-06): define branch and commit conventions
feat(web): add conversation composer
fix(api): preserve route on retry
test(api): cover expired conversation sessions
chore(deps): refresh frontend lockfile
```

Use these types consistently

- `feat` for user-visible capability
- `fix` for a defect correction
- `docs` for documentation
- `test` for test-only changes
- `refactor` for behavior-preserving code structure changes
- `build` for build tooling or packaging
- `ci` for continuous integration workflows
- `chore` for maintenance that does not fit the other types

Keep each commit focused. Include the relevant tracker task ID in the scope when a commit maps to one project task. Do not combine unrelated changes or commit secrets, generated runtime data, or local files. Stage only files that belong to the intended task.

## Task completion and push

- Before committing, review `git status` and the staged diff. Run relevant checks and report checks that could not run.
- Update the matching project tracker row, workbook summaries, and `docs/PROGRESS.md` when a task is complete.
- Make one coherent commit for each completed task when that matches the owner’s workflow.
- Push only to the intended repository and branch. Confirm the result with Git. Never use force-push to resolve an ordinary push rejection.
- If a push is rejected, inspect the remote and reconcile changes without discarding work. Report any unresolved network or permission issue accurately.
- Releases and version tags are created only as a separate, explicitly planned release task.
