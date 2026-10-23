# FlowBook Vibe-Coding Upgrade Notes

This version keeps the original research roadmap and domain contracts, but
upgrades the Claude Code operating layer for longer, more autonomous, and more
verifiable coding sessions.

## What changed

### 1. Smaller always-on context
`CLAUDE.md` now contains only cross-cutting invariants and workflow rules.
Detailed domain instructions live in path-scoped `.claude/rules/` files so they
load when Claude actually touches the relevant subsystem.

### 2. Reusable Claude Code skills
Added:
- `/status`
- `/plan-task <id>`
- `/task <id>`
- `/autopilot <range>`
- `/verify`
- `/audit-research-integrity`
- `/spec-to-task <idea>`

### 3. Specialist subagents
Added isolated reviewers for:
- repository exploration,
- leakage,
- execution/backtest realism,
- source/timestamp/book semantics,
- test strategy.

### 4. Deterministic hooks
Project hooks now:
- block direct Edit/Write operations to `.env`, raw data, snapshots, and common
  credential filenames,
- format edited Python files with Ruff when Ruff is installed,
- re-inject compact project state after context compaction.

### 5. Machine-readable task context
`scripts/task_context.py <id>` extracts the exact task contract, dependency
status, relevant documents, suggested checks, and Git snapshot.

### 6. Progress automation
`scripts/project_status.py` finds the next dependency-ready task.
`scripts/set_task_state.py` keeps both task ledgers synchronized.

### 7. Stronger project validation
The validator now checks:
- 104 unique tasks and dependency references,
- task-ledger parity and status consistency,
- Claude settings JSON,
- skill/agent frontmatter basics,
- required configs and internal Markdown links,
- secret-file guard.

### 8. Unified quality gate
`scripts/quality_gate.py` runs project validation, compilation, Ruff/Mypy when
installed, pytest, and `git diff --check` when the project is already a Git repo.

### 9. Cross-platform bootstrap
`python scripts/bootstrap.py` works from a ZIP or clone. When the ZIP has no
`.git`, it initializes only a local repository and never invents a remote.

### 10. Fixed task-ledger commit semantics
A commit cannot stably contain its own final SHA. Completed ledger entries now
use `Commit: self`; the exact SHA is recovered from Git history and reported by
Claude after the commit. This avoids an impossible self-referential workflow.

## Intentionally unchanged

- The 8 research phases and 104-task roadmap remain the source of truth.
- No advanced model was implemented early.
- No real/raw market data was added.
- No fill, PnL, label, or backtest assumption was weakened for convenience.

---

# V2 Hardening — Claude Code Research Autopilot

V2 addresses the semantic/task-graph issues found in the second audit.

## Roadmap fixes

- Core MVP no longer waits for LOBSTER or China A-share adapters.
- LOBSTER is a `Validation` branch; China adapters are `Scale-up`.
- Temporal CNN and LSTM/Transformer are `Optional` and cannot block Core MVP.
- Execution no longer depends on optional deep models.
- Adaptive execution depends explicitly on fees, shortfall, queue/fill sensitivity,
  post-fill adverse selection, and size caps.
- Model-complexity reporting tolerates missing optional deep artifacts.
- Core prediction metrics are created during model search rather than only after
  the full backtest.

## Data/execution contract fixes

- Added `TypedTimestamp` and per-clock precision/provenance.
- Added deterministic price quantization rule.
- Added `BookLevelUpdate` as a first-class event distinct from individual orders.
- Added trace IDs across feature → prediction → decision → order → fill → source event.
- Expanded `ResearchRun` with Python/platform/lock/environment identity.
- Replaced universal fee-bps assumption with venue/category/effective-date fee schedules.
- Documented current Polymarket probability-price fee curve while requiring
  historical schedule verification per market/time.

## Agent-control hardening

- Every task has `Track`, `Expected Outputs`, `Acceptance Tests`, and `Non-Goals`.
- `task_context.py` hard-fails when dependencies are incomplete.
- Completed tasks require `reports/task_evidence/<id>.json`.
- `set_task_state.py` regenerates Progress Summary and clears stale GitHub state.
- `validate_project.py` now checks cycles, track policy, generated dependency view,
  task/ledger titles/status, progress summary, evidence, and Claude workflow safety.
- Read-only reviewer agents use `permissionMode: plan`.
- Protected-path hook also guards common Bash mutations to secrets/raw data.
- Strict quality mode fails if Ruff/Mypy are unavailable instead of silently skipping.
- CI runs the same strict repository gate used by Claude.
- Added `/mvp-run <N>` for 1–5 bounded Core MVP tasks only.

## New automated self-tests

The skeleton now tests its own roadmap invariants, generated dependency view,
progress recomputation, dependency hard-stop, and Bash protected-path guard.
