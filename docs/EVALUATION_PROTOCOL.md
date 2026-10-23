
# Evaluation Protocol

## 1. Data Integrity
- schema parsing
- timestamp precision
- sequence continuity
- book invariants
- lifecycle correctness

## 2. Feature Integrity
- causal lookbacks
- no centered windows
- no future normalization
- source-specific semantics

## 3. Label Integrity
- anchor/future interval correctness
- overlap metadata
- no resolution leakage

## 4. Split Integrity
- chronological split
- purge
- embargo
- untouched final test

## 5. Prediction
- simple baselines
- class balance
- calibration
- stability across days/markets

## 6. Economic Value
- costs
- latency
- fill assumptions
- partial fills
- adverse selection
- implementation shortfall

## 7. Robustness
- feature ablation
- model comparison
- latency stress
- fee stress
- passive fill optimism/pessimism
- horizon variation
- unseen-day / unseen-market tests

## 8. Search Bias
Record every model/hyperparameter/threshold tried.

Negative results stay in the report.
