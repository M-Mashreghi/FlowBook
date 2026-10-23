
# Git & GitHub Workflow

Every completed task produces one commit and one verified push.

## Start

```bash
git status --short
git branch --show-current
git remote -v
```

## Validate

Run:
- task tests,
- integrity/leakage checks,
- docs update,
- `git diff --check`.

Stage only task files.

## Commit

```text
task(<task-id>): <short imperative summary>
```

## Push / Verify

```bash
git push
git status -sb
git rev-parse HEAD
git rev-parse @{u}
```

If push/auth fails:
- keep local commit,
- mark `[!]`,
- report,
- stop.

Never force-push.
