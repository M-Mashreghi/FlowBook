---
name: task
description: Execute exactly one FlowBook roadmap task end-to-end with tests, evidence, docs, verification, and one task-scoped commit.
disable-model-invocation: true
allowed-tools: Read Grep Glob Edit Write Bash
---

Execute exactly FlowBook task `$ARGUMENTS`.

## 1. Establish state and enforce dependencies

Run:

```bash
python scripts/task_context.py $ARGUMENTS
git status --short
git branch --show-current
git remote -v
```

`task_context.py` exits non-zero when dependencies are incomplete. Do **not**
bypass this with `--allow-unmet-deps` during implementation/completion.

If unrelated user changes overlap files you need to edit, stop and report the
blocker. Never reset/discard user work.

## 2. Explore, then plan internally

Read only the task-relevant docs selected by `task_context.py`. Treat the task's
`Expected Outputs`, `Acceptance Tests`, and `Non-Goals` as binding. Inspect
adjacent code/tests before creating new abstractions. For non-trivial tasks use
a read-only plan-mode subagent to investigate or design adversarial tests.

## 3. Implement narrowly

- Implement only the requested contract.
- Keep one canonical implementation path; do not create a shadow stack.
- Preserve source semantics, chronology, provenance, and deterministic IDs.
- Add/update deterministic tests and only small legal/synthetic fixtures.
- Include a test that would fail for a plausible wrong implementation.
- Never weaken a test/invariant to make code pass.
- Never fabricate research outputs, source data, timestamps, sequences, fills, or PnL.
- Optional/validation/scale-up work must not become a dependency of Core MVP.

## 4. Adversarial verification

Iterate with the narrowest relevant tests. Before completion run:

```bash
python scripts/quality_gate.py --mode changed --strict-tools
```

For data/book, feature/label/model, execution/backtest, or statistics changes,
invoke the appropriate read-only specialist reviewer. Resolve every BLOCKER/HIGH
finding before completion.

## 5. Record machine-readable completion evidence

Before marking the task done, create its evidence manifest with real outputs and
checks. Replace every illustrative path below with an output that actually exists:

```bash
python scripts/record_task_evidence.py $ARGUMENTS \
  --output src/flowbook/... \
  --output tests/... \
  --check-cmd "python -m pytest tests/..." \
  --check-cmd "python scripts/quality_gate.py --mode changed --strict-tools" \
  --review "leakage-auditor: no BLOCKER/HIGH findings"
```

Include known limitations with repeated `--limitation` arguments. Do not record a
check that was not actually run and passed.

## 6. Synchronize task state

Determine whether an existing `origin` is configured, then synchronize both
ledgers:

```bash
# when origin exists and will be pushed
python scripts/set_task_state.py $ARGUMENTS done --github verified

# when no origin exists
python scripts/set_task_state.py $ARGUMENTS done --github local-only
```

The validator requires the evidence manifest before a completed state is valid.
The progress summary is regenerated automatically.

## 7. Commit safely

Run:

```bash
git diff --check
git status --short
git diff --stat
python scripts/validate_project.py
```

Stage only task-related files including its evidence manifest and synchronized
ledgers. Commit exactly once:

```text
task($ARGUMENTS): <short imperative summary>
```

If an existing `origin` is configured, push and verify upstream matches local
HEAD. Never create/replace a remote. If push fails, change only the task state to
blocked, amend the same task commit, report the blocker, and stop.

## 8. Finish with evidence

Report:
- track and task,
- files changed,
- outputs produced,
- exact tests/checks and results,
- adversarial reviewer result,
- evidence manifest path,
- commit hash,
- push state,
- limitations/deferred work.

Do not start the next task.
