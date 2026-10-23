
# Data Quality Policy

## Blocking Checks

- duplicate sequence ids where prohibited,
- non-monotonic authoritative sequence,
- negative sizes,
- malformed depth,
- impossible price values,
- missing market lifecycle keys,
- unresolved sequence gap in reconstructed book,
- future resolution field leaked into features.

## Warnings / Source-Specific

- locked/crossed book,
- zero depth,
- burst duplicates,
- coarse timestamp collisions,
- unusually large gaps.

## Reporting

Every ingestion writes a quality artifact:

```text
rows_read
rows_valid
rows_rejected
sequence_gaps
crossed_books
duplicate_events
timestamp_precision
coverage_start
coverage_end
```
