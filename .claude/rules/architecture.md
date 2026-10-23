---
paths:
  - "src/flowbook/**/*"
  - "tests/**/*"
  - "configs/**/*"
---


# Architecture Rules

Canonical flow:

```text
Source Adapter
→ Raw Immutable Snapshot
→ Source-Specific Normalization
→ Canonical Event / Snapshot Tables
→ Book Reconstruction / Validation
→ Features
→ Labels
→ Leakage-Safe Split
→ Models / Calibration
→ Execution Policy
→ Fill Simulation
→ Backtest / Evaluation
→ Reports / Dashboard
```

Do not let a model/backtest fetch mutable latest external data directly.
