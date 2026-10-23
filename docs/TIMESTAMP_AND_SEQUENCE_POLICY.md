
# Timestamp & Sequence Policy

## Time Fields

Preserve all source-provided timestamps.

Priority for event ordering:
1. exchange/source sequence number when authoritative,
2. exchange timestamp,
3. provider/capture timestamp,
4. stable input order only when documented.

## Precision

Do not manufacture nanosecond ordering from millisecond data.

Store source precision.

## Sequence Gap

If sequence `n+1` is missing:
- mark book state invalid after gap,
- do not continue reconstruction as if complete,
- resync only from a valid later snapshot if source supports it.

## Latency

Execution simulation separates:
- feature timestamp,
- prediction completion,
- decision,
- order send,
- order arrival.

Latency is configurable and must not be negative.
