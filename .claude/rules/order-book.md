---
paths:
  - "src/flowbook/book/**/*"
  - "src/flowbook/data/**/*"
  - "src/flowbook/domain/**/*"
  - "tests/integration/**/*"
---


# Order Book Rules

Validate:
- bid ordering,
- ask ordering,
- nonnegative size,
- depth shape,
- sequence continuity.

Crossed/locked books follow source policy; do not silently sort away anomalies.

Preserve source message type:
- add,
- modify,
- cancel,
- execute,
- snapshot,
- trade.

Different venue semantics remain explicit.
