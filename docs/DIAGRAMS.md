
# Diagrams

## Leakage Boundary

```mermaid
flowchart LR
    P[Past / Current Book] --> F[Features]
    F --> M[Model]
    FUT[Future Book] --> L[Label]
    L --> E[Evaluation]
    FUT -. forbidden .-> F
```

## Execution Timeline

```mermaid
flowchart LR
    F[Feature Time] --> P[Prediction]
    P --> D[Decision]
    D --> S[Send]
    S --> A[Arrival]
    A --> X[Fill]
    X --> Y[Post-Fill Evaluation]
```
