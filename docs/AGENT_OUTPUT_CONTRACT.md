# Agent Output Contract

A task is not complete because code exists or Claude says it is complete. Every
roadmap task must leave machine-checkable evidence.

## Required completion bundle

For implementation/research tasks, completion requires all applicable items:

1. **Implementation** — one canonical implementation path; no shadow/duplicate stack.
2. **Tests** — a positive case plus at least one plausible wrong-implementation/edge case.
3. **Artifact/output** — the file/table/model/report named by the task contract.
4. **Provenance** — dataset/config/run/code/environment identifiers needed to reproduce it.
5. **Adversarial review** — data/leakage/execution/statistics reviewer for sensitive surfaces.
6. **Command evidence** — exact checks run and pass/fail state.
7. **Task-state sync** — both task ledgers and generated progress summary agree.
8. **One task commit** — task-scoped diff only.

## No fake completion

Claude must not mark a task complete when:

- required tooling was skipped in strict mode,
- a dependency is incomplete,
- a HIGH/BLOCKER adversarial finding remains,
- acceptance tests are missing or only test happy-path imports,
- output is a placeholder or fabricated research result,
- raw/restricted data or secrets would need to be committed,
- an optional component is being used to block a Core MVP task,
- source semantics are ambiguous enough that implementation would require guessing.

## Evidence format

At task completion, report:

```text
Task:
Track:
Files changed:
Outputs produced:
Tests/checks:
Adversarial review:
Known limitations:
Commit:
Push state:
```

## Task tracks

- `Core MVP` — default dependency path and release-critical.
- `Validation` — portability/independent validation; does not block the core path.
- `Scale-up` — larger/more complex source after core works.
- `Optional` — useful comparison; never a dependency of `Core MVP`.
