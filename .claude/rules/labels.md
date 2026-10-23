---
paths:
  - "src/flowbook/labels/**/*"
  - "configs/labels/**/*"
  - "tests/leakage/**/*"
---


# Label Rules

Every label declares:
- anchor timestamp,
- anchor price,
- horizon type,
- horizon,
- threshold,
- future interval.

Feature computation is frozen before label interval begins.

Label overlap intervals are available to the split/purge engine.
