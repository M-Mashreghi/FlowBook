# FlowBook — Project Structure

```text
FlowBook/
├── README.md
├── CLAUDE.md
├── PROJECT_STRUCTURE.md
├── pyproject.toml
├── Makefile
├── .env.example
├── .gitignore
│
├── .claude/
│   ├── settings.json
│   ├── rules/
│   ├── agents/
│   ├── hooks/
│   └── skills/
│       ├── status/
│       ├── plan-task/
│       ├── task/
│       ├── mvp-run/
│       ├── autopilot/
│       ├── verify/
│       ├── audit-research-integrity/
│       └── spec-to-task/
│
├── docs/
│   ├── PRACTICAL_MVP.md
│   ├── AGENT_OUTPUT_CONTRACT.md
│   ├── REPRODUCIBILITY.md
│   ├── DATASETS.md
│   ├── ARCHITECTURE.md
│   ├── DATA_CONTRACT.md
│   ├── ORDER_BOOK_CONTRACT.md
│   ├── TIMESTAMP_AND_SEQUENCE_POLICY.md
│   ├── DATA_QUALITY_POLICY.md
│   ├── FEATURE_SPEC.md
│   ├── LABEL_SPEC.md
│   ├── SPLIT_AND_LEAKAGE_POLICY.md
│   ├── MODELING_POLICY.md
│   ├── CALIBRATION_POLICY.md
│   ├── LIQUIDITY_REGIMES.md
│   ├── EXECUTION_SIMULATION.md
│   ├── BACKTEST_POLICY.md
│   ├── PERFORMANCE_STATISTICS.md
│   ├── EVALUATION_PROTOCOL.md
│   ├── PROJECT_PHASES_AND_TASKS.md
│   ├── TASK_DEPENDENCIES.md
│   ├── TASKS.md
│   ├── VIBE_CODING.md
│   └── ...
│
├── configs/
│   ├── datasets/
│   ├── features/
│   ├── labels/
│   ├── models/
│   ├── execution/
│   └── research/
│
├── examples/
│   └── small legal/synthetic fixtures only
│
├── src/flowbook/
│   ├── config/
│   ├── domain/
│   ├── data/
│   ├── book/
│   ├── features/
│   ├── labels/
│   ├── models/
│   ├── calibration/
│   ├── regimes/
│   ├── execution/
│   ├── backtest/
│   ├── evaluation/
│   ├── reporting/
│   └── dashboard/
│
├── data/
│   ├── raw/           # protected, never committed
│   ├── snapshots/     # protected, never committed
│   ├── cache/
│   └── processed/
│
├── reports/
│   ├── task_evidence/ # one JSON per completed roadmap task
│   ├── tables/
│   ├── figures/
│   └── runs/
│
├── tests/
│   ├── unit/
│   ├── integration/
│   ├── leakage/
│   └── regression/
│
├── scripts/
│   ├── bootstrap.py
│   ├── roadmap_lib.py
│   ├── project_status.py
│   ├── task_context.py
│   ├── set_task_state.py
│   ├── record_task_evidence.py
│   ├── validate_project.py
│   └── quality_gate.py
│
└── .github/workflows/
    └── ci.yml
```

The implementation folders intentionally start mostly empty. Claude Code should
fill them only through the roadmap task contracts rather than inventing a second
parallel architecture.
