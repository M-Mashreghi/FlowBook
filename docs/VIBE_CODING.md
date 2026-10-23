# FlowBook — Advanced Vibe Coding Guide V2

This repository is set up so Claude Code behaves like a bounded engineering and
research agent rather than a free-form code generator.

## 1. Bootstrap once

From the unzipped repository root:

```bash
python scripts/bootstrap.py
```

This installs development tooling, runs the strict quality gate, and may
initialize a local Git repository. It never creates/replaces a remote.

Then start Claude Code:

```bash
claude
```

## 2. Best default workflow

Start with:

```text
/status
/plan-task 1.1
/task 1.1
```

After reviewing the first commits, use bounded core automation:

```text
/mvp-run 3
```

`/mvp-run` executes only the next dependency-ready **Core MVP** tasks and is
hard-capped at five tasks per invocation. It cannot pull LOBSTER, China A-share,
or optional deep models into the core path.

## 3. When to use each workflow

### `/status`
Shows progress and the next dependency-ready Core MVP task by default.

### `/plan-task <id>`
Investigates a task and produces a plan. It may inspect future tasks even when
dependencies are incomplete, but it cannot complete them.

### `/task <id>`
One atomic task: implementation → acceptance tests → reviewer → strict gate →
evidence manifest → synchronized task state → one commit → optional push.

### `/mvp-run <N>`
Recommended autonomous mode. Executes the next 1–5 Core MVP tasks only.

### `/autopilot <explicit range>`
Use when you deliberately want a known range, including validation/scale-up/
optional work. It never expands the range on its own.

### `/verify`
Runs strict validation/lint/format/type/tests. Missing Ruff/Mypy is a failure in
strict mode rather than a silent skip.

### `/audit-research-integrity`
Adversarially looks for leakage, source-semantic loss, optimistic fills/costs,
and unsupported claims.

### `/spec-to-task <idea>`
Turns a vague idea into a task proposal. It should specify a track, outputs,
acceptance tests, non-goals, dependencies, and integrity risks before coding.

## 4. Completion is evidence-based

Every completed task has:

```text
reports/task_evidence/<task-id>.json
```

The manifest records real output paths, exact passed checks, reviewer results,
and known limitations. `validate_project.py` rejects a completed task with no
evidence file.

## 5. Core build path

The authoritative order is:

```text
Synthetic fixtures
→ Polymarket L2/trades
→ canonical snapshots + book-level events
→ book reconstruction/validation
→ causal features/labels/splits
→ transparent models + calibration
→ execution/fills/venue-aware fees
→ deterministic replay/backtests
→ robustness/report/dashboard/release
```

Branches:

```text
Core MVP ──┬─ LOBSTER validation
           ├─ China A-share scale-up
           └─ optional deep models
```

Branches may consume core interfaces but never block them.

## 6. Prompt patterns

Good:

```text
/plan-task 2.9
Pay special attention to Polymarket price-level updates. Show tests that would
fail if they were incorrectly converted into individual order messages.
```

Good:

```text
/mvp-run 3
```

Good:

```text
/spec-to-task Add a stronger OFI feature using multiple depth levels, but keep it
causal and evaluate it on the existing untouched split.
```

Avoid:

```text
finish the whole project autonomously
```

Large unreviewed batches make research errors compound. Use small verified
batches and inspect evidence/commits between them.

## 7. Manual checkpoints worth reviewing

Review before continuing when Claude changes:

- source timestamp/sequence semantics,
- canonical data/event types,
- label horizon or split policy,
- fee/fill/queue assumptions,
- final-test/model-selection policy,
- dataset/license assumptions,
- any interface used by many downstream tasks.
