
# Execution Simulation

## Baseline A — Market Order

Estimate:
- spread crossing,
- available depth,
- VWAP through visible levels,
- taker fee,
- latency movement.

If order exceeds visible depth:
- partial fill or documented extrapolation policy,
- never pretend infinite depth.

## Baseline B — TWAP

Split parent order over a fixed schedule.

Each child order uses the same execution rules/cost model.

## Baseline C — Passive Limit

Conservative fill policies:

### touch_only_is_not_fill
Price touch alone is insufficient.

### traded_volume_queue
Fill depends on:
- starting queue ahead estimate,
- subsequent executable traded volume at level,
- cancellation assumption,
- source semantics.

### pessimistic_bound
Used when queue information is incomplete.

Report fill-model sensitivity.

## Adaptive Execution

Inputs may include:
- calibrated direction probability,
- spread,
- depth,
- liquidity state,
- toxicity/adverse-selection score.

Actions:
- market now,
- passive,
- wait,
- smaller slice.

## Latency

Configurable:
- model latency,
- decision latency,
- network/order latency.

## Costs

Decompose:
- spread,
- maker/taker fees,
- slippage,
- latency cost,
- market-impact assumption,
- implementation shortfall.

## Market Impact

v1 may assume negligible self-impact only for small orders.

Enforce participation / size caps relative to visible or historical liquidity.

## Implementation Shortfall

Compare executed price to a declared decision benchmark, e.g. decision mid.

Buy example:

```text
shortfall = executed_vwap - decision_mid + fees_per_unit
```

Sign convention must be documented.

## Venue-Aware Fee Schedules

Do not model all venues with one flat maker/taker bps pair.

For Polymarket fee-enabled markets, the current official help documentation
(2026-07-10) describes taker fees as:

```text
fee = shares * fee_rate * price * (1 - price)
```

with category-specific rates, maker fee `0`, five-decimal fee rounding, and fee
application only on fee-enabled markets. Source:
https://help.polymarket.com/en/articles/13364478-trading-fees

Historical backtests must still resolve the fee schedule that was applicable to
the specific market/time. Store a `fee_schedule_id`, category, effective window,
formula, parameters, rounding policy, and source/version. A current schedule is
not automatically historical ground truth.
