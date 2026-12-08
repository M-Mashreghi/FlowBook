# FlowBook — Limit Order Book, Order Flow & Execution Intelligence Engine

FlowBook is a market-microstructure research platform for studying whether
limit-order-book and order-flow information can predict short-horizon market
states and improve execution **after realistic spread, fee, latency, and fill
assumptions**.

The central question is:

> Can order-book dynamics provide economically useful short-horizon information,
> and can that information improve execution quality after realistic trading
> frictions?

This is not a "57% direction accuracy = profitable" project.

## Status

**Work in progress: 3 of 104 roadmap tasks are done.** FlowBook doesn't produce
any research results yet.

| Phase 1 task | What it adds | State |
|---|---|---|
| 1.1 | Package scaffold, `flowbook` CLI, repository quality gate | done |
| 1.2 | Read-only Git preflight for the one-commit-per-task workflow | done |
| 1.3 | Typed YAML config loader with reference resolution | done |
| 1.4 → 13.x | Dataset manifests, source adapters, book reconstruction, features, labels, splits, models, calibration, execution simulator, backtests, dashboard | planned, not implemented |

Most `src/flowbook/` subpackages (`book`, `features`, `models`, `execution`,
`backtest`, `dashboard`, …) are still placeholders. **There are no model,
forecast, or backtest results yet**, and this README contains no performance
numbers. Run `python scripts/project_status.py` to see live progress against
[`docs/TASKS.md`](docs/TASKS.md).

## Quick start

Requires Python 3.11+.

```bash
python -m venv .venv
# Windows: .venv\Scriptsctivate    Linux/macOS: source .venv/bin/activate
python -m pip install -e ".[dev]"

flowbook version          # prints the installed version
make test                 # python -m pytest
make check                # python scripts/quality_gate.py --mode repo --strict-tools
make status               # python scripts/project_status.py
```

Optional extras: `.[boosting]` (LightGBM/XGBoost) and `.[deep]` (PyTorch). The
current code doesn't need either of them.

## What works today

**Typed research configs.** `flowbook.config.load_research_config` loads a
research YAML file, rejects duplicate keys and unknown fields, resolves every
referenced config against the project root (never the current working
directory), validates each one into a typed pydantic model, and checks the
cross-references between them:

```python
from flowbook.config import load_research_config

r = load_research_config("configs/research/polymarket_mvp.yaml")
print(r.config.name)                 # polymarket_mvp
print(r.paths["dataset_config"])     # .../configs/datasets/polymarket_btc_l2.yaml
print(type(r.execution).__name__)    # ExecutionConfig
```

**Read-only Git preflight.** `scripts/git_preflight.py {commit,push,verify}`
inspects the branch, remotes, upstream, and working tree, and reports whether a
task commit, push, or post-push check is safe. It never changes Git state.

**Quality gate and roadmap tooling.** `scripts/quality_gate.py` runs the
project-structure check, compile, ruff lint and format, mypy, pytest, and
`git diff --check`. With `--strict-tools`, a missing tool counts as a failure.
`scripts/project_status.py` and `scripts/task_context.py` read the roadmap.

## Current verification results

These are the real outputs of the commands below, run on 2026-12-08 on Windows 11
with Python 3.11.9 in a fresh virtual environment (`pip install -e ".[dev]"`).

```text
$ flowbook version
0.1.0
```

```text
$ python -m pytest
........................................                                 [100%]
40 passed in 6.16s
```

```text
$ python scripts/quality_gate.py --mode repo --strict-tools
[PASS] project structure
[PASS] compile
[PASS] ruff lint
[PASS] ruff format
[PASS] mypy
[PASS] pytest
[PASS] git diff --check
```

```text
$ python scripts/git_preflight.py commit
Branch:   main
Origin:   https://github.com/M-Mashreghi/FlowBook.git
Upstream: origin/main
Ahead/behind: 0/0
[OK] safe to commit
```

```text
$ python scripts/project_status.py
Tasks: 104 total | 3 done | 0 in progress | 0 blocked | 101 not started
Tracks: Core MVP: 98 | Validation: 1 | Scale-up: 3 | Optional: 2
Dependency-ready [Core MVP]: 1.4 — Dataset Manifest & License Metadata Model ([ ])
```

```text
$ python -c "<load_research_config on configs/research/polymarket_mvp.yaml>"
research: polymarket_mvp
  dataset_config    -> configs/datasets/polymarket_btc_l2.yaml
  execution_config  -> configs/execution/execution_v1.yaml
  feature_config    -> configs/features/microstructure_v1.yaml
  label_config      -> configs/labels/short_horizon_v1.yaml
  model_config      -> configs/models/baselines_v1.yaml
typed: DatasetConfig ExecutionConfig
```

No dataset has been ingested, so there are no model, calibration, or backtest
results to report. When the first Polymarket backtest exists, its saved
artifacts will be reported here.


## Claude Code / Vibe Coding Workflow

This repository includes an advanced Claude Code workflow with path-scoped rules,
reusable skills, specialist review agents, deterministic hooks, task-context
extraction, and repository quality gates.

