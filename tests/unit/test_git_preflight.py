from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

from git_preflight import GitState, inspect, main, problems  # noqa: E402


def git(repo: Path, *args: str) -> str:
    result = subprocess.run(
        ["git", "-c", "user.name=t", "-c", "user.email=t@example.com", *args],
        cwd=repo,
        text=True,
        capture_output=True,
        check=True,
    )
    return result.stdout.strip()


def make_repo(path: Path) -> Path:
    path.mkdir()
    git(path, "init", "-q", "-b", "main")
    (path / "a.txt").write_text("a\n", encoding="utf-8")
    git(path, "add", "a.txt")
    git(path, "commit", "-q", "-m", "init")
    return path


def commit(repo: Path, name: str) -> None:
    (repo / name).write_text(name, encoding="utf-8")
    git(repo, "add", name)
    git(repo, "commit", "-q", "-m", name)


@pytest.fixture
def repo_with_origin(tmp_path: Path) -> tuple[Path, Path]:
    origin = tmp_path / "origin.git"
    git(tmp_path, "init", "-q", "--bare", "-b", "main", str(origin))
    repo = make_repo(tmp_path / "work")
    git(repo, "remote", "add", "origin", str(origin))
    git(repo, "push", "-q", "-u", "origin", "main")
    return repo, origin


def test_no_origin_blocks_push_but_allows_commit(tmp_path: Path) -> None:
    repo = make_repo(tmp_path / "work")
    state = inspect(repo)

    assert state.origin_url is None
    assert problems(state, "commit") == []
    assert any("never invent an origin" in p for p in problems(state, "push"))
    # Read-only: inspecting must not create a remote.
    assert git(repo, "remote") == ""


def test_clean_ahead_branch_is_safe_to_push(repo_with_origin: tuple[Path, Path]) -> None:
    repo, _ = repo_with_origin
    commit(repo, "b.txt")
    state = inspect(repo)

    assert (state.branch, state.ahead, state.behind) == ("main", 1, 0)
    assert problems(state, "push") == []
    assert any("not verified" in p for p in problems(state, "verify"))


def test_verify_passes_only_after_push(repo_with_origin: tuple[Path, Path]) -> None:
    repo, _ = repo_with_origin
    commit(repo, "b.txt")
    git(repo, "push", "-q")

    assert problems(inspect(repo), "verify") == []


def test_behind_upstream_blocks_push(tmp_path: Path, repo_with_origin: tuple[Path, Path]) -> None:
    repo, origin = repo_with_origin
    other = tmp_path / "other"
    git(tmp_path, "clone", "-q", str(origin), str(other))
    commit(other, "c.txt")
    git(other, "push", "-q")
    git(repo, "fetch", "-q")

    state = inspect(repo)
    assert state.behind == 1
    assert any("behind" in p for p in problems(state, "push"))


def test_dirty_tree_and_detached_head_block(repo_with_origin: tuple[Path, Path]) -> None:
    repo, _ = repo_with_origin
    (repo / "a.txt").write_text("changed\n", encoding="utf-8")
    assert any("uncommitted" in p for p in problems(inspect(repo), "push"))

    git(repo, "checkout", "-q", "--detach")
    assert any("detached" in p for p in problems(inspect(repo), "commit"))


def test_unknown_stage_is_rejected() -> None:
    state = GitState(branch="main", remotes={}, upstream=None, ahead=None, behind=None)
    with pytest.raises(ValueError):
        problems(state, "force-push")


def test_cli_exit_codes(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    repo = make_repo(tmp_path / "work")

    assert main(["commit", "--repo", str(repo)]) == 0
    assert main(["push", "--repo", str(repo)]) == 1
    assert "[BLOCKED]" in capsys.readouterr().out
