#!/usr/bin/env python3
"""Show roadmap progress and dependency-ready FlowBook tasks by track."""

from __future__ import annotations

import argparse
import subprocess

from roadmap_lib import ROOT, dependency_ready, parse_tasks

TRACK_ARGS = {
    "core": "Core MVP",
    "validation": "Validation",
    "scale-up": "Scale-up",
    "optional": "Optional",
}


def run(*cmd: str) -> str:
    return subprocess.run(cmd, cwd=ROOT, text=True, capture_output=True, check=False).stdout.strip()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--track", choices=["core", "validation", "scale-up", "optional", "all"], default="core"
    )
    parser.add_argument("--all-ready", action="store_true")
    args = parser.parse_args()

    tasks = parse_tasks()
    counts = {"done": 0, "progress": 0, "blocked": 0, "todo": 0}
    track_counts: dict[str, int] = {}
    for task in tasks.values():
        track_counts[task.track] = track_counts.get(task.track, 0) + 1
        if task.status.startswith("[x]"):
            counts["done"] += 1
        elif task.status.startswith("[-]"):
            counts["progress"] += 1
        elif task.status.startswith("[!]"):
            counts["blocked"] += 1
        else:
            counts["todo"] += 1

    print(
        f"Tasks: {len(tasks)} total | {counts['done']} done | {counts['progress']} in progress | "
        f"{counts['blocked']} blocked | {counts['todo']} not started"
    )
    print("Tracks: " + " | ".join(f"{name}: {count}" for name, count in track_counts.items()))

    selected_track = None if args.track == "all" else TRACK_ARGS[args.track]
    ready = [
        task
        for task in tasks.values()
        if not task.completed
        and not task.blocked
        and (selected_track is None or task.track == selected_track)
        and dependency_ready(tasks, task)
    ]
    if ready:
        shown = ready if args.all_ready else ready[:1]
        for task in shown:
            print(f"Dependency-ready [{task.track}]: {task.task_id} — {task.title} ({task.status})")
    else:
        print(f"Dependency-ready [{selected_track or 'all'}]: none")

    print(f"Branch: {run('git', 'branch', '--show-current') or '(none)'}")
    status = run("git", "status", "--short")
    print("Working tree:\n" + (status or "(clean)"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
