---
name: plan-task
description: Investigate and plan one FlowBook roadmap task without implementation edits.
disable-model-invocation: true
context: fork
allowed-tools: Read Grep Glob Bash
---

Plan FlowBook task `$ARGUMENTS`.

First run:

```bash
python scripts/task_context.py $ARGUMENTS --allow-unmet-deps
```

Then read only the selected relevant docs and inspect existing implementation,
tests, fixtures, and adjacent patterns. Use read-only subagents when broad
investigation would otherwise flood context.

Return a concise implementation plan containing:
1. exact scope and explicit non-goals,
2. files expected to change,
3. interfaces/data models to add or modify,
4. failure/edge cases,
5. targeted tests and fixtures,
6. integrity risks (timestamps, leakage, fills, fees, licensing, reproducibility),
7. final verification commands.

Do not edit implementation files, task ledgers, or Git history.
