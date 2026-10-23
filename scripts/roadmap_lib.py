from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TASK_FILE = ROOT / "docs" / "PROJECT_PHASES_AND_TASKS.md"
LEDGER_FILE = ROOT / "docs" / "TASKS.md"
DEPENDENCY_FILE = ROOT / "docs" / "TASK_DEPENDENCIES.md"

ALLOWED_TRACKS = {"Core MVP", "Validation", "Scale-up", "Optional"}


@dataclass(frozen=True)
class Task:
    task_id: str
    title: str
    status: str
    dependencies: tuple[str, ...]
    track: str
    body: str

    @property
    def phase(self) -> int:
        return int(self.task_id.split(".", 1)[0])

    @property
    def completed(self) -> bool:
        return self.status.startswith("[x]")

    @property
    def blocked(self) -> bool:
        return self.status.startswith("[!]")


def parse_tasks(text: str | None = None) -> dict[str, Task]:
    text = TASK_FILE.read_text(encoding="utf-8") if text is None else text
    matches = list(re.finditer(r"^### Task (\d+\.\d+): (.+)$", text, flags=re.M))
    tasks: dict[str, Task] = {}
    for index, match in enumerate(matches):
        if index + 1 < len(matches):
            end = matches[index + 1].start()
        else:
            summary_start = text.find("\n## Progress Summary", match.start())
            end = summary_start if summary_start != -1 else len(text)
        body = text[match.start() : end].rstrip()
        status_match = re.search(r"^\*\*Status:\*\* `([^`]+)`", body, flags=re.M)
        dep_match = re.search(r"^\*\*Depends on:\*\* `([^`]+)`", body, flags=re.M)
        track_match = re.search(r"^\*\*Track:\*\* `([^`]+)`", body, flags=re.M)
        raw_deps = dep_match.group(1) if dep_match else "None"
        dependencies = () if raw_deps == "None" else tuple(x.strip() for x in raw_deps.split(","))
        task = Task(
            task_id=match.group(1),
            title=match.group(2).strip(),
            status=status_match.group(1) if status_match else "unknown",
            dependencies=dependencies,
            track=track_match.group(1) if track_match else "unknown",
            body=body,
        )
        if task.task_id in tasks:
            raise ValueError(f"duplicate task id: {task.task_id}")
        tasks[task.task_id] = task
    return tasks


def dependency_cycle(tasks: dict[str, Task]) -> list[str] | None:
    visiting: set[str] = set()
    visited: set[str] = set()
    stack: list[str] = []

    def visit(task_id: str) -> list[str] | None:
        if task_id in visited:
            return None
        if task_id in visiting:
            start = stack.index(task_id)
            return stack[start:] + [task_id]
        visiting.add(task_id)
        stack.append(task_id)
        for dep in tasks[task_id].dependencies:
            if dep in tasks:
                cycle = visit(dep)
                if cycle:
                    return cycle
        stack.pop()
        visiting.remove(task_id)
        visited.add(task_id)
        return None

    for task_id in tasks:
        cycle = visit(task_id)
        if cycle:
            return cycle
    return None


def dependency_closure(tasks: dict[str, Task], target: str) -> set[str]:
    if target not in tasks:
        raise KeyError(target)
    out: set[str] = set()

    def add(task_id: str) -> None:
        if task_id in out:
            return
        for dep in tasks[task_id].dependencies:
            add(dep)
        out.add(task_id)

    add(target)
    return out


def dependency_ready(tasks: dict[str, Task], task: Task) -> bool:
    return all(tasks[dep].completed for dep in task.dependencies)


def unmet_dependencies(tasks: dict[str, Task], task: Task) -> list[str]:
    return [dep for dep in task.dependencies if dep not in tasks or not tasks[dep].completed]


def generated_dependency_markdown(tasks: dict[str, Task]) -> str:
    rows = [
        "# Task Dependencies",
        "",
        "> Generated from `docs/PROJECT_PHASES_AND_TASKS.md`. Do not edit dependencies here.",
        "",
        "| Task | Track | Depends on |",
        "|---|---|---|",
    ]
    for task in tasks.values():
        deps = ", ".join(task.dependencies) if task.dependencies else "None"
        rows.append(f"| {task.task_id} — {task.title} | {task.track} | {deps} |")
    return "\n".join(rows) + "\n"


def progress_counts(tasks: dict[str, Task]) -> dict[int, tuple[int, int]]:
    counts: dict[int, list[int]] = {phase: [0, 0] for phase in range(1, 9)}
    for task in tasks.values():
        counts.setdefault(task.phase, [0, 0])[0] += 1
        if task.completed:
            counts[task.phase][1] += 1
    return {phase: (values[0], values[1]) for phase, values in counts.items()}


PHASE_NAMES = {
    1: "Foundation, Data Contracts & Research Protocol",
    2: "Dataset Adapters, Book Reconstruction & Data Quality",
    3: "Microstructure Features, Labels & Leakage-Safe Splits",
    4: "Forecast Models, Calibration & Liquidity State",
    5: "Execution Models, Fill Simulation & Cost Accounting",
    6: "Replay Backtesting, PnL & Execution Benchmarks",
    7: "Robustness, Statistics & Reproducible Research",
    8: "Dashboard, CLI, CI/CD & Portfolio Release",
}


def generated_progress_summary(tasks: dict[str, Task]) -> str:
    counts = progress_counts(tasks)
    lines = [
        "## Progress Summary",
        "",
        "| Phase | Tasks | Completed |",
        "|---|---:|---:|",
    ]
    total_tasks = 0
    total_done = 0
    for phase in sorted(counts):
        task_count, done_count = counts[phase]
        total_tasks += task_count
        total_done += done_count
        lines.append(
            f"| {phase} — {PHASE_NAMES.get(phase, 'Phase')} | {task_count} | {done_count} |"
        )
    lines.append(f"| **Total** | **{total_tasks}** | **{total_done}** |")
    return "\n".join(lines) + "\n"
