---
paths:
  - "src/flowbook/domain/**/*"
  - "src/flowbook/data/**/*"
  - "src/flowbook/book/**/*"
  - "src/flowbook/execution/**/*"
  - "src/flowbook/backtest/**/*"
---


# Timestamp & Sequence Rules

Preserve:
- exchange timestamp,
- provider/capture timestamp,
- sequence number,
- session/market id.

Do not invent ordering finer than source supports.

Sequence gaps are blocking for book reconstruction unless a documented snapshot
resynchronization policy repairs state.
