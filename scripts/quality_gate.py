#!/usr/bin/env python3
"""Deterministic project checks used by Claude Code and CI."""

from __future__ import annotations

import argparse
import importlib.util
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run(label: str, cmd: list[str]) -> bool:
    executable = cmd[0]
    available = executable == sys.executable or shutil.which(executable) is not None
    if not available:
        print(f"[FAIL] {label}: executable not found: {executable}")
        return False
    print(f"\n== {label} ==\n$ {' '.join(cmd)}")
    result = subprocess.run(cmd, cwd=ROOT, check=False)
    if result.returncode:
        print(f"[FAIL] {label} ({result.returncode})")
        return False
    print(f"[PASS] {label}")
    return True


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["changed", "repo"], default="repo")
    parser.add_argument(
        "--strict-tools",
        action="store_true",
        help="fail rather than skip when Ruff/Mypy are unavailable; required for task completion/CI",
    )
    args = parser.parse_args()

    checks: list[tuple[str, list[str], str | None]] = [
        ("project structure", [sys.executable, "scripts/validate_project.py"], None),
        ("compile", [sys.executable, "-m", "compileall", "-q", "src", "scripts"], None),
        ("ruff lint", [sys.executable, "-m", "ruff", "check", "."], "ruff"),
        ("ruff format", [sys.executable, "-m", "ruff", "format", "--check", "."], "ruff"),
        ("mypy", [sys.executable, "-m", "mypy", "src", "scripts"], "mypy"),
    ]
    checks.append(
        (
            "pytest",
            [sys.executable, "-m", "pytest"]
            if args.mode == "repo"
            else [sys.executable, "-m", "pytest", "-q"],
            None,
        )
    )

    ok = True
    for label, cmd, module in checks:
        if module and importlib.util.find_spec(module) is None:
            if args.strict_tools:
                print(f"[FAIL] {label}: Python module {module} is not installed")
                ok = False
            else:
                print(f"[SKIP] {label}: Python module {module} is not installed (non-strict mode)")
            continue
        ok = run(label, cmd) and ok

    in_git = subprocess.run(
        ["git", "rev-parse", "--is-inside-work-tree"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if in_git.returncode == 0:
        diff = subprocess.run(["git", "diff", "--check"], cwd=ROOT, check=False)
        if diff.returncode:
            print("[FAIL] git diff --check")
            ok = False
        else:
            print("[PASS] git diff --check")
    else:
        print("[SKIP] git diff --check: repository has not been initialized yet")

    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
