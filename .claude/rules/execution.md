---
paths:
  - "src/flowbook/execution/**/*"
  - "src/flowbook/backtest/**/*"
  - "configs/execution/**/*"
  - "tests/integration/**/*"
  - "tests/regression/**/*"
---


# Execution Rules

Separate:
feature_time → prediction_time → decision_time → send_time → arrival_time → fill_time.

Passive fills are conservative.

Touch != fill.

Fees, spread, slippage, latency, and partial fills are explicit.

If market impact is not modeled, cap order size relative to observed liquidity
and disclose the limitation.
