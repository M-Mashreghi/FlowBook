# FlowBook — Claude Code Operating Contract

FlowBook is a market-microstructure research platform. Correct chronology,
source semantics, leakage control, execution realism, and reproducibility matter
more than apparent model performance.

## Source of truth

- Roadmap/contracts: `docs/PROJECT_PHASES_AND_TASKS.md`
- Build order: `docs/PRACTICAL_MVP.md`
- Completion evidence: `docs/AGENT_OUTPUT_CONTRACT.md`
- Data types/semantics: `docs/DATA_CONTRACT.md`
- Reproducibility: `docs/REPRODUCIBILITY.md`

When documents conflict, stop and surface the conflict rather than guessing.

## Default task behavior

1. Run `python scripts/task_context.py <task-id>` before implementation.
2. Treat `Track`, `Expected Outputs`, `Acceptance Tests`, and `Non-Goals` as binding.
3. Explore → plan → implement → adversarially review → strict verify → evidence → state sync → one commit.
4. Do not opportunistically implement downstream tasks.
5. Never mark a task complete without `reports/task_evidence/<task-id>.json`.
6. Never claim a check passed unless the command actually ran and passed.

## Tracks

- `Core MVP`: default build/release path.
- `Validation`: independent portability/validation branch.
- `Scale-up`: larger-source/generalization branch after core works.
- `Optional`: useful comparison only; **never** a Core MVP dependency.

The first end-to-end path is Polymarket. LOBSTER, China A-share, and deep models
must not block the first Polymarket backtest.

## Workflow modes

- `/task <id>` — exactly one task with evidence and one commit.
- `/mvp-run <N>` — next N Core MVP tasks only, maximum 5 per invocation.
- `/autopilot <explicit range>` — bounded explicit task set, any tracks the user explicitly named.
- `/plan-task <id>` — planning only; may inspect future tasks with unmet dependencies.
- `/verify` — strict repo verification; skipped mandatory tools are failures.

## Non-negotiable research invariants

1. A feature at `t` uses only information observable by `t` under the declared clock/ordering policy.
2. Labels may use future information; features may not.
3. Chronological splits are required; purge overlapping label intervals.
4. Preserve source clocks, precision, ordering fields, raw IDs, and event types; never invent sequence numbers.
5. Price-level updates, individual-order messages, and trades are distinct event families.
6. Never silently repair crossed/locked books, sequence gaps, or source anomalies.
7. Touch is not automatically a passive fill; visible depth is finite.
8. Execution chronology is explicit: feature → prediction → decision → send → arrival → fill.
9. Fees, spread, slippage, latency, partial fills, queue assumptions, and impact/capacity assumptions remain explicit.
10. Prediction-market resolution/winner metadata is evaluation-only.
11. Train-only preprocessing/selection; final test data does not choose models, hyperparameters, or thresholds.
12. Reports consume saved artifacts; they do not silently refit/rebacktest while rendering.

## Verification

Task completion requires:

```bash
python scripts/quality_gate.py --mode changed --strict-tools
python scripts/validate_project.py
```

Use the appropriate plan-mode reviewer for data semantics, leakage, execution,
or tests. Resolve every BLOCKER/HIGH finding before completion.

## Git safety

Never force-push, rewrite public history, invent/replace `origin`, stage unrelated
user changes, commit secrets, or commit protected raw/snapshot datasets.

Commit format:

```text
task(<task-id>): <short imperative summary>
```

If push/authentication fails, keep exactly one local task commit, mark push
blocked, report it, and stop.

## Context hygiene

Do not read every design document. `task_context.py` selects the minimum relevant
set. Use read-only plan-mode subagents for broad investigation. Use `/clear`
between unrelated tasks.
