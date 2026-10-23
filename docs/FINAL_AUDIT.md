
# FlowBook — Final Architecture Audit

## Scope

- **104 atomic tasks**
- 8 implementation phases
- real L2 dataset strategy
- provider-independent data layer
- prediction + calibration + execution economics
- mandatory per-task GitHub workflow

## Final Design Decisions

### Real data before fancy models
The MVP starts with Polymarket/LOBSTER-compatible L2 data and validates book
semantics before deep learning.

### Large datasets are scale-up, not day one
China A-share L2 is valuable but multi-terabyte; use subsets after pipeline
correctness is established.

### Prediction is not the endpoint
Every forecast is evaluated against execution outcomes after realistic costs.

### Passive fills are conservative
Touch is never automatically a fill.

### Labels cannot contaminate features
Future intervals are explicit and purged around split boundaries.

### Prediction-market outcome leakage is blocked
Resolution/winner metadata are post-market evaluation fields only.

### Model complexity is optional
Linear/boosting/heuristic baselines are first-class.

### Capacity claims are limited
Without self-impact, order size is capped relative to liquidity and results are
not presented as institutional capacity.

## Deferred

- live trading/order routing,
- production exchange connectivity,
- full self-impact/agent-based market simulation,
- options/derivatives,
- colocated latency infrastructure,
- mandatory deep models,
- distributed compute infrastructure.

## Release Gate

The implementation is portfolio-ready only when:
- leakage tests pass,
- deterministic replay fixture passes,
- fees/latency/fill assumptions are documented,
- real-data MVP produces measured results,
- limitations remain in README/report.
