
# Modeling Policy

## Baseline 0 — No-Model Heuristics

- sign(microprice - mid)
- book imbalance threshold
- order-flow imbalance threshold

## Baseline 1 — Linear

- logistic regression
- multinomial logistic
- regularized regression

## Baseline 2 — Tree Boosting

Optional:
- LightGBM
- XGBoost

## Advanced

Only after baseline pipeline is frozen:
- temporal CNN
- LSTM
- compact Transformer.

## Selection

Hyperparameters selected on validation only.

Final test remains untouched.

## Reporting

Prediction metrics and economic metrics are both required.
