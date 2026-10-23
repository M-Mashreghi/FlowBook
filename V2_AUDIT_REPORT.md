# FlowBook V2 — Audit & Readiness Report

## Status

V2 is designed for bounded Claude Code / vibe-coding execution with a protected
Core MVP path and machine-checkable task completion evidence.

## Roadmap integrity

- Total tasks: **104**
- Core MVP: **98**
- Validation: **1**
- Scale-up: **3**
- Optional: **2**
- Dependency cycles: **0**
- Core MVP dependencies on non-core branches: **0**
- First Core task: **1.1**
- Core backtest target `6.13` does **not** depend on LOBSTER, China A-share, CNN,
  LSTM, or Transformer tasks.

## Major V2 corrections

1. Polymarket is the actual first end-to-end path.
2. `BookLevelUpdate` is distinct from individual order messages.
3. Per-clock timestamp precision/provenance is explicit.
4. Order-book prices require deterministic tick/decimal quantization.
5. Optional deep models cannot block execution/backtest/reporting.
6. Venue/category/effective-date fee schedules replace a universal flat-bps assumption.
7. Execution policy dependencies include fee, shortfall, queue/fill sensitivity,
   adverse selection, and size caps.
8. Shared prediction metrics exist before model selection/evaluation.
9. Every task has expected outputs, acceptance tests, non-goals, and a track.
10. Completed tasks require `reports/task_evidence/<id>.json`.
11. Dependency violations hard-fail instead of only printing a warning.
12. Progress summary is generated from task state.
13. Reviewer agents are plan/read-only mode.
14. Bash protected-path mutations are guarded in addition to Edit/Write.
15. CI and task completion use the same strict quality gate.

## Self-tests performed in this package build

Passed:

```text
python scripts/validate_project.py
python -m compileall -q src scripts tests
python -m pytest -q
python scripts/bootstrap.py --no-git-init --skip-install
```

The repository contains regression tests for:

- acyclic task graph,
- Core MVP track isolation,
- generated dependency view synchronization,
- progress-summary recomputation,
- hard failure on unmet dependencies,
- protected Bash mutation,
- Core backtest closure excluding non-core branches.

A temporary-copy state-transition dry run also verified:

```text
record evidence → mark Task 1.1 done → regenerate progress → validate → reopen task
```

## Environment limitation during this package audit

Ruff and Mypy were not installed in the build container, and network package
installation was unavailable. Therefore their actual binaries could not be run
here. V2 intentionally makes them **mandatory in strict mode**; `bootstrap.py`
installs the `dev` extras on a normal connected machine and Claude task
completion/CI then fails if either tool is missing.

## Recommended first session

```text
/status
/plan-task 1.1
/task 1.1
```

Then review the first commit/evidence file and continue with:

```text
/mvp-run 3
```

Keep autonomous batches small; use another `/mvp-run` after reviewing the
previous evidence and commits.
