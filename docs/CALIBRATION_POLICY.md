
# Calibration Policy

A model that says `P(up)=0.70` should be evaluated for whether similarly scored
samples move up about 70% of the time.

## Metrics

- Brier score
- log loss
- reliability bins
- expected calibration error where appropriate

## Methods

Optional:
- Platt / logistic calibration
- isotonic calibration

Calibrator is fit on validation/calibration data only, never test.

## Decision Use

Execution thresholds may consume calibrated probabilities, not uncalibrated
confidence unless explicitly compared.
