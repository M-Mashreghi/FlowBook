
# Split & Leakage Policy

## Default

Chronological train / validation / test.

## Purging

If a training label's future interval overlaps validation/test start, remove it.

## Embargo

Optional additional time/event buffer after a split boundary.

## Group Boundaries

Useful split units:
- trading day,
- session,
- market lifecycle,
- symbol-day.

Do not randomly distribute adjacent ticks across train/test.

## Preprocessing

Fit on training only:
- scaler,
- PCA,
- feature selection,
- class threshold,
- probability calibrator,
- hyperparameters.

## Cross-Market Evaluation

Distinguish:
- within-market future prediction,
- unseen-day evaluation,
- unseen-symbol/market evaluation.

Do not claim generalization beyond the split actually tested.
