---
name: audit-research-integrity
description: Adversarially audit FlowBook changes for leakage, chronology, market semantics, execution optimism, and unsupported research claims.
context: fork
allowed-tools: Read Grep Glob Bash
---

Adversarially audit the current implementation/diff. Assume a skeptical reviewer
is trying to invalidate the result.

Inspect `git diff`, relevant configs, tests, and policies. Look specifically for:
- future-book, label, resolution, preprocessing, or test leakage,
- random or overlapping time-series splits,
- invented timestamp precision or sequence ordering,
- source semantic loss during normalization,
- silent repair of crossed books or sequence gaps,
- same-tick or touch-equals-fill optimism,
- missing latency, spread, fees, slippage, partial fills, or liquidity caps,
- tuning on test data or best-run cherry-picking,
- metrics without calibration/uncertainty/economic context,
- raw/restricted data or credentials entering Git.

Return findings by severity: BLOCKER, HIGH, MEDIUM, NOTE. For each finding give
file/line evidence, why it matters, and the minimum safe fix. If nothing blocking
is found, state what you inspected; do not merely say "looks good".
