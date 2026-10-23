# FlowBook — Task Progress Ledger

## Legend
- `[ ]` Not Started
- `[-]` In Progress
- `[x]` Completed
- `[!]` Local commit verified but GitHub push blocked

For a completed task, use `Commit: self` in this ledger. The exact SHA is not
stored inside the task commit because a commit cannot reliably contain its own
final hash. Recover the SHA with `git log --grep='task(<task-id>):'`. Use GitHub
state `verified`, `local-only`, or `blocked`.


## Phase 1 — Foundation, Data Contracts & Research Protocol

- [x] **Task 1.1** — Python Package Scaffold & Development Tooling — Commit: `self` — GitHub: `local-only`
- [x] **Task 1.2** — GitHub Remote & Per-Task Workflow Baseline — Commit: `self` — GitHub: `local-only`
- [x] **Task 1.3** — Typed YAML Configuration Loader — Commit: `self` — GitHub: `local-only`
- [ ] **Task 1.4** — Dataset Manifest & License Metadata Model — Commit: `—` — GitHub: `—`
- [ ] **Task 1.5** — MarketKey, TypedTimestamp & TimestampBundle Domain Models — Commit: `—` — GitHub: `—`
- [ ] **Task 1.6** — L2Snapshot Domain Model & Invariants — Commit: `—` — GitHub: `—`
- [ ] **Task 1.7** — BookLevelUpdate, OrderMessage & Trade Domain Models — Commit: `—` — GitHub: `—`
- [ ] **Task 1.8** — FeatureRow, LabelRow & Prediction Models — Commit: `—` — GitHub: `—`
- [ ] **Task 1.9** — OrderIntent, Fill & Execution Decision Models — Commit: `—` — GitHub: `—`
- [ ] **Task 1.10** — ResearchRun / Artifact Manifest — Commit: `—` — GitHub: `—`
- [ ] **Task 1.11** — Synthetic Fixture Loader — Commit: `—` — GitHub: `—`
- [ ] **Task 1.12** — Research Protocol Registry — Commit: `—` — GitHub: `—`
- [ ] **Task 1.13** — Repository Validation CLI — Commit: `—` — GitHub: `—`

## Phase 2 — Dataset Adapters, Book Reconstruction & Data Quality

- [ ] **Task 2.1** — Raw Data Snapshot & Hash Layer — Commit: `—` — GitHub: `—`
- [ ] **Task 2.2** — Polymarket L2 Dataset Adapter — Commit: `—` — GitHub: `—`
- [ ] **Task 2.3** — Polymarket Trades / Fill Stream Adapter — Commit: `—` — GitHub: `—`
- [ ] **Task 2.4** — LOBSTER Sample Adapter — Commit: `—` — GitHub: `—`
- [ ] **Task 2.5** — China A-Share Quote Snapshot Adapter — Commit: `—` — GitHub: `—`
- [ ] **Task 2.6** — China A-Share Order Stream Adapter — Commit: `—` — GitHub: `—`
- [ ] **Task 2.7** — China A-Share Trade / Cancellation Adapter — Commit: `—` — GitHub: `—`
- [ ] **Task 2.8** — Canonical Snapshot Normalizer — Commit: `—` — GitHub: `—`
- [ ] **Task 2.9** — Canonical Book-Delta / Message / Trade Normalizer — Commit: `—` — GitHub: `—`
- [ ] **Task 2.10** — Sequence Continuity & Gap Detector — Commit: `—` — GitHub: `—`
- [ ] **Task 2.11** — Order Book Reconstructor — Commit: `—` — GitHub: `—`
- [ ] **Task 2.12** — Snapshot / Reconstructed Book Cross-Check — Commit: `—` — GitHub: `—`
- [ ] **Task 2.13** — Book Quality & Session Coverage Report — Commit: `—` — GitHub: `—`

## Phase 3 — Microstructure Features, Labels & Leakage-Safe Splits

