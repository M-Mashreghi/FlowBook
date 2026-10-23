---
paths:
  - "src/flowbook/features/**/*"
  - "src/flowbook/labels/**/*"
  - "src/flowbook/models/**/*"
  - "src/flowbook/evaluation/**/*"
  - "tests/leakage/**/*"
---


# Leakage Rules

High-frequency samples are temporally dependent.

Use:
- chronological splits,
- purging of overlapping label intervals,
- optional embargo,
- day/session/market boundaries.

Never random-shuffle individual adjacent ticks into train and test.
