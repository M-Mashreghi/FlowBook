#!/usr/bin/env python3
"""Print a compact, task-specific context bundle for Claude Code."""
from __future__ import annotations

import argparse
import re
import subprocess
from pathlib import Path

from roadmap_lib import ROOT, parse_tasks, unmet_dependencies

BASE_DOCS = [
    "docs/ARCHITECTURE.md",
    "docs/PRACTICAL_MVP.md",
    "docs/AGENT_OUTPUT_CONTRACT.md",
]
PHASE_DOCS = {
    1: [
        "docs/DATA_CONTRACT.md",
        "docs/TIMESTAMP_AND_SEQUENCE_POLICY.md",
        "docs/REPRODUCIBILITY.md",
        "docs/GIT_WORKFLOW.md",
    ],
    2: [
        "docs/DATASETS.md",
        "docs/DATA_CONTRACT.md",
        "docs/ORDER_BOOK_CONTRACT.md",
        "docs/DATA_QUALITY_POLICY.md",
        "docs/TIMESTAMP_AND_SEQUENCE_POLICY.md",
    ],
    3: ["docs/FEATURE_SPEC.md", "docs/LABEL_SPEC.md", "docs/SPLIT_AND_LEAKAGE_POLICY.md"],
    4: [
        "docs/MODELING_POLICY.md",
        "docs/CALIBRATION_POLICY.md",
        "docs/EVALUATION_PROTOCOL.md",
        "docs/LIQUIDITY_REGIMES.md",
    ],
    5: [
        "docs/EXECUTION_SIMULATION.md",
        "docs/ORDER_BOOK_CONTRACT.md",
        "docs/TIMESTAMP_AND_SEQUENCE_POLICY.md",
    ],
    6: [
        "docs/BACKTEST_POLICY.md",
        "docs/EXECUTION_SIMULATION.md",
        "docs/TIMESTAMP_AND_SEQUENCE_POLICY.md",
        "docs/REPRODUCIBILITY.md",
    ],
    7: [
        "docs/PERFORMANCE_STATISTICS.md",
        "docs/EVALUATION_PROTOCOL.md",
        "docs/BACKTEST_POLICY.md",
        "docs/REPRODUCIBILITY.md",
    ],
    8: [
        "docs/DASHBOARD_SPEC.md",
        "docs/DEPLOYMENT.md",
        "docs/DEMO_PLAN.md",
        "docs/GIT_WORKFLOW.md",
        "docs/REPRODUCIBILITY.md",
    ],
}
KEYWORD_DOCS = {
    "polymarket": ["docs/DATASETS.md", "docs/LABEL_SPEC.md", "docs/EXECUTION_SIMULATION.md"],
    "lobster": ["docs/DATASETS.md", "docs/ORDER_BOOK_CONTRACT.md"],
    "china": ["docs/DATASETS.md", "docs/DATA_LICENSE_POLICY.md"],
    "timestamp": ["docs/TIMESTAMP_AND_SEQUENCE_POLICY.md", "docs/DATA_CONTRACT.md"],
    "sequence": ["docs/TIMESTAMP_AND_SEQUENCE_POLICY.md", "docs/ORDER_BOOK_CONTRACT.md"],
    "book": ["docs/ORDER_BOOK_CONTRACT.md", "docs/DATA_CONTRACT.md"],
    "feature": ["docs/FEATURE_SPEC.md", "docs/SPLIT_AND_LEAKAGE_POLICY.md"],
    "label": ["docs/LABEL_SPEC.md", "docs/SPLIT_AND_LEAKAGE_POLICY.md"],
    "split": ["docs/SPLIT_AND_LEAKAGE_POLICY.md"],
    "purge": ["docs/SPLIT_AND_LEAKAGE_POLICY.md"],
    "calibration": ["docs/CALIBRATION_POLICY.md"],
    "model": ["docs/MODELING_POLICY.md", "docs/EVALUATION_PROTOCOL.md"],
    "metric": ["docs/EVALUATION_PROTOCOL.md", "docs/PERFORMANCE_STATISTICS.md"],
    "fee": ["docs/EXECUTION_SIMULATION.md"],
    "fill": ["docs/EXECUTION_SIMULATION.md"],
    "execution": ["docs/EXECUTION_SIMULATION.md", "docs/BACKTEST_POLICY.md"],
    "backtest": ["docs/BACKTEST_POLICY.md"],
    "dashboard": ["docs/DASHBOARD_SPEC.md"],
    "stat": ["docs/PERFORMANCE_STATISTICS.md"],
}


def git(cmd: list[str]) -> str:
    try:
        result = subprocess.run(cmd, cwd=ROOT, text=True, capture_output=True, check=False)
        return result.stdout.strip() or result.stderr.strip() or "(none)"
    except OSError:
        return "(git unavailable)"


def relevant_docs(task) -> list[str]:
    docs = BASE_DOCS + PHASE_DOCS.get(task.phase, [])
    contract_match = re.search(
        r"\*\*Task-Specific Implementation Contract\*\*(.*?)(?:\n\*\*Expected Outputs\*\*)",
        task.body,
        flags=re.S,
    )
    contract = contract_match.group(1) if contract_match else ""
    haystack = f"{task.title}\n{contract}".lower()
    for keyword, extra in KEYWORD_DOCS.items():
        if re.search(r"\b" + re.escape(keyword) + r"\b", haystack):
            docs.extend(extra)
    out: list[str] = []
    for item in docs:
        if item not in out and (ROOT / item).exists():
            out.append(item)
    return out


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("task_id")
    parser.add_argument("--full-docs", action="store_true")
    parser.add_argument(
        "--allow-unmet-deps",
        action="store_true",
        help="planning/debug escape hatch; never use to mark a task complete",
    )
    args = parser.parse_args()

    tasks = parse_tasks()
    task = tasks.get(args.task_id)
    if task is None:
        print(f"Unknown task: {args.task_id}")
        return 2

    unmet = unmet_dependencies(tasks, task)
    if unmet and not args.allow_unmet_deps:
        print(f"BLOCKED: task {task.task_id} has incomplete dependencies: {', '.join(unmet)}")
        print("Use --allow-unmet-deps only for planning/debugging, never for completion.")
        return 3

    print(f"# Active task: {task.task_id} — {task.title}")
    print(f"Track: {task.track}")
    print(f"Status: {task.status}")
    print(f"Dependencies: {', '.join(task.dependencies) if task.dependencies else 'None'}")
    if task.dependencies:
        print("Dependency status:")
        for dep in task.dependencies:
            dependency = tasks.get(dep)
            print(f"- {dep}: {dependency.status if dependency else 'UNKNOWN'}")

    print("\n## Exact task contract\n")
    print(task.body)

    docs = relevant_docs(task)
    print("\n## Read next (minimum relevant context)")
    for doc in docs:
        print(f"- {doc}")

    print("\n## Mandatory completion evidence")
    print("- task-specific tests + exact command output")
    print("- python scripts/quality_gate.py --mode changed --strict-tools")
    print("- relevant adversarial reviewer for research-sensitive changes")
    print("- git diff --check")
    print("- produced artifact/output paths")

    print("\n## Git snapshot")
    print(f"Branch: {git(['git', 'branch', '--show-current'])}")
    print("Status:")
    print(git(["git", "status", "--short"]))
    print("Remotes:")
    print(git(["git", "remote", "-v"]))

    if args.full_docs:
        for doc in docs:
            print(f"\n--- {doc} ---")
            print((ROOT / doc).read_text(encoding="utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
