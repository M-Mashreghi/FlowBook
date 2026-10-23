---
name: spec-to-task
description: Convert an informal FlowBook feature idea into a precise, testable task proposal before coding.
disable-model-invocation: true
context: fork
allowed-tools: Read Grep Glob Bash
---

Turn this idea into an implementation-ready FlowBook task proposal:

`$ARGUMENTS`

Inspect the roadmap and architecture first. Do not edit code or roadmap files.

Produce:
- proposed task title,
- why it belongs in the project and likely phase,
- track (`Core MVP`, `Validation`, `Scale-up`, or `Optional`),
- dependencies,
- exact implementation contract,
- expected outputs/artifact paths,
- explicit non-goals,
- interfaces/files likely affected,
- deterministic acceptance tests,
- research-integrity risks,
- definition of done,
- whether this duplicates or should modify an existing task.

Prefer extending an existing task when the idea is already covered. Do not create
roadmap churn merely because the user phrased an existing requirement differently.
