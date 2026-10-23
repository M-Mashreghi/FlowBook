
# Runbook

## Sequence Gap
- invalidate book after gap,
- locate next valid snapshot/resync point,
- never continue silently.

## Crossed Book
- inspect source semantics,
- retain anomaly flag,
- do not auto-sort into a normal book.

## Polymarket Resolution Leak
- check feature blacklist,
- ensure winner/resolution fields enter evaluation only,
- block run.

## Suspicious Accuracy
Check:
1. label overlap,
2. random tick split,
3. future scaling,
4. future depth/volume,
5. duplicate markets across split,
6. post-resolution fields.

## Suspicious PnL
Check:
1. fees,
2. passive fill optimism,
3. same-tick impossible fills,
4. latency,
5. visible depth,
6. partial fills,
7. self-impact assumption,
8. threshold selection on test.

## Huge Dataset OOM
- use predicate pushdown,
- shard by date/market/symbol,
- Polars/Arrow lazy scans,
- process subset first,
- do not load multi-TB archive into pandas.
