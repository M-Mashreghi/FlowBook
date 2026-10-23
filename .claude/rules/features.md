---
paths:
  - "src/flowbook/features/**/*"
  - "configs/features/**/*"
  - "tests/leakage/**/*"
---


# Feature Rules

Features at t use only events/book states available through t.

No centered windows.
No future normalization.
No post-resolution metadata.
No future trade volume.

Every feature records:
- name/version,
- timestamp,
- lookback,
- source fields.
