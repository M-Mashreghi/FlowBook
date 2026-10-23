
# Git & GitHub Workflow

Every completed task produces one commit and one verified push.

## Start

```bash
git status --short
git branch --show-current
git remote -v
python scripts/git_preflight.py commit
```

`scripts/git_preflight.py` is read-only: it reports branch, `origin`, upstream
and ahead/behind, and exits non-zero with a `[BLOCKED]` reason when a stage is
unsafe. It never adds or changes a remote and never pushes. Stages:

- `commit` — blocks on a detached HEAD.
- `push` — also blocks when there is no `origin` (record `local-only`), the
  working tree is dirty, or the branch is behind its upstream.
- `verify` — also blocks unless local `HEAD` equals the upstream commit.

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
python scripts/git_preflight.py push
git push
python scripts/git_preflight.py verify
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
