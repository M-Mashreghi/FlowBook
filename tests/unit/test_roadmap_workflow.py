from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

from roadmap_lib import (  # noqa: E402
    DEPENDENCY_FILE,
    dependency_closure,
    dependency_cycle,
    generated_dependency_markdown,
    generated_progress_summary,
    parse_tasks,
)


def test_roadmap_is_acyclic_and_core_does_not_depend_on_branches() -> None:
    tasks = parse_tasks()
    assert len(tasks) == 104
    assert dependency_cycle(tasks) is None
    for task in tasks.values():
        if task.track == "Core MVP":
            assert all(tasks[dep].track == "Core MVP" for dep in task.dependencies)


def test_dependency_view_is_generated_exactly_from_source() -> None:
    tasks = parse_tasks()
    assert DEPENDENCY_FILE.read_text(encoding="utf-8") == generated_dependency_markdown(tasks)


def test_progress_summary_recomputes_completed_count() -> None:
    source = (ROOT / "docs/PROJECT_PHASES_AND_TASKS.md").read_text(encoding="utf-8")
    changed = source.replace(
        "**Status:** `[ ]` Not Started",
        "**Status:** `[x] Completed",
        1,
    )
    # Relative to the live ledger, so the test keeps working as tasks complete.
    before = parse_tasks(source)
    phase1_done = sum(t.completed for t in before.values() if t.task_id.startswith("1."))
    total_done = sum(t.completed for t in before.values())
    summary = generated_progress_summary(parse_tasks(changed))
    phase1_row = f"| 1 — Foundation, Data Contracts & Research Protocol | 13 | {phase1_done + 1} |"
    assert phase1_row in summary
    assert f"| **Total** | **104** | **{total_done + 1}** |" in summary


def test_task_context_hard_fails_on_unmet_dependency() -> None:
    result = subprocess.run(
        [sys.executable, "scripts/task_context.py", "2.8"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    assert result.returncode == 3
    assert "incomplete dependencies: 2.2" in result.stdout


def test_bash_hook_blocks_protected_mutation() -> None:
    payload = {
        "tool_name": "Bash",
        "tool_input": {"command": "echo SECRET > .env"},
    }
    env = dict(os.environ)
    env["CLAUDE_PROJECT_DIR"] = str(ROOT)
    result = subprocess.run(
        [sys.executable, ".claude/hooks/protect_paths.py"],
        cwd=ROOT,
        input=json.dumps(payload),
        text=True,
        capture_output=True,
        env=env,
        check=False,
    )
    assert result.returncode == 2
    assert "protected" in result.stderr.lower()


def test_core_backtest_dependency_closure_excludes_non_core_branches() -> None:
    tasks = parse_tasks()
    closure = dependency_closure(tasks, "6.13")
    assert {"2.4", "2.5", "2.6", "2.7", "4.12", "4.13"}.isdisjoint(closure)
    assert {"2.2", "2.3", "2.8", "2.9", "2.11", "5.3", "5.12"}.issubset(closure)
    assert all(tasks[task_id].track == "Core MVP" for task_id in closure)
