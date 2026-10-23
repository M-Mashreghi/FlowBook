# Reproducibility Contract

## Environment identity

Every completed research run records:

- code commit,
- Python version,
- platform,
- dependency lock hash when a lockfile exists,
- deterministic environment fingerprint,
- dataset manifest IDs/hashes,
- all feature/label/split/model/execution config hashes,
- random seed(s).

A missing lockfile is a visible limitation, never represented by a fabricated
hash. Task 1.1 should create/refresh a project lockfile using the project's
chosen package-manager workflow when the required resolver is available.

## Determinism tiers

1. **Structural deterministic** — same inputs produce byte/value-identical
   canonical data/fixture output.
2. **CPU numeric deterministic** — model/backtest fixtures repeat within a
   declared tolerance.
3. **Optional accelerator model** — nondeterminism must be explicitly declared,
   bounded, and excluded from deterministic Core MVP gates if unavoidable.

## Saved-run rule

Reports and dashboards consume saved artifacts. They must not silently refit a
model or run a different backtest path while rendering results.
