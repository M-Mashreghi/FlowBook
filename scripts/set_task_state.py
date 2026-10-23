#!/usr/bin/env python3
"""Synchronize one task status and regenerate FlowBook progress metadata."""

from __future__ import annotations

import argparse
import re

from roadmap_lib import LEDGER_FILE, TASK_FILE, generated_progress_summary, parse_tasks

STATUS_TEXT = {
    "todo": ("[ ]", "Not Started"),
    "progress": ("[-]", "In Progress"),
    "done": ("[x]", "Completed"),
    "blocked": ("[!]", "Push Blocked"),
}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("task_id")
    parser.add_argument("state", choices=STATUS_TEXT)
    parser.add_argument(
        "--github", choices=["verified", "local-only", "blocked", "—"], default=None
    )
    args = parser.parse_args()

    marker, label = STATUS_TEXT[args.state]
    source = TASK_FILE.read_text(encoding="utf-8")
    task_re = re.compile(
        rf"(^### Task {re.escape(args.task_id)}:.*?^\*\*Status:\*\* )`[^`]+`",
        flags=re.M | re.S,
    )
    source_new, count = task_re.subn(rf"\g<1>`{marker} {label}`", source, count=1)
    if count != 1:
        raise SystemExit(f"Task not found in source ledger: {args.task_id}")

    # Recompute summary from the prospective new source text.
    summary = generated_progress_summary(parse_tasks(source_new))
    source_new = re.sub(r"## Progress Summary.*\Z", summary, source_new, flags=re.S)

    ledger = LEDGER_FILE.read_text(encoding="utf-8")
    row_re = re.compile(rf"^- \[[ x!\-]\] \*\*Task {re.escape(args.task_id)}\*\*.*$", re.M)
    match = row_re.search(ledger)
    if not match:
        raise SystemExit(f"Task not found in progress ledger: {args.task_id}")
    row = match.group(0)
    row = re.sub(r"^- \[[ x!\-]\]", f"- {marker}", row)
    if args.state == "done":
        row = re.sub(r"Commit: `[^`]+`", "Commit: `self`", row)
        github = args.github or "local-only"
        row = re.sub(r"GitHub: `[^`]+`", f"GitHub: `{github}`", row)
    elif args.state == "blocked":
        row = re.sub(r"Commit: `[^`]+`", "Commit: `self`", row)
        row = re.sub(r"GitHub: `[^`]+`", "GitHub: `blocked`", row)
    else:
        # Clear stale completion/push metadata when reopening or starting work.
        row = re.sub(r"Commit: `[^`]+`", "Commit: `—`", row)
        github = args.github if args.github is not None else "—"
        row = re.sub(r"GitHub: `[^`]+`", f"GitHub: `{github}`", row)

    ledger_new = ledger[: match.start()] + row + ledger[match.end() :]
    TASK_FILE.write_text(source_new, encoding="utf-8")
    LEDGER_FILE.write_text(ledger_new, encoding="utf-8")
    print(f"Updated task {args.task_id}: {marker} {label}; progress summary regenerated")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
