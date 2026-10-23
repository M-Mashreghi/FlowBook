#!/usr/bin/env python3
"""Run final evidence commands and write a machine-readable task evidence bundle."""

from __future__ import annotations

import argparse
import json
import subprocess
from datetime import UTC, datetime

from roadmap_lib import ROOT, parse_tasks, unmet_dependencies

PATH_PREFIXES = (
    "src/",
    "tests/",
    "docs/",
    "reports/",
    "configs/",
    "scripts/",
    ".github/",
    ".claude/",
)


def validate_output(value: str) -> None:
    if value.startswith("artifact:"):
        return
    normalized = value.replace("\\", "/")
    if normalized in {
        "pyproject.toml",
        "README.md",
        "CLAUDE.md",
        "Makefile",
    } or normalized.startswith(PATH_PREFIXES):
        if not (ROOT / value).exists():
            raise SystemExit(f"Declared output path does not exist: {value}")


def run_check(command: str) -> dict[str, object]:
    result = subprocess.run(
        command,
        cwd=ROOT,
        text=True,
        capture_output=True,
        shell=True,
        check=False,
    )
    evidence = {
        "command": command,
        "returncode": result.returncode,
        "stdout_tail": result.stdout[-4000:],
        "stderr_tail": result.stderr[-4000:],
    }
    if result.returncode != 0:
        print(result.stdout)
        print(result.stderr)
        raise SystemExit(f"Evidence check failed ({result.returncode}): {command}")
    return evidence


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("task_id")
    parser.add_argument(
        "--output",
        action="append",
        default=[],
        help="produced path or artifact:<description>; repeatable",
    )
    parser.add_argument(
        "--check-cmd",
        action="append",
        default=[],
        help="final command to execute and record; repeatable",
    )
    parser.add_argument(
        "--review", action="append", default=[], help="reviewer + result; repeatable"
    )
    parser.add_argument(
        "--limitation", action="append", default=[], help="known limitation; repeatable"
    )
    args = parser.parse_args()

    tasks = parse_tasks()
    task = tasks.get(args.task_id)
    if task is None:
        raise SystemExit(f"Unknown task: {args.task_id}")
    unmet = unmet_dependencies(tasks, task)
    if unmet:
        raise SystemExit(
            f"Cannot record completion evidence with unmet dependencies: {', '.join(unmet)}"
        )
    if not args.output:
        raise SystemExit("At least one --output is required")
    if not args.check_cmd:
        raise SystemExit("At least one --check-cmd is required")

    for output in args.output:
        validate_output(output)
    checks = [run_check(command) for command in args.check_cmd]

    payload = {
        "schema_version": 2,
        "task_id": task.task_id,
        "title": task.title,
        "track": task.track,
        "recorded_at": datetime.now(UTC).isoformat(),
        "outputs": args.output,
        "checks": checks,
        "reviews": args.review,
        "known_limitations": args.limitation,
        "commit": "self",
    }
    path = ROOT / "reports" / "task_evidence" / f"{task.task_id}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(path.relative_to(ROOT))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
