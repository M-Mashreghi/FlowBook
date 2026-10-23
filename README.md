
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

## v1 Goals

The finished v1 should be able to:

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

## Expected Portfolio Output

A final research dashboard should include:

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

Start with Task 1.1 in `docs/PROJECT_PHASES_AND_TASKS.md`.
