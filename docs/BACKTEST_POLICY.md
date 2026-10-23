
# Backtest Policy

## Chronology

Replay samples/events in timestamp/sequence order.

## Pipeline

```text
Feature snapshot
→ prediction
→ calibrated probability
→ decision
→ latency
→ order
→ fill simulation
→ PnL / shortfall
```

## Splits

Use `SPLIT_AND_LEAKAGE_POLICY.md`.

## Signal Thresholds

Selected on train/validation only.

## Costs

Every result includes:
- no-cost diagnostic,
- realistic base cost,
- stressed cost.

## Execution Benchmarks

Compare against:
- market-now,
- TWAP,
- passive baseline,
- no-prediction rule.

## Capacity

If self-impact is not modeled:
- cap order size,
- report participation / visible-depth ratio,
- avoid capacity claims.

## Metrics

Prediction quality and execution economics are separate tables.