- [ ] **Task 3.1** — Mid, Spread & Relative Spread Features — Commit: `—` — GitHub: `—`
- [ ] **Task 3.2** — Microprice & Displacement Features — Commit: `—` — GitHub: `—`
- [ ] **Task 3.3** — Multi-Level Depth Features — Commit: `—` — GitHub: `—`
- [ ] **Task 3.4** — Book / Queue Imbalance Features — Commit: `—` — GitHub: `—`
- [ ] **Task 3.5** — Order-Flow Imbalance Engine — Commit: `—` — GitHub: `—`
- [ ] **Task 3.6** — Book Shape / Slope Features — Commit: `—` — GitHub: `—`
- [ ] **Task 3.7** — Trade Flow & Aggressor Features — Commit: `—` — GitHub: `—`
- [ ] **Task 3.8** — Activity / Volatility / Age Features — Commit: `—` — GitHub: `—`
- [ ] **Task 3.9** — Causal FeatureFrame Builder — Commit: `—` — GitHub: `—`
- [ ] **Task 3.10** — Direction Classification Labels — Commit: `—` — GitHub: `—`
- [ ] **Task 3.11** — Regression / Liquidity Labels — Commit: `—` — GitHub: `—`
- [ ] **Task 3.12** — Prediction-Market Lifecycle Labels — Commit: `—` — GitHub: `—`
- [ ] **Task 3.13** — Chronological Split Builder — Commit: `—` — GitHub: `—`
- [ ] **Task 3.14** — Purging & Embargo Engine — Commit: `—` — GitHub: `—`

## Phase 4 — Forecast Models, Calibration & Liquidity State

- [ ] **Task 4.1** — No-Model Microprice Heuristic — Commit: `—` — GitHub: `—`
- [ ] **Task 4.2** — Book-Imbalance Heuristic — Commit: `—` — GitHub: `—`
- [ ] **Task 4.3** — OFI Heuristic Baseline — Commit: `—` — GitHub: `—`
- [ ] **Task 4.4** — Logistic / Multinomial Baseline — Commit: `—` — GitHub: `—`
- [ ] **Task 4.5** — Gradient-Boosting Baseline — Commit: `—` — GitHub: `—`
- [ ] **Task 4.6** — Core Prediction Metrics & Model Search Registry — Commit: `—` — GitHub: `—`
- [ ] **Task 4.7** — Probability Calibration — Commit: `—` — GitHub: `—`
- [ ] **Task 4.8** — Calibration Stability by Day / Market — Commit: `—` — GitHub: `—`
- [ ] **Task 4.9** — Liquidity State Features — Commit: `—` — GitHub: `—`
- [ ] **Task 4.10** — Transparent Liquidity Regime Classifier — Commit: `—` — GitHub: `—`
- [ ] **Task 4.11** — Adverse-Selection / Toxicity Proxy — Commit: `—` — GitHub: `—`
- [ ] **Task 4.12** — Optional Temporal CNN Baseline — Commit: `—` — GitHub: `—`
- [ ] **Task 4.13** — Optional LSTM / Compact Transformer Baselines — Commit: `—` — GitHub: `—`

## Phase 5 — Execution Models, Fill Simulation & Cost Accounting

- [ ] **Task 5.1** — Execution Timeline & Latency Engine — Commit: `—` — GitHub: `—`
- [ ] **Task 5.2** — Visible-Book Market Order Simulator — Commit: `—` — GitHub: `—`
- [ ] **Task 5.3** — Maker / Taker Fee Engine — Commit: `—` — GitHub: `—`
- [ ] **Task 5.4** — Implementation Shortfall Engine — Commit: `—` — GitHub: `—`
- [ ] **Task 5.5** — TWAP Execution Baseline — Commit: `—` — GitHub: `—`
- [ ] **Task 5.6** — Passive Limit Order State Machine — Commit: `—` — GitHub: `—`
- [ ] **Task 5.7** — Queue-Ahead Estimator — Commit: `—` — GitHub: `—`
- [ ] **Task 5.8** — Traded-Volume Queue Fill Model — Commit: `—` — GitHub: `—`
- [ ] **Task 5.9** — Passive Fill Sensitivity Models — Commit: `—` — GitHub: `—`
- [ ] **Task 5.10** — Post-Fill Adverse Selection Metric — Commit: `—` — GitHub: `—`
- [ ] **Task 5.11** — Order Size / Participation Cap — Commit: `—` — GitHub: `—`
- [ ] **Task 5.12** — Adaptive Execution Policy — Commit: `—` — GitHub: `—`
- [ ] **Task 5.13** — Execution Cost Breakdown Artifact — Commit: `—` — GitHub: `—`

## Phase 6 — Replay Backtesting, PnL & Execution Benchmarks

