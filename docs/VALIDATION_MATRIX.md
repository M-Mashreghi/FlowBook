
# Validation Matrix

| Risk | Guard | Blocking |
|---|---|---:|
| Future-book feature leakage | causal feature tests | Yes |
| Label overlaps split | purge engine | Yes |
| Random tick split | split validator | Yes |
| Sequence gap | reconstruction guard | Yes |
| Crossed book silently repaired | source policy | Yes |
| Resolution leakage | Polymarket field blacklist | Yes |
| Full-sample scaling | preprocessing fit audit | Yes |
| Touch assumed fill | passive fill validator | Yes |
| Negative latency | timing validator | Yes |
| Infinite depth | visible-depth/cap rule | Yes |
| Fees omitted | execution config validator | Yes |
| ETF-style semantics forced on prediction market | dataset adapter contract | Yes |
| Test tuning | run/search registry | Yes |
| Restricted raw data committed | repo/license audit | Yes |
