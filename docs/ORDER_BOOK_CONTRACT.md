
# Order Book Contract

## Snapshot Invariants

Normal continuous-book state:

```text
bid_1 > bid_2 > ...
ask_1 < ask_2 < ...
best_bid < best_ask
size >= 0
```

Source-specific locked/crossed states must be labeled, not silently corrected.

## Derived Prices

Mid:

```text
mid = (best_bid + best_ask) / 2
```

Spread:

```text
spread = best_ask - best_bid
```

Top-level microprice:

```text
microprice =
(ask_size * best_bid + bid_size * best_ask)
/
(bid_size + ask_size)
```

## Event Reconstruction

Canonical event families stay distinct:
- `BookLevelUpdate` for aggregate price-level replacement/delta semantics,
- `OrderMessage` only for sources with individual-order semantics,
- `Trade` for executions/trades.

For reconstructable sources:
- initialize from a valid snapshot/session state,
- apply source-appropriate canonical events in documented chronology,
- `new_size=0` removes a price level only when that is the declared source semantic,
- never fabricate order IDs for aggregate price-level updates,
- stop on unresolved sequence/order gaps,
- resync only using documented source snapshot behavior.

## Multi-Level Depth

Depth levels are ordered by price priority. Prices must use deterministic tick/decimal quantization rather than uncontrolled binary-float keys.

Do not infer hidden orders.

## Prediction Markets

Outcome-token books may have domain-specific complementarity/settlement behavior.

Do not force conventional equity semantics onto outcome markets.
