
# Label Specification

## Direction Classification

Anchor:
- current mid or microprice according to config.

Future price:
- mid at future event/time horizon.

Three-class example:

```text
UP    if return > +threshold
DOWN  if return < -threshold
FLAT  otherwise
```

Threshold may be:
- fixed bps,
- tick-based,
- trailing-volatility-scaled.

Threshold estimation must use training/history only.

## Regression

Optional:
- future mid return,
- future microprice move,
- spread change,
- future realized volatility.

## Horizon Types

- clock time: 100 ms, 1 s, 5 s...
- event count: +10, +50, +100 updates
- market-relative lifecycle horizon for prediction markets.

Do not mix horizon types silently.

## Label Interval

Every sample exposes:

```text
anchor_ts
future_start
future_end
```

Used by purge/embargo logic.

## Polymarket

Final resolution outcome is evaluation metadata, not a short-horizon feature.

Do not use `winning_outcome` before resolution.
