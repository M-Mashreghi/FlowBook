---
name: verify
description: Run strict FlowBook quality gates and task-sensitive integrity checks before a commit or completion claim.
allowed-tools: Bash Read Grep Glob
---

Verify the current change; do not edit implementation files.

1. Inspect:
   ```bash
   git status --short
   git diff --stat
   git diff --check
   ```
2. Run strict mandatory tooling:
   ```bash
   python scripts/validate_project.py
   python scripts/quality_gate.py --mode repo --strict-tools
   ```
3. Infer touched research surfaces from `git diff --name-only` and audit:
   - data/book: source schema, quantization, sequence/gap, crossed/locked behavior,
   - features/labels/splits: causality, future-field blacklist, purge/embargo,
   - models/calibration: train-only preprocessing/selection and untouched test,
   - execution/backtest: timeline, venue-aware fees, latency, depth, partial/queue fills,
   - statistics/reporting: uncertainty, selection disclosure, no cherry-picking.
4. Confirm required task outputs/acceptance tests exist when verifying an active roadmap task.
5. Report command evidence and blockers. A mandatory skipped tool is a failure in strict mode.

Do not call a task complete if a blocking check failed, acceptance evidence is
missing, or a HIGH/BLOCKER reviewer finding remains unresolved.
