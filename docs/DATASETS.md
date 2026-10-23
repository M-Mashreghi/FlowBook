
# Dataset Plan

FlowBook is designed to work with multiple market-microstructure sources without
pretending their semantics are identical.

## 1. Polymarket BTC Up/Down 5m L2 — Recommended MVP

Example current public/research source:

https://huggingface.co/datasets/mileswangs/polymarket-btc-updown-5m-orderbook-tick-data

Dataset card describes:
- tick-level L2 order books,
- trades / on-chain fills,
- Chainlink settlement-related price streams,
- complete 5-minute market lifecycles,
- CC BY 4.0 on the referenced dataset card.

### Use in FlowBook

Core:
- book imbalance,
- microprice,
- spread/depth,
- short-horizon market-price movement,
- fill/execution research.

Critical guard:
- market resolution/winner is evaluation-only,
- never a pre-resolution feature.

## 2. Polymarket Large Order-Book Dataset

Example:

https://huggingface.co/datasets/DineshKumar8399/polymarket-orderbook-dataset

The current dataset card describes hundreds of millions of quote observations
across many markets plus settlement/high-frequency data.

Use only after MVP pipeline works on small shards.

## 3. China A-Share Level-2 Archive

https://huggingface.co/datasets/venvoo/china-a-share-l2-level2-limit-order-book-tick-data

Current dataset card describes:
- 2017–2026 coverage,
- ten-level quote snapshots,
- individual orders,
- trades,
- Parquet,
- multi-terabyte scale.

Access terms state academic/non-commercial research conditions and underlying
market-data rights.

Important source semantics:
- quote, order, and trade streams have different schemas,
- Shenzhen trade stream may include cancellations,
- do not concatenate the three streams blindly.

Use:
- scale testing,
- multi-symbol generalization,
- equity market microstructure.

## 4. LOBSTER Official Samples

https://data.lobsterdata.com/info/DataSamples.php

Official samples include order-book and message files for:
- AMZN
- AAPL
- GOOG
- INTC
- MSFT

with multiple depth levels, plus deeper example books.

Use:
- order-book reconstruction validation,
- message semantics,
- NASDAQ-style feature portability.

Full LOBSTER access is separately licensed.

## 5. Binance Public Trade Data — Optional

Official Binance documentation points to:

https://data.binance.vision/

for historical public trade/aggTrade data.

Use:
- trade-flow features,
- public trade-history experiments,
- optional live WebSocket capture adapter.

Do not claim trade-only archives are equivalent to historical full-depth L2.

## 6. Polymarket Quant Bench — Lower-Frequency Benchmark

https://huggingface.co/datasets/smf-ulm/polymarket-quant-bench

The dataset card describes high-liquidity resolved markets with hourly/daily
OHLCV bars.

Useful for:
- lower-frequency sanity checks,
- walk-forward infrastructure testing.

Not an L2 substitute.

## Dataset Selection Order

The authoritative build order is `docs/PRACTICAL_MVP.md`:

```text
Synthetic Fixtures
→ Polymarket L2 MVP
→ LOBSTER portability validation
→ Larger Polymarket shards
→ China A-share scale-up subsets
→ optional institutional source
```

LOBSTER and China A-share adapters must not block the first Polymarket end-to-end path.

## Data Manifest

Every imported raw file records:

```text
dataset_id
source_url
license_note
source_version
downloaded_at
file_hash
schema_version
adapter_version
```
