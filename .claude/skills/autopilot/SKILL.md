---
name: autopilot
description: Sequentially execute an explicitly bounded set of FlowBook tasks with strict dependency, evidence, review, and one commit per task.
disable-model-invocation: true
allowed-tools: Read Grep Glob Edit Write Bash Skill
---

Run the explicitly bounded FlowBook task sequence: `$ARGUMENTS`.

Accepted examples:
- `1.3-1.6`
- `2.8,2.9,2.10`
- `phase 3` only when the user explicitly requested the entire phase

## Guardrails

1. Resolve and print the exact task set before editing; never expand it.
2. Respect dependencies even when task IDs look sequential.
3. Show each task's track. Never silently pull Validation/Scale-up/Optional work
   into a Core MVP batch.
4. Preserve exactly one task-scoped commit and one evidence manifest per task.
5. Run task-specific acceptance tests plus strict quality gate before each commit.
6. Run required adversarial reviewers and resolve BLOCKER/HIGH findings.
7. Confirm a clean/no-accidental-carryover working tree after each task commit.
8. Stop immediately on incomplete dependency, ambiguous source semantics,
   missing acceptance evidence, integrity/test failure, license uncertainty,
   overlapping unrelated user changes, merge conflict, or push/auth failure.
9. Never repair a bad research result by relaxing chronology/leakage/fill/cost/
   selection assumptions.

For each task reproduce the full `/task <id>` completion contract, including
`record_task_evidence.py` and task-state synchronization.

After the requested set is complete, run:

```bash
python scripts/quality_gate.py --mode repo --strict-tools
python scripts/project_status.py --track core
```

Return a compact table: task, track, evidence manifest, commit, checks, reviewer,
push state.
