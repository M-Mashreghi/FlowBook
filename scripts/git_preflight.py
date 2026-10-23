#!/usr/bin/env python3
"""Read-only Git preflight for the one-commit-per-task workflow.

Inspects the current branch, remotes, upstream and working tree, and reports
whether a task commit / push / post-push verification is safe. It never adds,
renames, or rewrites a remote and never pushes: it only reads Git state.
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STAGES = ("commit", "push", "verify")


@dataclass(frozen=True)
class GitState:
    branch: str | None
    remotes: dict[str, str]
    upstream: str | None
    ahead: int | None
    behind: int | None
    dirty: list[str] = field(default_factory=list)
    head: str | None = None
    upstream_head: str | None = None

    @property
    def origin_url(self) -> str | None:
        return self.remotes.get("origin")


def _git(repo: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(["git", *args], cwd=repo, text=True, capture_output=True, check=False)


def _out(repo: Path, *args: str) -> str | None:
    result = _git(repo, *args)
    return result.stdout.strip() if result.returncode == 0 else None


def inspect(repo: Path = ROOT) -> GitState:
    if _out(repo, "rev-parse", "--is-inside-work-tree") != "true":
        raise SystemExit(f"Not a Git work tree: {repo}")

    branch = _out(repo, "symbolic-ref", "--quiet", "--short", "HEAD")

    remotes: dict[str, str] = {}
    for name in (_out(repo, "remote") or "").splitlines():
        url = _out(repo, "remote", "get-url", name)
        if url is not None:
            remotes[name] = url

    upstream = _out(repo, "rev-parse", "--abbrev-ref", "--symbolic-full-name", "@{u}")
    ahead = behind = None
    upstream_head = None
    if upstream:
        counts = _out(repo, "rev-list", "--left-right", "--count", "HEAD...@{u}")
        if counts:
            left, right = counts.split()
            ahead, behind = int(left), int(right)
        upstream_head = _out(repo, "rev-parse", "@{u}")

    status = _out(repo, "status", "--porcelain") or ""
    dirty = [line[3:] for line in status.splitlines() if line.strip()]
    return GitState(
        branch=branch,
        remotes=remotes,
        upstream=upstream,
        ahead=ahead,
        behind=behind,
        dirty=dirty,
        head=_out(repo, "rev-parse", "HEAD"),
        upstream_head=upstream_head,
    )


def problems(state: GitState, stage: str) -> list[str]:
    """Return blocking problems for ``stage``; an empty list means safe to proceed."""
    if stage not in STAGES:
        raise ValueError(f"Unknown stage: {stage}")
    found: list[str] = []
    if state.branch is None:
        found.append("HEAD is detached; check out a branch before committing a task")
    if stage == "commit":
        return found

    if state.origin_url is None:
        found.append(
            "No 'origin' remote is configured; keep the commit local and record "
            "GitHub state 'local-only' (never invent an origin URL)"
        )
        return found
    if state.dirty:
        found.append(f"Working tree has uncommitted changes: {', '.join(state.dirty)}")
    if state.upstream is not None and state.behind:
        found.append(
            f"Branch is {state.behind} commit(s) behind {state.upstream}; "
            "integrate upstream first (never force-push)"
        )
    if stage == "verify":
        if state.upstream is None:
            found.append("Branch has no upstream; the push was not verified")
        elif state.head != state.upstream_head:
            found.append(f"Local HEAD does not match {state.upstream}; the push was not verified")
    return found


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=STAGES, help="workflow step to check")
    parser.add_argument("--repo", type=Path, default=ROOT)
    args = parser.parse_args(argv)

    state = inspect(args.repo)
    print(f"Branch:   {state.branch or '(detached)'}")
    print(f"Origin:   {state.origin_url or '(none)'}")
    print(f"Upstream: {state.upstream or '(none)'}")
    if state.upstream:
        print(f"Ahead/behind: {state.ahead}/{state.behind}")

    found = problems(state, args.stage)
    for problem in found:
        print(f"[BLOCKED] {problem}")
    if not found:
        print(f"[OK] safe to {args.stage}")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
