
# Architecture

```mermaid
flowchart LR
    D[Dataset Adapter] --> R[Raw Snapshot]
    R --> N[Source Normalizer]
    N --> B[Book / Event Layer]
    B --> Q[Quality & Sequence Checks]
    Q --> F[Feature Engine]
    F --> L[Label Engine]
    F --> S[Split / Purge]
    L --> S
    S --> M[Forecast Models]
    M --> C[Calibration]
    C --> G[Liquidity / Toxicity State]
    G --> E[Execution Policy]
    B --> E
    E --> X[Fill Simulator]
    X --> BT[Backtest]
    BT --> EV[Evaluation]
    EV --> UI[Reports / Dashboard]
```

## Key Boundaries

### Source adapters
Understand venue/dataset-specific schemas.

### Canonical domain
Normalizes common concepts without erasing source semantics.

### Book layer
Validates/reconstructs state.

### Feature layer
Causal transformations only.

### Label layer
Future outcomes isolated from features.

### Split layer
Owns purge/embargo.

### Model layer
Owns prediction and calibration.

### Execution layer
Owns order/fill/cost mechanics.

### Backtest layer
Owns chronology and PnL.

### Reporting layer
Reads immutable run artifacts.
