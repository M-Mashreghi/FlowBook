
# Liquidity / Toxicity Regimes

This is a market-state layer, not a macro regime model.

## Candidate Inputs

- relative spread
- depth
- imbalance
- quote update rate
- trade rate
- short-term volatility
- adverse-selection proxy

## Simple v1 States

```text
DEEP_STABLE
THIN_STABLE
DEEP_VOLATILE
THIN_VOLATILE
```

Optional:
```text
NORMAL
STRESSED
TRENDING
REVERSAL
```

## Use

A regime may condition:
- execution aggressiveness,
- passive vs market order,
- order size cap,
- confidence threshold.

State construction must be training/history based.
