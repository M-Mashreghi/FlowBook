#!/usr/bin/env python3
"""Cross-platform FlowBook bootstrap for a clean ZIP/clone."""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run(cmd: list[str], *, env: dict[str, str] | None = None) -> None:
    print("$", " ".join(cmd))
    subprocess.run(cmd, cwd=ROOT, env=env, check=True)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--no-git-init",
        action="store_true",
        help="do not initialize a local Git repo when running from a ZIP",
    )
    ap.add_argument(
        "--skip-install",
        action="store_true",
        help="only validate/init; do not create venv or install dependencies",
    )
    args = ap.parse_args()

    if not (ROOT / ".git").exists() and not args.no_git_init:
        print("$ git init -b main")
        init = subprocess.run(["git", "init", "-b", "main"], cwd=ROOT, check=False)
        if init.returncode != 0:
            run(["git", "init"])
        print("Initialized local Git repository. No remote was created or modified.")

    if not args.skip_install:
        venv = ROOT / ".venv"
        if not venv.exists():
            run([sys.executable, "-m", "venv", str(venv)])
        py = venv / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
        run([str(py), "-m", "pip", "install", "--upgrade", "pip"])
        run([str(py), "-m", "pip", "install", "-e", ".[dev]"])
        run([str(py), "-m", "flowbook.cli", "version"])
        run([str(py), "scripts/validate_project.py"])
        run([str(py), "scripts/quality_gate.py", "--mode", "repo", "--strict-tools"])
    else:
        run([sys.executable, "scripts/validate_project.py"])

    print("Bootstrap complete.")
    print("Next: start Claude Code in the repo and run /status, then /plan-task 1.1 or /task 1.1.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