Start with:

```text
/status
/plan-task 1.1
/task 1.1
```

After reviewing the first task, the recommended bounded autonomous mode is:

```text
/mvp-run 3
```

It executes only dependency-ready **Core MVP** tasks (maximum 5 per invocation).
Use `/autopilot <explicit range>` only when you deliberately want a named range,
including validation/scale-up/optional tasks. Every completed task must have a
`reports/task_evidence/<task-id>.json` manifest. See
[`docs/VIBE_CODING.md`](docs/VIBE_CODING.md) for the full workflow.

## Practical Research Loop

```text
L2 Full Books / Book-Level Updates / Orders / Trades
            ↓
Source-Faithful Canonical Event Stream
            ↓
Book Reconstruction / Snapshot Validation
            ↓
Microstructure Features
            ↓
Short-Horizon Labels
            ↓
Chronological / Purged Splits
            ↓
Forecast + Calibration
            ↓
Liquidity / Toxicity State
            ↓
Execution Policy
            ↓
Fill / Fee / Slippage Simulation
            ↓
Implementation Shortfall / PnL
            ↓
Robustness + Dashboard + Audit Trail
```

## v1 Goals (roadmap, not yet implemented)

When it's finished, v1 is meant to:

1. ingest at least one real L2 dataset,
2. normalize snapshots / messages / trades,
3. validate order-book invariants,
4. compute:
   - spread,
   - mid,
   - microprice,
   - depth,
   - book imbalance,
   - order-flow imbalance,
   - queue imbalance,
   - book slope,
   - trade imbalance,
   - short-term volatility,
5. define leakage-safe prediction targets,
6. compare simple and ML forecasting baselines,
7. calibrate probabilities,
8. identify liquidity / adverse-selection states,
9. simulate market and passive execution conservatively,
10. include fees, slippage, latency, and partial fills,
11. compare against TWAP / simple execution baselines,
12. generate a dashboard and decision audit trail.

## Dataset Strategy

FlowBook is provider-independent.

### Recommended public/research starting points

**A. Polymarket BTC 5-minute L2**
- tick-level L2 order books,
- trades / fills depending on dataset,
- complete short market lifecycles,
- good for execution and high-frequency feature research.

**B. China A-share Level-2 archive**
- quote snapshots,
- individual orders,
- trades,
- ten price levels,
- very large historical coverage,
- research/non-commercial conditions apply.

**C. LOBSTER official samples**
- NASDAQ order-book + message samples,
- AAPL / AMZN / GOOG / INTC / MSFT and deeper sample books,
- excellent for validating NASDAQ-style reconstruction logic.

**D. Optional Binance public trade data**
- useful for trade-flow features and live-capture experiments,
- not treated as a substitute for historical full L2 when depth history is absent.

See `docs/DATASETS.md`.

## Core Research Questions

1. Does microprice improve short-horizon directional prediction over mid-price?
2. Does order-flow imbalance add information beyond static book imbalance?
3. Are predictions calibrated?
4. Do signals survive spread, fees, latency, and slippage?
5. When does passive execution suffer adverse selection?
6. Does a liquidity/toxicity state improve execution choice?
7. Are results stable across days, symbols, and regimes?
8. Does model complexity outperform transparent baselines out of sample?

## Baseline Models

Start simple:

- imbalance heuristic,
- microprice displacement heuristic,
- logistic regression,
- regularized linear / multinomial model,
- LightGBM / XGBoost-style gradient boosting when dependency is enabled.

Advanced:
- temporal CNN,
- LSTM,
- compact Transformer.

Complex models remain optional until simple baselines are beaten out of sample.

## Execution Baselines

- immediate market order,
- TWAP,
- passive limit order with conservative fill policy,
- signal-aware adaptive execution.

## Non-Negotiable Integrity Rules

### No future-book leakage
A feature at time `t` uses only book/events available by `t`.

### Label overlap control
Overlapping prediction horizons must not leak across train/validation/test splits.

### Dataset semantics
Different sources are not forced into one fake universal schema when their
message semantics differ.

### Conservative fills
Touching a passive limit price does not automatically mean the order filled.

### Latency
Signal time and order-arrival time are separate.

### Fees
Maker/taker or configured fee schedules are included.

### Asset / market lifecycle
Do not use post-resolution Polymarket information or unavailable future book
states as features.

## Planned Portfolio Output

The planned research dashboard (not built yet) is meant to include:

- live/historical order-book visualization,
- microstructure feature panel,
- model probabilities and calibration,
- liquidity/toxicity regime,
- execution recommendation,
- simulated fills,
- implementation shortfall,
- fee/slippage decomposition,
- backtest,
- model comparison,
- robustness tests,
- historical decision audit.

## Claude Code Workflow

Every task:

```text
Implement
→ Test
→ Leakage / Integrity Check
→ Update Docs
→ git diff --check
→ Commit Task
→ Push GitHub
→ Verify Push
→ STOP
```

Tasks 1.1–1.3 are done. The next dependency-ready task is 1.4 in
`docs/PROJECT_PHASES_AND_TASKS.md`.
