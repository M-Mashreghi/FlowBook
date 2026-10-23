
# Performance Statistics

## Prediction

- accuracy
- balanced accuracy
- precision/recall/F1
- confusion matrix
- ROC-AUC where appropriate
- log loss
- Brier score
- calibration curve

## Execution

- fill rate
- time to fill
- VWAP
- implementation shortfall
- spread cost
- fee cost
- latency cost
- adverse selection after fill
- cancellation / unfilled rate
- partial-fill rate

## Strategy

When a trading policy is evaluated:
- gross PnL
- net PnL
- turnover
- Sharpe only with suitable aggregation
- drawdown
- trade count
- average holding time

## Dependence

Tick samples are not IID.

Use day/session/market-level aggregation and clustered/block bootstrap where
appropriate.
