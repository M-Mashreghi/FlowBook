# Practical MVP — Single Source of Truth for Build Order

This file defines the **default engineering order**. Dataset documentation may
list additional sources, but it must not override this build sequence.

## Core MVP — Polymarket first

Use **Polymarket BTC 5-minute L2** as the first end-to-end market when
access/license permits.

Core path:

```text
Synthetic fixtures
→ Polymarket raw snapshot/hash
→ Polymarket L2 + trade adapters
→ canonical snapshot + BookLevelUpdate/trade normalization
→ sequence/gap handling
→ deterministic book reconstruction + cross-check
→ causal features + labels + purged chronological splits
→ transparent models + calibration + liquidity/toxicity state
→ execution timeline + fills + fees + shortfall
→ event replay + benchmark/adaptive backtests
→ robustness/report/dashboard/release
```

The core path must remain executable **without** LOBSTER, China A-share data,
or optional deep-learning dependencies.

## Validation branch — LOBSTER

After the Polymarket book pipeline is working, use **LOBSTER official sample
files** to validate NASDAQ-style individual-order/message semantics and
portability. LOBSTER is a validation branch, not an MVP prerequisite.

## Scale-up branch — China A-share Level-2

Use **China A-share Level-2** only after the core pipeline can process smaller
sources reliably. It is a scale/generalization branch and must never block the
first Polymarket backtest.

## Optional modeling branch

Temporal CNN / LSTM / compact Transformer baselines are optional. Their absence
must not block execution, backtesting, reporting, CI, or release.

## MVP Deliverables

1. real L2 ingestion,
2. source-faithful canonical event schema,
3. deterministic book reconstruction/validator,
4. causal feature table,
5. prediction labels,
6. purged chronological splits,
7. transparent baseline models and shared metrics,
8. calibration,
9. liquidity/toxicity state,
10. execution simulator,
11. venue-aware fees and conservative fills,
12. execution benchmarks,
13. economic backtest,
14. reproducible report/dashboard,
15. historical audit trail.

## MVP Acceptance

- no future-book leakage,
- no outcome/resolution leakage,
- label overlap purged,
- source clocks/ordering are explicit,
- price-level updates are not fabricated into order-level events,
- model calibration reported,
- market-order cost simulation walks visible depth,
- passive fills are conservative,
- venue/category/effective-date fee policy is explicit,
- latency/partial fills included,
- benchmark execution policies exist,
- exact task outputs/tests/evidence are recorded,
- clean-clone fixture tests pass.
