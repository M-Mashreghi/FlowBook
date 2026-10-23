from __future__ import annotations

import json
import re
import tomllib

from roadmap_lib import (
    ALLOWED_TRACKS,
    DEPENDENCY_FILE,
    LEDGER_FILE,
    ROOT,
    TASK_FILE,
    dependency_cycle,
    generated_dependency_markdown,
    generated_progress_summary,
    parse_tasks,
)

REQUIRED = [
    "README.md",
    "CLAUDE.md",
    "PROJECT_STRUCTURE.md",
    "pyproject.toml",
    "docs/PROJECT_PHASES_AND_TASKS.md",
    "docs/TASKS.md",
    "docs/TASK_DEPENDENCIES.md",
    "docs/AGENT_OUTPUT_CONTRACT.md",
    "docs/REPRODUCIBILITY.md",
    "docs/VIBE_CODING.md",
    "docs/DATASETS.md",
    "docs/PRACTICAL_MVP.md",
    "docs/DATA_CONTRACT.md",
    "docs/SPLIT_AND_LEAKAGE_POLICY.md",
    "docs/EXECUTION_SIMULATION.md",
    "docs/GIT_WORKFLOW.md",
    ".claude/settings.json",
    ".claude/skills/task/SKILL.md",
    ".claude/skills/autopilot/SKILL.md",
    ".claude/skills/mvp-run/SKILL.md",
    ".claude/skills/verify/SKILL.md",
    "scripts/roadmap_lib.py",
    "scripts/task_context.py",
    "scripts/project_status.py",
    "scripts/quality_gate.py",
    "scripts/set_task_state.py",
    "scripts/record_task_evidence.py",
]


def fail(message: str) -> None:
    print(message)
    raise SystemExit(1)


missing = [path for path in REQUIRED if not (ROOT / path).exists()]
if missing:
    fail(f"Missing required files: {missing}")

with open(ROOT / "pyproject.toml", "rb") as pyproject_handle:
    tomllib.load(pyproject_handle)

with open(ROOT / ".claude/settings.json", encoding="utf-8") as handle:
    settings = json.load(handle)

# ---- Task graph / contracts -------------------------------------------------
tasks = parse_tasks()
if not tasks:
    fail("No roadmap tasks found")

for task in tasks.values():
    if task.track not in ALLOWED_TRACKS:
        fail(f"Unknown track for {task.task_id}: {task.track}")
    for dep in task.dependencies:
        if dep not in tasks:
            fail(f"Unknown dependency for {task.task_id}: {dep}")
    for required_heading in (
        "**Task-Specific Implementation Contract**",
        "**Expected Outputs**",
        "**Acceptance Tests**",
        "**Non-Goals**",
        "**Required Verification**",
        "**Definition of Done**",
    ):
        if required_heading not in task.body:
            fail(f"Task {task.task_id} missing section: {required_heading}")

cycle = dependency_cycle(tasks)
if cycle:
    fail("Dependency cycle: " + " -> ".join(cycle))

# Core tasks may not be held hostage by optional/validation/scale-up branches.
for task in tasks.values():
    if task.track != "Core MVP":
        continue
    for dep in task.dependencies:
        if tasks[dep].track != "Core MVP":
            fail(
                f"Core MVP task {task.task_id} depends on non-core task {dep} ({tasks[dep].track})"
            )

# Generated dependency view must be exact.
expected_dependencies = generated_dependency_markdown(tasks)
actual_dependencies = DEPENDENCY_FILE.read_text(encoding="utf-8")
if expected_dependencies != actual_dependencies:
    fail("TASK_DEPENDENCIES.md is stale; regenerate it from PROJECT_PHASES_AND_TASKS.md")

# Progress summary must match current status, not hand-maintained numbers.
task_text = TASK_FILE.read_text(encoding="utf-8")
summary_match = re.search(r"## Progress Summary.*\Z", task_text, flags=re.S)
if not summary_match or summary_match.group(0).strip() != generated_progress_summary(tasks).strip():
    fail("Progress Summary is stale or inconsistent with task statuses")

# ---- Ledger integrity -------------------------------------------------------
ledger = LEDGER_FILE.read_text(encoding="utf-8")
ledger_rows = re.findall(
    r"^- (\[[ x!\-]\]) \*\*Task (\d+\.\d+)\*\* — (.*?) — Commit: `([^`]+)` — GitHub: `([^`]+)`$",
    ledger,
    flags=re.M,
)
if len(ledger_rows) != len(tasks):
    fail("Task ledger row count does not match roadmap")
