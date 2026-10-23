#!/usr/bin/env python3
"""Emit tiny state after Claude Code context compaction."""

from __future__ import annotations

import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run(*cmd: str) -> str:
    return subprocess.run(
        cmd,
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    ).stdout.strip()


print("FlowBook compact-context reminder:")
print("- Preserve active task ID, exact scope, modified files, blockers, and verification results.")
print("- Re-run task_context.py before making assumptions after compaction.")
print(f"- Branch: {run('git', 'branch', '--show-current') or '(none)'}")
print("- Working tree:")
print(run("git", "status", "--short") or "(clean)")
