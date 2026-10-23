---
name: mvp-run
description: Execute the next bounded number of dependency-ready Core MVP tasks only; never pull validation, scale-up, or optional branches into the batch.
disable-model-invocation: true
allowed-tools: Read Grep Glob Edit Write Bash Skill
---

Execute the next `$ARGUMENTS` **Core MVP** tasks. If `$ARGUMENTS` is empty or not
a positive integer, use 3. Never execute more than 5 tasks in one invocation.

Before editing:

```bash
python scripts/project_status.py --track core --all-ready
```

Then repeatedly:
1. select the first dependency-ready `Core MVP` task,
2. execute the complete `/task` contract (implementation, acceptance tests,
   strict quality gate, reviewer, evidence manifest, state sync, one commit),
3. recompute core status,
4. stop after the requested count.

Hard rules:
- Never execute `Validation`, `Scale-up`, or `Optional` tasks.
- Never use `--allow-unmet-deps`.
- Stop on the first blocker/failure/push problem.
- Never exceed 5 tasks even if the user says "keep going" through this skill;
  they can invoke another bounded batch after reviewing results.

Finish with repository-wide strict verification and a compact per-task evidence
table.
