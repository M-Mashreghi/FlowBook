
# Feature Specification

## Price / Spread

- best bid / ask
- mid
- spread
- relative spread
- microprice
- microprice - mid displacement

## Depth

For configurable levels:
- bid depth
- ask depth
- total depth
- cumulative depth
- depth imbalance

## Book Imbalance

```text
imbalance_L =
(bid_depth_L - ask_depth_L)
/
(bid_depth_L + ask_depth_L)
```

## Queue Imbalance

Top-of-book bid/ask size imbalance.

## Order-Flow Imbalance

Compute from changes in best quotes / sizes or message stream according to
source-compatible formulation.

The exact definition is versioned.

## Book Shape

- slope,
- convexity proxy,
- weighted distance to depth,
- depth concentration.

## Trade Flow

When trade/aggressor semantics exist:
- buy volume,
- sell volume,
- signed trade imbalance,
- trade intensity,
- average trade size.

## Volatility / Activity

Trailing only:
- realized volatility,
- event rate,
- quote update rate,
- trade rate.

## Age Features

- time since last trade,
- time since best quote change,
- time since spread change.

## Causality

All rolling windows end at or before feature timestamp.