ledger_by_id = {
    task_id: (status, title, commit, github)
    for status, task_id, title, commit, github in ledger_rows
}
if set(ledger_by_id) != set(tasks):
    fail("Task ledger IDs do not match roadmap")

for task_id, task in tasks.items():
    status, title, commit, github = ledger_by_id[task_id]
    source_marker = task.status[:3]
    if status != source_marker:
        fail(f"Task status mismatch for {task_id}: {task.status} vs {status}")
    if title != task.title:
        fail(f"Task title mismatch for {task_id}: {task.title!r} vs {title!r}")
    evidence = ROOT / "reports" / "task_evidence" / f"{task_id}.json"
    if task.completed:
        if commit != "self" or github not in {"verified", "local-only"}:
            fail(f"Completed task {task_id} needs Commit:self and concrete GitHub state")
        if not evidence.exists():
            fail(
                f"Completed task {task_id} is missing evidence manifest: {evidence.relative_to(ROOT)}"
            )
    elif task.blocked:
        if commit != "self" or github != "blocked":
            fail(f"Blocked task {task_id} needs Commit:self and GitHub:blocked")
    elif commit != "—" or github != "—":
        fail(f"Open task {task_id} contains stale commit/GitHub metadata")

# ---- Internal markdown / configs -------------------------------------------
link_pattern = re.compile(r"\[[^\]]+\]\(([^)]+\.md(?:#[^)]+)?)\)")
for markdown in ROOT.rglob("*.md"):
    text = markdown.read_text(encoding="utf-8")
    for target in link_pattern.findall(text):
        path = target.split("#")[0]
        if path.startswith(("http://", "https://")):
            continue
        if not (markdown.parent / path).resolve().exists():
            fail(f"Broken markdown link: {markdown.relative_to(ROOT)} -> {target}")

for reference in [
    "configs/datasets/polymarket_btc_l2.yaml",
    "configs/features/microstructure_v1.yaml",
    "configs/labels/short_horizon_v1.yaml",
    "configs/models/baselines_v1.yaml",
    "configs/execution/execution_v1.yaml",
]:
    if not (ROOT / reference).exists():
        fail(f"Missing config: {reference}")

# No contradictory build order in dataset docs.
datasets = (ROOT / "docs/DATASETS.md").read_text(encoding="utf-8")
if "Synthetic Fixtures\n→ LOBSTER Sample\n→ Polymarket" in datasets:
    fail("DATASETS.md contradicts PRACTICAL_MVP.md build order")

# ---- Claude customization sanity -------------------------------------------
for skill in (ROOT / ".claude/skills").glob("*/SKILL.md"):
    text = skill.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        fail(f"Skill missing YAML frontmatter: {skill.relative_to(ROOT)}")
    frontmatter = text.split("---", 2)[1]
    if "description:" not in frontmatter:
        fail(f"Skill missing description: {skill.relative_to(ROOT)}")

for agent in (ROOT / ".claude/agents").glob("*.md"):
    text = agent.read_text(encoding="utf-8")
    if not text.startswith("---\n") or "name:" not in text.split("---", 2)[1]:
        fail(f"Invalid agent frontmatter: {agent.relative_to(ROOT)}")
    if "permissionMode: plan" not in text.split("---", 2)[1]:
        fail(f"Reviewer/explorer agent is not hard read-only plan mode: {agent.relative_to(ROOT)}")

pre_hooks = settings.get("hooks", {}).get("PreToolUse", [])
if not any(
    "Bash" in item.get("matcher", "") and "protect_paths.py" in str(item) for item in pre_hooks
):
    fail("Claude settings must run protected-path guard for Bash as well as Edit/Write")

# ---- Secret/raw-data hygiene ------------------------------------------------
if (ROOT / ".env").exists():
    fail("Secret file must not be committed: .env")
for protected_dir in [ROOT / "data/raw", ROOT / "data/snapshots"]:
    for path in protected_dir.rglob("*"):
        if path.is_file() and path.name != ".gitkeep":
            fail(
                f"Protected raw/snapshot data present in repository tree: {path.relative_to(ROOT)}"
            )

print(
    f"FlowBook validation passed: {len(tasks)} tasks, acyclic graph, tracks valid, "
    "dependency view/ledger/progress synchronized, Claude workflow valid."
)
