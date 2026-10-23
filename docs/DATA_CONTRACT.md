# Data Contract

This contract is deliberately **source-faithful**. A price-level update, an
individual-order message, and a trade are different event families and must not
be coerced into one another for convenience.

## Numeric representation

Order-book prices must be represented deterministically using either:

- integer ticks plus an explicit `tick_size`, or
- an explicitly quantized decimal representation.

Do **not** use uncontrolled binary floating-point values as dictionary keys for
book levels. Sizes/notionals must declare units and quantization where the
source requires it.

## MarketKey

```text
venue
instrument_id
market_id
outcome_id
session_id
currency
tick_size
lot_size
```

## TypedTimestamp

Each source clock carries its own precision/provenance rather than sharing one
ambiguous precision field.

```text
value              # timezone-aware timestamp
source_clock        # exchange | provider | capture | local-derived
precision           # ns | us | ms | s | source-declared/unknown
is_source_native    # false only for explicitly derived timestamps
```

## TimestampBundle

```text
exchange_ts: TypedTimestamp | None
provider_ts: TypedTimestamp | None
capture_ts: TypedTimestamp | None
sequence_no: int | str | None
source_order_key: str | None
```

Rules:
- never invent a missing sequence number,
- never silently substitute provider time for exchange time,
- equal timestamps require a documented deterministic tie-break policy,
- preserve raw source ordering fields whenever available.

## L2Snapshot

```text
market_key
timestamp_bundle
bids: [(price, size), ...]
asks: [(price, size), ...]
depth
source_snapshot_id
source_event_type
schema_version
anomaly_flags
```

## BookLevelUpdate

Canonical event for sources that replace/update aggregate size at a price
level. This is **not** an individual-order message.

```text
market_key
timestamp_bundle
side
price
new_size             # zero means remove the level when source semantics say so
previous_size         # optional; never fabricated
update_semantics      # replace_level | delta_size | source_specific
source_event_id
source_event_type
source_message_code
schema_version
```

## OrderMessage

Use only when the source provides individual-order/message semantics.

```text
market_key
timestamp_bundle
message_type          # add | modify | cancel | execute | source_specific
order_id
side
price
size
source_message_code
source_event_id
schema_version
```

## Trade

```text
market_key
timestamp_bundle
trade_id
price
size
aggressor_side
source_trade_type
source_event_id
schema_version
```

## FeatureRow

```text
market_key
feature_ts
feature_version
values
lookback_spec
input_event_ids
input_snapshot_ids
```

A `FeatureRow` may reference only information observable no later than
`feature_ts` under the declared clock/ordering policy.

## LabelRow

```text
market_key
anchor_ts
label_name
anchor_price
future_start
future_end
target_value
label_version
```

The future interval remains explicit so purge/embargo logic can prove whether a
training label overlaps validation/test time.

## Prediction

```text
model_id
run_id
market_key
prediction_ts
target_horizon
probabilities
point_prediction
calibration_version
feature_row_id
```

## ExecutionDecision

```text
decision_id
run_id
market_key
prediction_id
decision_ts
action
benchmark_price
policy_version
```

## OrderIntent

```text
order_id
parent_order_id
decision_id
market_key
side
quantity
order_type
limit_price
decision_ts
send_ts
arrival_ts
time_in_force
```

## Fill

```text
fill_id
order_id
parent_order_id
decision_id
market_key
source_event_id
fill_ts
price
quantity
liquidity_role
fee
fee_schedule_id
fill_model_version
```

The IDs above must support an audit trail:

```text
FeatureRow → Prediction → ExecutionDecision → OrderIntent → Fill → source book/trade event
```

## ResearchRun

```text
run_id
dataset_manifest_ids
feature_config_hash
label_config_hash
split_config_hash
model_config_hash
execution_config_hash
seed
code_commit
python_version
platform
dependency_lock_hash
environment_hash
created_at
```

If no lockfile exists yet, that fact must be explicit rather than replaced by a
fake hash.