- [ ] **Task 6.1** — Event Replay Engine — Commit: `—` — GitHub: `—`
- [ ] **Task 6.2** — Feature / Prediction Replay Integration — Commit: `—` — GitHub: `—`
- [ ] **Task 6.3** — Decision Trigger Engine — Commit: `—` — GitHub: `—`
- [ ] **Task 6.4** — Order Lifecycle Replay — Commit: `—` — GitHub: `—`
- [ ] **Task 6.5** — Position / Inventory Accounting — Commit: `—` — GitHub: `—`
- [ ] **Task 6.6** — Market-Now Benchmark Backtest — Commit: `—` — GitHub: `—`
- [ ] **Task 6.7** — TWAP Benchmark Backtest — Commit: `—` — GitHub: `—`
- [ ] **Task 6.8** — Passive Benchmark Backtest — Commit: `—` — GitHub: `—`
- [ ] **Task 6.9** — Adaptive FlowBook Execution Backtest — Commit: `—` — GitHub: `—`
- [ ] **Task 6.10** — Latency Stress Grid — Commit: `—` — GitHub: `—`
- [ ] **Task 6.11** — Fee / Spread / Fill Stress Grid — Commit: `—` — GitHub: `—`
- [ ] **Task 6.12** — Gross / Net PnL & Shortfall Aggregator — Commit: `—` — GitHub: `—`
- [ ] **Task 6.13** — Deterministic End-to-End Regression Backtest — Commit: `—` — GitHub: `—`

## Phase 7 — Robustness, Statistics & Reproducible Research

- [ ] **Task 7.1** — Extended Prediction Metrics & Evaluation Suite — Commit: `—` — GitHub: `—`
- [ ] **Task 7.2** — Calibration / Reliability Report — Commit: `—` — GitHub: `—`
- [ ] **Task 7.3** — Execution Metrics Suite — Commit: `—` — GitHub: `—`
- [ ] **Task 7.4** — Liquidity-State Attribution — Commit: `—` — GitHub: `—`
- [ ] **Task 7.5** — Feature Ablation Study — Commit: `—` — GitHub: `—`
- [ ] **Task 7.6** — Model Complexity Comparison — Commit: `—` — GitHub: `—`
- [ ] **Task 7.7** — Unseen-Day / Unseen-Market Generalization — Commit: `—` — GitHub: `—`
- [ ] **Task 7.8** — Horizon / Threshold Robustness — Commit: `—` — GitHub: `—`
- [ ] **Task 7.9** — Dependence-Aware Bootstrap / Confidence Intervals — Commit: `—` — GitHub: `—`
- [ ] **Task 7.10** — Search / Selection Bias Registry — Commit: `—` — GitHub: `—`
- [ ] **Task 7.11** — Capacity / Self-Impact Limitation Analysis — Commit: `—` — GitHub: `—`
- [ ] **Task 7.12** — Reproducible Research Report Builder — Commit: `—` — GitHub: `—`

## Phase 8 — Dashboard, CLI, CI/CD & Portfolio Release

- [ ] **Task 8.1** — Streamlit Run / Dataset Selector — Commit: `—` — GitHub: `—`
- [ ] **Task 8.2** — Interactive Order Book Ladder — Commit: `—` — GitHub: `—`
- [ ] **Task 8.3** — Microstructure Feature Dashboard — Commit: `—` — GitHub: `—`
- [ ] **Task 8.4** — Forecast & Calibration Dashboard — Commit: `—` — GitHub: `—`
- [ ] **Task 8.5** — Liquidity / Toxicity State Dashboard — Commit: `—` — GitHub: `—`
- [ ] **Task 8.6** — Execution Simulator Dashboard — Commit: `—` — GitHub: `—`
- [ ] **Task 8.7** — Backtest / Stress Dashboard — Commit: `—` — GitHub: `—`
- [ ] **Task 8.8** — Historical Decision Audit Trail — Commit: `—` — GitHub: `—`
- [ ] **Task 8.9** — Typer CLI for Data / Features / Train / Backtest / Report — Commit: `—` — GitHub: `—`
- [ ] **Task 8.10** — End-to-End Portfolio Demo Pipeline — Commit: `—` — GitHub: `—`
- [ ] **Task 8.11** — Release CI & Clean-Clone Regression Gate — Commit: `—` — GitHub: `—`
- [ ] **Task 8.12** — Secrets / Data License / Dependency Audit — Commit: `—` — GitHub: `—`
- [ ] **Task 8.13** — Portfolio README Results & Release Checklist — Commit: `—` — GitHub: `—`
