
# Dashboard Specification

## Page 1 — Data / Session
- dataset
- venue / market
- timestamp coverage
- quality report
- sequence gaps
- depth

## Page 2 — Order Book
- bid/ask ladder
- spread
- mid
- microprice
- multi-level depth
- imbalance

## Page 3 — Flow
- OFI
- trade imbalance
- quote/trade intensity
- volatility
- book shape

## Page 4 — Forecast
- P(up/flat/down)
- predicted return
- model comparison
- calibration / reliability

## Page 5 — Liquidity State
- spread/depth/volatility
- current state
- adverse-selection estimate

## Page 6 — Execution
- parent order
- market/TWAP/passive/adaptive comparison
- simulated fills
- fees/slippage
- implementation shortfall

## Page 7 — Backtest
- gross/net PnL
- fill rate
- cost decomposition
- latency stress
- benchmark comparison

## Page 8 — Decision Audit
For one decision:
- exact feature snapshot
- model version
- calibration version
- decision
- latency
- book at arrival
- fills
- costs
- subsequent adverse selection.
