
# Portfolio Demo Plan

Target: 8–12 minutes.

1. Load one Polymarket / LOB sample market.
2. Show order-book ladder.
3. Show spread, mid, microprice, imbalance, OFI.
4. Move to a historical timestamp.
5. Show model `P(up/flat/down)`.
6. Show calibration.
7. Show liquidity/toxicity state.
8. Submit a simulated parent buy order.
9. Compare:
   - market now,
   - TWAP,
   - passive,
   - FlowBook adaptive.
10. Show fills and implementation shortfall.
11. Stress latency and fees.
12. Show audit trail proving no future data was used.

## CV Line

> Built a limit-order-book and execution research platform using L2 book
> reconstruction, order-flow imbalance, calibrated short-horizon forecasting,
> conservative fill simulation, and cost-aware execution backtesting.
