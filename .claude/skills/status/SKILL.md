---
name: status
description: Show FlowBook roadmap progress, Git state, blockers, and the next dependency-ready task.
allowed-tools: Bash(python scripts/project_status.py) Bash(git status *) Bash(git log *)
---

Run:

```bash
python scripts/project_status.py
```

Then summarize only what is actionable:
- roadmap counts,
- current/in-progress or blocked task,
- next dependency-ready task,
- whether the working tree is clean.

Do not modify files.
