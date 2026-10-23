# Task Dependencies

> Generated from `docs/PROJECT_PHASES_AND_TASKS.md`. Do not edit dependencies here.

| Task | Track | Depends on |
|---|---|---|
| 1.1 — Python Package Scaffold & Development Tooling | Core MVP | None |
| 1.2 — GitHub Remote & Per-Task Workflow Baseline | Core MVP | 1.1 |
| 1.3 — Typed YAML Configuration Loader | Core MVP | 1.2 |
| 1.4 — Dataset Manifest & License Metadata Model | Core MVP | 1.3 |
| 1.5 — MarketKey, TypedTimestamp & TimestampBundle Domain Models | Core MVP | 1.4 |
| 1.6 — L2Snapshot Domain Model & Invariants | Core MVP | 1.5 |
| 1.7 — BookLevelUpdate, OrderMessage & Trade Domain Models | Core MVP | 1.6 |
| 1.8 — FeatureRow, LabelRow & Prediction Models | Core MVP | 1.7 |
| 1.9 — OrderIntent, Fill & Execution Decision Models | Core MVP | 1.8 |
| 1.10 — ResearchRun / Artifact Manifest | Core MVP | 1.9 |
| 1.11 — Synthetic Fixture Loader | Core MVP | 1.10 |
| 1.12 — Research Protocol Registry | Core MVP | 1.11 |
| 1.13 — Repository Validation CLI | Core MVP | 1.12 |
| 2.1 — Raw Data Snapshot & Hash Layer | Core MVP | 1.13 |
| 2.2 — Polymarket L2 Dataset Adapter | Core MVP | 2.1 |
| 2.3 — Polymarket Trades / Fill Stream Adapter | Core MVP | 2.2 |
| 2.4 — LOBSTER Sample Adapter | Validation | 2.13 |
| 2.5 — China A-Share Quote Snapshot Adapter | Scale-up | 2.13 |
| 2.6 — China A-Share Order Stream Adapter | Scale-up | 2.5 |
| 2.7 — China A-Share Trade / Cancellation Adapter | Scale-up | 2.6 |
| 2.8 — Canonical Snapshot Normalizer | Core MVP | 2.2 |
| 2.9 — Canonical Book-Delta / Message / Trade Normalizer | Core MVP | 2.2, 2.3 |
| 2.10 — Sequence Continuity & Gap Detector | Core MVP | 2.9 |
| 2.11 — Order Book Reconstructor | Core MVP | 2.8, 2.9, 2.10 |
| 2.12 — Snapshot / Reconstructed Book Cross-Check | Core MVP | 2.8, 2.11 |
| 2.13 — Book Quality & Session Coverage Report | Core MVP | 2.12 |
| 3.1 — Mid, Spread & Relative Spread Features | Core MVP | 2.13 |
| 3.2 — Microprice & Displacement Features | Core MVP | 3.1 |
| 3.3 — Multi-Level Depth Features | Core MVP | 3.2 |
| 3.4 — Book / Queue Imbalance Features | Core MVP | 3.3 |
| 3.5 — Order-Flow Imbalance Engine | Core MVP | 3.4, 2.9 |
| 3.6 — Book Shape / Slope Features | Core MVP | 3.5 |
| 3.7 — Trade Flow & Aggressor Features | Core MVP | 3.6 |
| 3.8 — Activity / Volatility / Age Features | Core MVP | 3.7 |
| 3.9 — Causal FeatureFrame Builder | Core MVP | 3.1, 3.2, 3.3, 3.4, 3.5, 3.6, 3.7, 3.8 |
| 3.10 — Direction Classification Labels | Core MVP | 3.9 |
| 3.11 — Regression / Liquidity Labels | Core MVP | 3.10 |
| 3.12 — Prediction-Market Lifecycle Labels | Core MVP | 3.11 |
| 3.13 — Chronological Split Builder | Core MVP | 3.12 |
| 3.14 — Purging & Embargo Engine | Core MVP | 3.10, 3.11, 3.12, 3.13 |
| 4.1 — No-Model Microprice Heuristic | Core MVP | 3.14 |
| 4.2 — Book-Imbalance Heuristic | Core MVP | 4.1 |
| 4.3 — OFI Heuristic Baseline | Core MVP | 4.2 |
| 4.4 — Logistic / Multinomial Baseline | Core MVP | 3.9, 3.14 |
| 4.5 — Gradient-Boosting Baseline | Core MVP | 4.4 |
| 4.6 — Core Prediction Metrics & Model Search Registry | Core MVP | 4.5 |
| 4.7 — Probability Calibration | Core MVP | 4.4 |
| 4.8 — Calibration Stability by Day / Market | Core MVP | 4.7 |
| 4.9 — Liquidity State Features | Core MVP | 3.9 |
| 4.10 — Transparent Liquidity Regime Classifier | Core MVP | 4.9 |
| 4.11 — Adverse-Selection / Toxicity Proxy | Core MVP | 3.9, 3.11 |
| 4.12 — Optional Temporal CNN Baseline | Optional | 4.11 |
| 4.13 — Optional LSTM / Compact Transformer Baselines | Optional | 4.12 |
| 5.1 — Execution Timeline & Latency Engine | Core MVP | 4.7, 4.10, 4.11 |
| 5.2 — Visible-Book Market Order Simulator | Core MVP | 2.12, 5.1 |
| 5.3 — Maker / Taker Fee Engine | Core MVP | 5.2 |
| 5.4 — Implementation Shortfall Engine | Core MVP | 5.3 |
| 5.5 — TWAP Execution Baseline | Core MVP | 5.4 |
| 5.6 — Passive Limit Order State Machine | Core MVP | 5.1 |
| 5.7 — Queue-Ahead Estimator | Core MVP | 5.6 |
| 5.8 — Traded-Volume Queue Fill Model | Core MVP | 5.6, 5.7 |
| 5.9 — Passive Fill Sensitivity Models | Core MVP | 5.8 |
| 5.10 — Post-Fill Adverse Selection Metric | Core MVP | 5.9 |
| 5.11 — Order Size / Participation Cap | Core MVP | 5.10 |
| 5.12 — Adaptive Execution Policy | Core MVP | 4.7, 4.10, 4.11, 5.2, 5.3, 5.4, 5.6, 5.8, 5.9, 5.10, 5.11 |
| 5.13 — Execution Cost Breakdown Artifact | Core MVP | 5.3, 5.4, 5.10, 5.12 |
| 6.1 — Event Replay Engine | Core MVP | 5.13 |
| 6.2 — Feature / Prediction Replay Integration | Core MVP | 4.7, 5.1 |
| 6.3 — Decision Trigger Engine | Core MVP | 6.2 |
| 6.4 — Order Lifecycle Replay | Core MVP | 6.1, 6.3, 5.6 |
| 6.5 — Position / Inventory Accounting | Core MVP | 6.4 |
| 6.6 — Market-Now Benchmark Backtest | Core MVP | 6.5 |
| 6.7 — TWAP Benchmark Backtest | Core MVP | 6.6 |
| 6.8 — Passive Benchmark Backtest | Core MVP | 6.7 |
| 6.9 — Adaptive FlowBook Execution Backtest | Core MVP | 5.12, 6.4 |
| 6.10 — Latency Stress Grid | Core MVP | 6.9 |
| 6.11 — Fee / Spread / Fill Stress Grid | Core MVP | 6.10 |
| 6.12 — Gross / Net PnL & Shortfall Aggregator | Core MVP | 6.11 |
| 6.13 — Deterministic End-to-End Regression Backtest | Core MVP | 6.6, 6.7, 6.8, 6.9, 6.12 |
| 7.1 — Extended Prediction Metrics & Evaluation Suite | Core MVP | 4.6, 6.13 |
| 7.2 — Calibration / Reliability Report | Core MVP | 7.1 |
| 7.3 — Execution Metrics Suite | Core MVP | 7.2 |
| 7.4 — Liquidity-State Attribution | Core MVP | 4.10, 6.12 |
| 7.5 — Feature Ablation Study | Core MVP | 7.4 |
| 7.6 — Model Complexity Comparison | Core MVP | 4.1, 4.4, 4.5 |
| 7.7 — Unseen-Day / Unseen-Market Generalization | Core MVP | 7.6 |
| 7.8 — Horizon / Threshold Robustness | Core MVP | 7.7 |
| 7.9 — Dependence-Aware Bootstrap / Confidence Intervals | Core MVP | 7.3, 7.7 |
| 7.10 — Search / Selection Bias Registry | Core MVP | 7.9 |
| 7.11 — Capacity / Self-Impact Limitation Analysis | Core MVP | 7.10 |
| 7.12 — Reproducible Research Report Builder | Core MVP | 7.1, 7.2, 7.3, 7.4, 7.5, 7.6, 7.7, 7.8, 7.9, 7.10, 7.11 |
| 8.1 — Streamlit Run / Dataset Selector | Core MVP | 7.12 |
| 8.2 — Interactive Order Book Ladder | Core MVP | 8.1 |
| 8.3 — Microstructure Feature Dashboard | Core MVP | 8.2 |
| 8.4 — Forecast & Calibration Dashboard | Core MVP | 8.3 |
| 8.5 — Liquidity / Toxicity State Dashboard | Core MVP | 8.4 |
| 8.6 — Execution Simulator Dashboard | Core MVP | 8.5 |
| 8.7 — Backtest / Stress Dashboard | Core MVP | 8.6 |
| 8.8 — Historical Decision Audit Trail | Core MVP | 6.9, 6.12 |
| 8.9 — Typer CLI for Data / Features / Train / Backtest / Report | Core MVP | 8.8 |
| 8.10 — End-to-End Portfolio Demo Pipeline | Core MVP | 8.9 |
| 8.11 — Release CI & Clean-Clone Regression Gate | Core MVP | 6.13, 8.10 |
| 8.12 — Secrets / Data License / Dependency Audit | Core MVP | 8.11 |
| 8.13 — Portfolio README Results & Release Checklist | Core MVP | 8.12 |
