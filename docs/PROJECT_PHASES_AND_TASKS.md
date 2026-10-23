# FlowBook — Project Phases & Atomic Tasks

**Single source of truth** for implementation.

Status: `[ ]` Not Started · `[-]` In Progress · `[x]` Completed · `[!]` Push Blocked

## Global Definition of Done

Every task must satisfy:

1. Implementation exists.
2. Required tests pass.
3. Timestamp/sequence semantics remain correct.
4. No future-book, outcome, label, preprocessing, or test leakage.
5. Label overlap is purged where applicable.
6. Passive fills are not unrealistically assumed.
7. Fees/latency/partial fills remain explicit in execution work.
8. Restricted/raw datasets and secrets are not committed.
9. Documentation is synchronized.
10. `git diff --check` passes.
11. One task-scoped commit exists.
12. GitHub push is verified when `origin` exists.
13. Claude stops after the task.

---

## Phase 1 — Foundation, Data Contracts & Research Protocol

### Task 1.1: Python Package Scaffold & Development Tooling

**Status:** `[x] Completed` Not Started  
**Depends on:** `None`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 1 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Create/install the src-layout package and development tooling from the supplied skeleton.
- Make editable install, `flowbook version`, and a smoke test work.
- Do not implement research logic yet.

**Expected Outputs**
- `pyproject.toml` + installable `src/flowbook/` package remain coherent.
- A bootstrap/development environment can run `flowbook version` and the smoke suite.
- Baseline CI invokes the strict repository quality gate; it is not deferred to release phase.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(1.1): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 1.2: GitHub Remote & Per-Task Workflow Baseline

**Status:** `[x] Completed` Not Started  
**Depends on:** `1.1`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 1 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Inspect existing branch/remote and validate safe task-scoped commit/push workflow.
- Never invent or replace an origin URL.
- Stop on authentication failure.

**Expected Outputs**
- Typed implementation under `src/flowbook/` or `scripts/` matching the task contract.
- Deterministic unit tests for success and at least one plausible failure/edge case.
- Any public schema/API change is reflected in the relevant contract documentation.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(1.2): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 1.3: Typed YAML Configuration Loader

**Status:** `[x] Completed` Not Started  
**Depends on:** `1.2`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 1 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Load and validate dataset/feature/label/model/execution/research configs.
- Resolve referenced config paths deterministically.
- Reject unknown critical fields and missing references.

**Expected Outputs**
- Typed implementation under `src/flowbook/` or `scripts/` matching the task contract.
- Deterministic unit tests for success and at least one plausible failure/edge case.
- Any public schema/API change is reflected in the relevant contract documentation.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(1.3): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 1.4: Dataset Manifest & License Metadata Model

**Status:** `[ ]` Not Started  
**Depends on:** `1.3`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 1 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Implement dataset/source manifest with URL, license note, version, file hash, retrieval time, and adapter version.
- Keep raw data outside Git by default.
- Make manifest immutable once used by a completed run.

**Expected Outputs**
- Typed implementation under `src/flowbook/` or `scripts/` matching the task contract.
- Deterministic unit tests for success and at least one plausible failure/edge case.
- Any public schema/API change is reflected in the relevant contract documentation.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(1.4): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 1.5: MarketKey, TypedTimestamp & TimestampBundle Domain Models

**Status:** `[ ]` Not Started  
**Depends on:** `1.4`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 1 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Represent venue/instrument/market/outcome/session identity and typed source timestamps.
- Require timezone-aware timestamps and preserve precision independently for exchange/provider/capture time.
- Preserve sequence numbers without inventing them; permit genuinely missing source timestamps.
- Define deterministic timestamp ordering/tie-breaking policy rather than silently choosing one source clock.

**Expected Outputs**
- Typed market identity and timestamp primitives under `src/flowbook/domain/`.
- Timestamp precision is represented per timestamp source; sequence numbers remain optional/source-authentic.
- Unit tests cover timezone-awareness, missing source timestamps, equal timestamps, and precision preservation.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(1.5): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 1.6: L2Snapshot Domain Model & Invariants

**Status:** `[ ]` Not Started  
**Depends on:** `1.5`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 1 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Represent ordered bid/ask depth with deterministic quantized prices/sizes and source metadata.
- Validate nonnegative size and configured depth.
- Do not silently repair crossed/locked books.
- Do not use uncontrolled binary-float values as order-book dictionary keys; use integer ticks or declared decimal quantization.

**Expected Outputs**
- Canonical price/size representation and `L2Snapshot` under `src/flowbook/domain/`.
- Prices are quantized deterministically (integer ticks or declared decimal quantization), never keyed by uncontrolled binary floats.
- Unit tests cover sorting, nonnegative size, depth, locked/crossed states, and zero-depth edge cases.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(1.6): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 1.7: BookLevelUpdate, OrderMessage & Trade Domain Models

**Status:** `[ ]` Not Started  
**Depends on:** `1.6`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 1 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Implement `BookLevelUpdate` for price-level replacement/delta semantics separately from individual `OrderMessage` and `Trade`.
- Represent add/modify/cancel/execute/trade source semantics with raw source codes.
- Allow source-specific optional ids/fields and preserve raw event type.
- Do not collapse price-level updates/cancellations into trades or fabricate order IDs.

**Expected Outputs**
- `BookLevelUpdate` (price-level replacement/delta), `OrderMessage`, and `Trade` domain events.
- Source event type/code/raw identifiers are retained so price-level updates are not misrepresented as individual-order messages.
- Unit tests distinguish level replacement, level deletion (`new_size=0`), cancel, execution, and trade semantics.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(1.7): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 1.8: FeatureRow, LabelRow & Prediction Models

**Status:** `[ ]` Not Started  
**Depends on:** `1.7`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 1 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Represent feature timestamp/version/lookback, label future interval, and prediction provenance.
- Keep label future interval available for purge logic.
- Prevent resolution/evaluation metadata from entering FeatureRow.

**Expected Outputs**
- Typed implementation under `src/flowbook/` or `scripts/` matching the task contract.
- Deterministic unit tests for success and at least one plausible failure/edge case.
- Any public schema/API change is reflected in the relevant contract documentation.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(1.8): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 1.9: OrderIntent, Fill & Execution Decision Models

**Status:** `[ ]` Not Started  
**Depends on:** `1.8`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 1 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Represent execution decision, parent/child order intent, and fills with stable trace IDs.
- Include `market_key`, `decision_id`, `order_id`, optional `parent_order_id`, and fill/event identifiers needed for audit trails.
- Enforce explicit decision/send/arrival/fill chronology without fabricating missing source time.

**Expected Outputs**
- Traceable execution domain models with `market_key`, `decision_id`, `order_id`, optional `parent_order_id`, and fill identifiers.
- Decision → order → arrival → fill provenance can be reconstructed without guessing.
- Unit tests cover partial fills, multiple child orders, and timestamp ordering.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(1.9): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 1.10: ResearchRun / Artifact Manifest

**Status:** `[ ]` Not Started  
**Depends on:** `1.9`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 1 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Implement run/artifact manifest with dataset/config hashes, seed, code commit, and creation time.
- Also record Python version, platform, dependency-lock hash (when present), and deterministic environment fingerprint.
- Make provenance immutable once referenced by a completed run and document how an exact environment is recreated.

**Expected Outputs**
- `ResearchRun` / artifact manifest records code commit plus Python/platform/dependency-lock/environment hashes.
- Run metadata is serializable, deterministic, and sufficient to explain the software environment used.
- Tests verify stable hashing and that immutable provenance cannot be silently overwritten.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(1.10): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 1.11: Synthetic Fixture Loader

**Status:** `[ ]` Not Started  
**Depends on:** `1.10`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 1 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Load all bundled L2/message/trade/sequence/fill fixtures for offline testing.
- Keep fixture helpers deterministic.
- Document that fixtures are synthetic.

**Expected Outputs**
- Typed implementation under `src/flowbook/` or `scripts/` matching the task contract.
- Deterministic unit tests for success and at least one plausible failure/edge case.
- Any public schema/API change is reflected in the relevant contract documentation.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(1.11): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 1.12: Research Protocol Registry

**Status:** `[ ]` Not Started  
**Depends on:** `1.11`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 1 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Register hypotheses, target horizons, split, evaluation metrics, execution assumptions, and exploratory/confirmatory status.
- Require each run to reference a frozen protocol.
- Prevent post-hoc mutation of completed protocols.

**Expected Outputs**
- Typed implementation under `src/flowbook/` or `scripts/` matching the task contract.
- Deterministic unit tests for success and at least one plausible failure/edge case.
- Any public schema/API change is reflected in the relevant contract documentation.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(1.12): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 1.13: Repository Validation CLI

**Status:** `[ ]` Not Started  
**Depends on:** `1.12`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 1 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Validate required files, config references, duplicate tasks, task dependencies, internal links, and secret-prone files.
- Return nonzero on blocking issues.
- Make it usable in CI.

**Expected Outputs**
- Typed implementation under `src/flowbook/` or `scripts/` matching the task contract.
- Deterministic unit tests for success and at least one plausible failure/edge case.
- Any public schema/API change is reflected in the relevant contract documentation.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(1.13): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
## Phase 2 — Dataset Adapters, Book Reconstruction & Data Quality

### Task 2.1: Raw Data Snapshot & Hash Layer

**Status:** `[ ]` Not Started  
**Depends on:** `1.13`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 2 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Create immutable local raw-file manifests/hashes without copying restricted data into Git.
- Support shard-level metadata.
- Detect changed source files.

**Expected Outputs**
- Adapter/normalization/book code under `src/flowbook/data/` or `src/flowbook/book/` with source provenance preserved.
- Small legal/synthetic fixtures only; raw licensed datasets remain outside Git.
- Golden or invariant tests cover chronology, source semantics, gaps/anomalies, and deterministic output.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(2.1): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 2.2: Polymarket L2 Dataset Adapter

**Status:** `[ ]` Not Started  
**Depends on:** `2.1`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 2 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Parse Polymarket L2 source events without treating every update as an individual order.
- Emit full snapshots and source-faithful price-level update/lifecycle metadata; preserve tick-size/source event metadata.
- Keep resolution/winner/settlement outcome evaluation-only and unavailable to pre-resolution feature builders.
- Preserve raw IDs/timestamps and document unavailable sequence semantics rather than inventing sequence numbers.

**Expected Outputs**
- Polymarket adapter emits source-faithful full-book events and price-level updates without inventing order IDs.
- Resolution/winner fields are isolated as evaluation metadata and never emitted into pre-resolution feature inputs.
- Fixture tests cover full snapshot, price-level update, level deletion, tick-size change, lifecycle boundary, and malformed rows.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.
- Golden Polymarket/synthetic fixture output must be byte/value deterministic across two runs.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(2.2): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 2.3: Polymarket Trades / Fill Stream Adapter

**Status:** `[ ]` Not Started  
**Depends on:** `2.2`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 2 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Normalize available trade/fill records separately from order-book snapshots.
- Preserve source timestamps and trade ids.
- Keep on-chain/settlement metadata separate from live features.

**Expected Outputs**
- Adapter/normalization/book code under `src/flowbook/data/` or `src/flowbook/book/` with source provenance preserved.
- Small legal/synthetic fixtures only; raw licensed datasets remain outside Git.
- Golden or invariant tests cover chronology, source semantics, gaps/anomalies, and deterministic output.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(2.3): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 2.4: LOBSTER Sample Adapter

**Status:** `[ ]` Not Started  
**Depends on:** `2.13`  
**Track:** `Validation`  

**Purpose**  
Advance Phase 2 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Parse official orderbook/message sample files at configured depth.
- Preserve LOBSTER message semantics and event time.
- Add parser fixtures without committing large vendor data.

**Expected Outputs**
- Adapter/normalization/book code under `src/flowbook/data/` or `src/flowbook/book/` with source provenance preserved.
- Small legal/synthetic fixtures only; raw licensed datasets remain outside Git.
- Golden or invariant tests cover chronology, source semantics, gaps/anomalies, and deterministic output.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not alter Core MVP interfaces unless the existing canonical contract is demonstrably insufficient; propose a contract change first.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(2.4): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 2.5: China A-Share Quote Snapshot Adapter

**Status:** `[ ]` Not Started  
**Depends on:** `2.13`  
**Track:** `Scale-up`  

**Purpose**  
Advance Phase 2 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Parse ten-level quote snapshots from selected Parquet shards.
- Preserve symbol/date/time and depth fields.
- Use lazy/predicate scans suitable for large files.

**Expected Outputs**
- Adapter/normalization/book code under `src/flowbook/data/` or `src/flowbook/book/` with source provenance preserved.
- Small legal/synthetic fixtures only; raw licensed datasets remain outside Git.
- Golden or invariant tests cover chronology, source semantics, gaps/anomalies, and deterministic output.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not alter Core MVP interfaces unless the existing canonical contract is demonstrably insufficient; propose a contract change first.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(2.5): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 2.6: China A-Share Order Stream Adapter

**Status:** `[ ]` Not Started  
**Depends on:** `2.5`  
**Track:** `Scale-up`  

**Purpose**  
Advance Phase 2 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Parse individual order messages separately from quote/trade streams.
- Preserve venue/source codes and sequence/order identifiers where present.
- Do not assume Shenzhen and Shanghai semantics are identical.

**Expected Outputs**
- Adapter/normalization/book code under `src/flowbook/data/` or `src/flowbook/book/` with source provenance preserved.
- Small legal/synthetic fixtures only; raw licensed datasets remain outside Git.
- Golden or invariant tests cover chronology, source semantics, gaps/anomalies, and deterministic output.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not alter Core MVP interfaces unless the existing canonical contract is demonstrably insufficient; propose a contract change first.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(2.6): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 2.7: China A-Share Trade / Cancellation Adapter

**Status:** `[ ]` Not Started  
**Depends on:** `2.6`  
**Track:** `Scale-up`  

**Purpose**  
Advance Phase 2 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Parse trade stream with explicit source trade/cancellation encoding.
- Handle the documented Shenzhen cancellation behavior without mislabeling all rows as executions.
- Expose normalized message type plus raw source type.

**Expected Outputs**
- Adapter/normalization/book code under `src/flowbook/data/` or `src/flowbook/book/` with source provenance preserved.
- Small legal/synthetic fixtures only; raw licensed datasets remain outside Git.
- Golden or invariant tests cover chronology, source semantics, gaps/anomalies, and deterministic output.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not alter Core MVP interfaces unless the existing canonical contract is demonstrably insufficient; propose a contract change first.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(2.7): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 2.8: Canonical Snapshot Normalizer

**Status:** `[ ]` Not Started  
**Depends on:** `2.2`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 2 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Normalize source full-book states into canonical `L2Snapshot`.
- Preserve quantization, source timestamps/IDs, locked/crossed state, and anomaly metadata.
- Build a source-generic normalizer that works for the Polymarket MVP without waiting for LOBSTER/China adapters.

**Expected Outputs**
- Source snapshots normalize to canonical `L2Snapshot` while preserving raw/source provenance.
- Normalizer is source-generic: later LOBSTER/China adapters plug into it without changing the Polymarket MVP path.
- Golden fixture tests assert exact price/size/timestamp preservation and explicit anomaly handling.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.
- Golden Polymarket/synthetic fixture output must be byte/value deterministic across two runs.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(2.8): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 2.9: Canonical Book-Delta / Message / Trade Normalizer

**Status:** `[ ]` Not Started  
**Depends on:** `2.2, 2.3`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 2 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Normalize price-level book updates, individual-order messages, and trades into distinct canonical event types.
- Consume Polymarket L2 `BookLevelUpdate` events plus trade stream without fabricating order-level semantics.
- Preserve source event type/code/IDs and explicit zero-size level deletion semantics.
- Keep later LOBSTER/China stream-specific semantics isolated behind adapters.

**Expected Outputs**
- Canonical normalization for `BookLevelUpdate`, individual-order messages, and trades as distinct event families.
- Polymarket price-level updates flow through this path; heterogeneous streams are never blindly concatenated.
- Tests prove that source event semantics and IDs survive normalization and zero-size level updates delete only that level.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.
- Golden Polymarket/synthetic fixture output must be byte/value deterministic across two runs.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(2.9): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 2.10: Sequence Continuity & Gap Detector

**Status:** `[ ]` Not Started  
**Depends on:** `2.9`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 2 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Detect missing/non-monotonic authoritative sequence numbers.
- Mark reconstructed state invalid after unresolved gap.
- Add regression fixture proving sequence gap blocks continuation.

**Expected Outputs**
- Adapter/normalization/book code under `src/flowbook/data/` or `src/flowbook/book/` with source provenance preserved.
- Small legal/synthetic fixtures only; raw licensed datasets remain outside Git.
- Golden or invariant tests cover chronology, source semantics, gaps/anomalies, and deterministic output.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.
- Golden Polymarket/synthetic fixture output must be byte/value deterministic across two runs.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(2.10): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 2.11: Order Book Reconstructor

**Status:** `[ ]` Not Started  
**Depends on:** `2.8, 2.9, 2.10`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 2 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Reconstruct canonical book state from a valid snapshot plus source-appropriate `BookLevelUpdate` and/or individual-order events.
- Apply events deterministically in source chronology/tie-break order.
- Stop/invalidate on unresolved gaps; resync only through documented source behavior.
- Never infer hidden orders or silently repair inconsistent state.

**Expected Outputs**
- Deterministic order-book reconstructor supporting snapshot initialization plus canonical level/message events.
- Reconstruction halts or resyncs only according to documented sequence/gap policy.
- Golden tests reconstruct known books event-by-event and fail on optimistic/silent repair behavior.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.
- Golden Polymarket/synthetic fixture output must be byte/value deterministic across two runs.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(2.11): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 2.12: Snapshot / Reconstructed Book Cross-Check

**Status:** `[ ]` Not Started  
**Depends on:** `2.8, 2.11`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 2 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Compare reconstructed state to authoritative snapshots where both exist.
- Report top-level/depth mismatches.
- Do not auto-correct unexplained differences silently.

**Expected Outputs**
- Adapter/normalization/book code under `src/flowbook/data/` or `src/flowbook/book/` with source provenance preserved.
- Small legal/synthetic fixtures only; raw licensed datasets remain outside Git.
- Golden or invariant tests cover chronology, source semantics, gaps/anomalies, and deterministic output.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.
- Golden Polymarket/synthetic fixture output must be byte/value deterministic across two runs.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(2.12): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 2.13: Book Quality & Session Coverage Report

**Status:** `[ ]` Not Started  
**Depends on:** `2.12`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 2 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Produce counts for rows, gaps, crossed/locked states, duplicates, depth, and coverage.
- Record timestamp precision and session/market lifecycle.
- Block downstream processing on configured critical errors.

**Expected Outputs**
- Adapter/normalization/book code under `src/flowbook/data/` or `src/flowbook/book/` with source provenance preserved.
- Small legal/synthetic fixtures only; raw licensed datasets remain outside Git.
- Golden or invariant tests cover chronology, source semantics, gaps/anomalies, and deterministic output.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(2.13): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
## Phase 3 — Microstructure Features, Labels & Leakage-Safe Splits

### Task 3.1: Mid, Spread & Relative Spread Features

**Status:** `[ ]` Not Started  
**Depends on:** `2.13`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 3 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Compute best bid/ask, mid, spread, and relative spread causally.
- Handle invalid/empty book states explicitly.
- Unit-test tick-size arithmetic.

**Expected Outputs**
- Causal feature/label/split implementation under the corresponding `src/flowbook/` package.
- Tests include a deliberately future-contaminated or boundary case that must be rejected/handled correctly.
- Produced rows retain timestamps/intervals/version metadata required for purge and audit.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(3.1): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 3.2: Microprice & Displacement Features

**Status:** `[ ]` Not Started  
**Depends on:** `3.1`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 3 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Compute top-level microprice and microprice-minus-mid displacement.
- Define behavior for zero total top-level size.
- Version formula in feature metadata.

**Expected Outputs**
- Causal feature/label/split implementation under the corresponding `src/flowbook/` package.
- Tests include a deliberately future-contaminated or boundary case that must be rejected/handled correctly.
- Produced rows retain timestamps/intervals/version metadata required for purge and audit.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(3.2): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 3.3: Multi-Level Depth Features

**Status:** `[ ]` Not Started  
**Depends on:** `3.2`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 3 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Compute bid/ask/cumulative depth at configured levels.
- Support missing shallower depth without silently padding fake liquidity.
- Emit level-aware feature names.

**Expected Outputs**
- Causal feature/label/split implementation under the corresponding `src/flowbook/` package.
- Tests include a deliberately future-contaminated or boundary case that must be rejected/handled correctly.
- Produced rows retain timestamps/intervals/version metadata required for purge and audit.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(3.3): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 3.4: Book / Queue Imbalance Features

**Status:** `[ ]` Not Started  
**Depends on:** `3.3`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 3 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Compute depth imbalance and top-level queue imbalance causally.
- Handle zero denominators deterministically.
- Test symmetric book gives near-zero imbalance.

**Expected Outputs**
- Causal feature/label/split implementation under the corresponding `src/flowbook/` package.
- Tests include a deliberately future-contaminated or boundary case that must be rejected/handled correctly.
- Produced rows retain timestamps/intervals/version metadata required for purge and audit.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(3.4): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 3.5: Order-Flow Imbalance Engine

**Status:** `[ ]` Not Started  
**Depends on:** `3.4, 2.9`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 3 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Implement a versioned OFI definition compatible with snapshot or event source semantics.
- Use only changes observed up to feature time.
- Validate against small hand-computed fixture.

**Expected Outputs**
- Causal feature/label/split implementation under the corresponding `src/flowbook/` package.
- Tests include a deliberately future-contaminated or boundary case that must be rejected/handled correctly.
- Produced rows retain timestamps/intervals/version metadata required for purge and audit.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(3.5): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 3.6: Book Shape / Slope Features

**Status:** `[ ]` Not Started  
**Depends on:** `3.5`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 3 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Compute weighted price-distance/depth shape metrics.
- Keep formula explicit and source-depth aware.
- Do not extrapolate beyond observed levels.

**Expected Outputs**
- Causal feature/label/split implementation under the corresponding `src/flowbook/` package.
- Tests include a deliberately future-contaminated or boundary case that must be rejected/handled correctly.
- Produced rows retain timestamps/intervals/version metadata required for purge and audit.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(3.6): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 3.7: Trade Flow & Aggressor Features

**Status:** `[ ]` Not Started  
**Depends on:** `3.6`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 3 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Compute signed volume/trade imbalance only when aggressor semantics are valid.
- Keep unknown aggressor trades separate.
- Build trailing intensity/size features causally.

**Expected Outputs**
- Causal feature/label/split implementation under the corresponding `src/flowbook/` package.
- Tests include a deliberately future-contaminated or boundary case that must be rejected/handled correctly.
- Produced rows retain timestamps/intervals/version metadata required for purge and audit.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(3.7): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 3.8: Activity / Volatility / Age Features

**Status:** `[ ]` Not Started  
**Depends on:** `3.7`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 3 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Compute trailing realized volatility, quote/trade rates, and time-since-event features.
- Use trailing windows only.
- Handle sparse/no-trade intervals explicitly.

**Expected Outputs**
- Causal feature/label/split implementation under the corresponding `src/flowbook/` package.
- Tests include a deliberately future-contaminated or boundary case that must be rejected/handled correctly.
- Produced rows retain timestamps/intervals/version metadata required for purge and audit.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(3.8): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 3.9: Causal FeatureFrame Builder

**Status:** `[ ]` Not Started  
**Depends on:** `3.1, 3.2, 3.3, 3.4, 3.5, 3.6, 3.7, 3.8`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 3 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Combine configured features with provenance and source snapshot ids.
- Guarantee every input timestamp <= feature timestamp.
- Emit feature-version/config hash.

**Expected Outputs**
- Causal feature/label/split implementation under the corresponding `src/flowbook/` package.
- Tests include a deliberately future-contaminated or boundary case that must be rejected/handled correctly.
- Produced rows retain timestamps/intervals/version metadata required for purge and audit.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.
- A leakage regression test must fail for a deliberately future-contaminated construction.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(3.9): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 3.10: Direction Classification Labels

**Status:** `[ ]` Not Started  
**Depends on:** `3.9`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 3 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Build up/flat/down future-mid labels for configured clock/event horizons.
- Emit anchor/future interval and threshold metadata.
- Keep labels physically separate from feature tables.

**Expected Outputs**
- Causal feature/label/split implementation under the corresponding `src/flowbook/` package.
- Tests include a deliberately future-contaminated or boundary case that must be rejected/handled correctly.
- Produced rows retain timestamps/intervals/version metadata required for purge and audit.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.
- A leakage regression test must fail for a deliberately future-contaminated construction.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(3.10): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 3.11: Regression / Liquidity Labels

**Status:** `[ ]` Not Started  
**Depends on:** `3.10`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 3 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Build optional future return, spread-change, and volatility targets.
- Document horizon/anchor conventions.
- Prevent target-derived fields from entering features.

**Expected Outputs**
- Causal feature/label/split implementation under the corresponding `src/flowbook/` package.
- Tests include a deliberately future-contaminated or boundary case that must be rejected/handled correctly.
- Produced rows retain timestamps/intervals/version metadata required for purge and audit.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.
- A leakage regression test must fail for a deliberately future-contaminated construction.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(3.11): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 3.12: Prediction-Market Lifecycle Labels

**Status:** `[ ]` Not Started  
**Depends on:** `3.11`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 3 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Create lifecycle-aware labels without exposing resolution before market end.
- Keep final winner/resolution available only for post-resolution evaluation.
- Test blacklist against fixture.

**Expected Outputs**
- Causal feature/label/split implementation under the corresponding `src/flowbook/` package.
- Tests include a deliberately future-contaminated or boundary case that must be rejected/handled correctly.
- Produced rows retain timestamps/intervals/version metadata required for purge and audit.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.
- A leakage regression test must fail for a deliberately future-contaminated construction.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(3.12): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 3.13: Chronological Split Builder

**Status:** `[ ]` Not Started  
**Depends on:** `3.12`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 3 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Build train/validation/test splits by time/session/market lifecycle.
- Never random-shuffle adjacent ticks.
- Persist split manifest.

**Expected Outputs**
- Causal feature/label/split implementation under the corresponding `src/flowbook/` package.
- Tests include a deliberately future-contaminated or boundary case that must be rejected/handled correctly.
- Produced rows retain timestamps/intervals/version metadata required for purge and audit.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.
- A leakage regression test must fail for a deliberately future-contaminated construction.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(3.13): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 3.14: Purging & Embargo Engine

**Status:** `[ ]` Not Started  
**Depends on:** `3.10, 3.11, 3.12, 3.13`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 3 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Remove samples whose label future intervals cross split boundaries.
- Support configurable embargo.
- Add hand-checkable overlap regression tests.

**Expected Outputs**
- Causal feature/label/split implementation under the corresponding `src/flowbook/` package.
- Tests include a deliberately future-contaminated or boundary case that must be rejected/handled correctly.
- Produced rows retain timestamps/intervals/version metadata required for purge and audit.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.
- A leakage regression test must fail for a deliberately future-contaminated construction.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(3.14): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
## Phase 4 — Forecast Models, Calibration & Liquidity State

### Task 4.1: No-Model Microprice Heuristic

**Status:** `[ ]` Not Started  
**Depends on:** `3.14`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 4 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Predict short-horizon direction from microprice displacement.
- Select thresholds using train/validation only.
- Serve as a transparent benchmark.

**Expected Outputs**
- Model/calibration/regime implementation using shared split and evaluation interfaces.
- Tests prove preprocessing/selection are fit on training data only and outputs are deterministic for a fixed seed.
- Model artifact records config, feature set, split, seed, and calibration provenance.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not optimize/report against the final test set or hide unfavorable runs.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(4.1): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 4.2: Book-Imbalance Heuristic

**Status:** `[ ]` Not Started  
**Depends on:** `4.1`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 4 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Implement imbalance-based direction baseline.
- Select level/threshold on validation only.
- Report class coverage and trade frequency.

**Expected Outputs**
- Model/calibration/regime implementation using shared split and evaluation interfaces.
- Tests prove preprocessing/selection are fit on training data only and outputs are deterministic for a fixed seed.
- Model artifact records config, feature set, split, seed, and calibration provenance.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not optimize/report against the final test set or hide unfavorable runs.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(4.2): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 4.3: OFI Heuristic Baseline

**Status:** `[ ]` Not Started  
**Depends on:** `4.2`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 4 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Implement OFI sign/threshold baseline.
- Keep OFI definition/version traceable.
- Compare against static imbalance.

**Expected Outputs**
- Model/calibration/regime implementation using shared split and evaluation interfaces.
- Tests prove preprocessing/selection are fit on training data only and outputs are deterministic for a fixed seed.
- Model artifact records config, feature set, split, seed, and calibration provenance.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not optimize/report against the final test set or hide unfavorable runs.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(4.3): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 4.4: Logistic / Multinomial Baseline

**Status:** `[ ]` Not Started  
**Depends on:** `3.9, 3.14`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 4 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Train regularized linear classification using train-only preprocessing.
- Handle class imbalance transparently.
- Persist coefficients/preprocessing artifacts.

**Expected Outputs**
- Model/calibration/regime implementation using shared split and evaluation interfaces.
- Tests prove preprocessing/selection are fit on training data only and outputs are deterministic for a fixed seed.
- Model artifact records config, feature set, split, seed, and calibration provenance.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.
- A leakage regression test must fail for a deliberately future-contaminated construction.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not optimize/report against the final test set or hide unfavorable runs.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(4.4): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 4.5: Gradient-Boosting Baseline

**Status:** `[ ]` Not Started  
**Depends on:** `4.4`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 4 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Add optional LightGBM/XGBoost adapter with reproducible seeds.
- Select hyperparameters on validation only.
- Provide feature importance without claiming causality.

**Expected Outputs**
- Model/calibration/regime implementation using shared split and evaluation interfaces.
- Tests prove preprocessing/selection are fit on training data only and outputs are deterministic for a fixed seed.
- Model artifact records config, feature set, split, seed, and calibration provenance.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.
- A leakage regression test must fail for a deliberately future-contaminated construction.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not optimize/report against the final test set or hide unfavorable runs.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(4.5): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 4.6: Core Prediction Metrics & Model Search Registry

**Status:** `[ ]` Not Started  
**Depends on:** `4.5`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 4 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Implement one shared core prediction-metrics API (classification/regression metrics required by current labels).
- Implement model-search registry with candidate config, selection metric, search space, training-only preprocessing, seed, split IDs, and chosen candidate.
- Keep final test data outside hyperparameter/threshold/model selection.
- Reuse this metric API in downstream evaluation rather than reimplementing metric definitions.

**Expected Outputs**
- A shared core prediction-metrics API used during model search (not reimplemented ad hoc by each model).
- A model-search registry records candidate configuration, selection metric, training-only preprocessing, and selection provenance.
- Tests catch test-set-based model selection and inconsistent metric definitions.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.
- A leakage regression test must fail for a deliberately future-contaminated construction.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not optimize/report against the final test set or hide unfavorable runs.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(4.6): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 4.7: Probability Calibration

**Status:** `[ ]` Not Started  
**Depends on:** `4.4`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 4 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Fit logistic/isotonic calibrator on calibration/validation data only.
- Emit Brier/log-loss/reliability diagnostics.
- Keep raw and calibrated probabilities.

**Expected Outputs**
- Model/calibration/regime implementation using shared split and evaluation interfaces.
- Tests prove preprocessing/selection are fit on training data only and outputs are deterministic for a fixed seed.
- Model artifact records config, feature set, split, seed, and calibration provenance.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.
- A leakage regression test must fail for a deliberately future-contaminated construction.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not optimize/report against the final test set or hide unfavorable runs.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(4.7): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 4.8: Calibration Stability by Day / Market

**Status:** `[ ]` Not Started  
**Depends on:** `4.7`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 4 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Evaluate probability calibration across sessions/markets rather than pooled only.
- Report low-sample bins.
- Flag severe drift.

**Expected Outputs**
- Model/calibration/regime implementation using shared split and evaluation interfaces.
- Tests prove preprocessing/selection are fit on training data only and outputs are deterministic for a fixed seed.
- Model artifact records config, feature set, split, seed, and calibration provenance.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not optimize/report against the final test set or hide unfavorable runs.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(4.8): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 4.9: Liquidity State Features

**Status:** `[ ]` Not Started  
**Depends on:** `3.9`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 4 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Build spread/depth/volatility/activity state vector from causal features.
- Fit normalization on training only.
- Persist state feature definition.

**Expected Outputs**
- Model/calibration/regime implementation using shared split and evaluation interfaces.
- Tests prove preprocessing/selection are fit on training data only and outputs are deterministic for a fixed seed.
- Model artifact records config, feature set, split, seed, and calibration provenance.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not optimize/report against the final test set or hide unfavorable runs.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(4.9): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 4.10: Transparent Liquidity Regime Classifier

**Status:** `[ ]` Not Started  
**Depends on:** `4.9`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 4 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Implement deep/thin × stable/volatile rule-based states.
- Use training-derived thresholds where quantiles are used.
- Expose thresholds and state diagnostics.

**Expected Outputs**
- Model/calibration/regime implementation using shared split and evaluation interfaces.
- Tests prove preprocessing/selection are fit on training data only and outputs are deterministic for a fixed seed.
- Model artifact records config, feature set, split, seed, and calibration provenance.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not optimize/report against the final test set or hide unfavorable runs.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(4.10): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 4.11: Adverse-Selection / Toxicity Proxy

**Status:** `[ ]` Not Started  
**Depends on:** `3.9, 3.11`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 4 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Define post-fill adverse-selection target for evaluation and causal pre-trade proxy features for prediction.
- Keep future adverse-selection outcome separate from features.
- Calibrate/validate proxy out of sample.

**Expected Outputs**
- Model/calibration/regime implementation using shared split and evaluation interfaces.
- Tests prove preprocessing/selection are fit on training data only and outputs are deterministic for a fixed seed.
- Model artifact records config, feature set, split, seed, and calibration provenance.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not optimize/report against the final test set or hide unfavorable runs.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(4.11): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 4.12: Optional Temporal CNN Baseline

**Status:** `[ ]` Not Started  
**Depends on:** `4.11`  
**Track:** `Optional`  

**Purpose**  
Advance Phase 4 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Implement an optional temporal CNN baseline behind the `deep` extra.
- Use exactly the same chronological splits, preprocessing discipline, metrics, and provenance as core models.
- The task may be skipped/not-run without blocking any Core MVP dependency.

**Expected Outputs**
- Optional deep baseline implementation behind the `deep` extra and a deterministic small-fixture test.
- Absence of the optional dependency must skip/decline cleanly and must not block any Core MVP task.
- Results, when present, register through the same split/metric/provenance interfaces as core models.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.
- Core project validation must still pass when the `deep` extra is not installed.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not make any Core MVP task depend on this optional baseline.
- Do not optimize/report against the final test set or hide unfavorable runs.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(4.12): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 4.13: Optional LSTM / Compact Transformer Baselines

**Status:** `[ ]` Not Started  
**Depends on:** `4.12`  
**Track:** `Optional`  

**Purpose**  
Advance Phase 4 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Implement optional LSTM and/or compact Transformer baselines behind the `deep` extra.
- Use the same leakage-safe split/metric/provenance interfaces as core models.
- The task may be skipped/not-run without blocking execution, backtesting, reporting, or release.

**Expected Outputs**
- Optional deep baseline implementation behind the `deep` extra and a deterministic small-fixture test.
- Absence of the optional dependency must skip/decline cleanly and must not block any Core MVP task.
- Results, when present, register through the same split/metric/provenance interfaces as core models.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.
- Core project validation must still pass when the `deep` extra is not installed.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not make any Core MVP task depend on this optional baseline.
- Do not optimize/report against the final test set or hide unfavorable runs.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(4.13): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
## Phase 5 — Execution Models, Fill Simulation & Cost Accounting

### Task 5.1: Execution Timeline & Latency Engine

**Status:** `[ ]` Not Started  
**Depends on:** `4.7, 4.10, 4.11`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 5 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Represent feature/prediction/decision/send/arrival/fill timestamps.
- Apply configurable model/decision/network latency.
- Reject negative or time-reversing timelines.

**Expected Outputs**
- Execution component under `src/flowbook/execution/` with explicit timing, liquidity, fee, and partial-fill semantics.
- Tests include insufficient depth/queue ambiguity/latency edge cases where optimistic fills must not be invented.
- Cost/fill outputs remain traceable to source book state and decision/order IDs.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.
- A pessimistic/insufficient-liquidity scenario must not produce an impossible full fill.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not assume touch=fill, infinite depth, zero fees, or zero latency unless a named benchmark explicitly requires it.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(5.1): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 5.2: Visible-Book Market Order Simulator

**Status:** `[ ]` Not Started  
**Depends on:** `2.12, 5.1`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 5 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Walk visible asks/bids to simulate VWAP and partial fills.
- Never assume infinite depth.
- Report unfilled quantity when visible depth is insufficient.

**Expected Outputs**
- Execution component under `src/flowbook/execution/` with explicit timing, liquidity, fee, and partial-fill semantics.
- Tests include insufficient depth/queue ambiguity/latency edge cases where optimistic fills must not be invented.
- Cost/fill outputs remain traceable to source book state and decision/order IDs.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.
- A pessimistic/insufficient-liquidity scenario must not produce an impossible full fill.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not assume touch=fill, infinite depth, zero fees, or zero latency unless a named benchmark explicitly requires it.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(5.2): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 5.3: Maker / Taker Fee Engine

**Status:** `[ ]` Not Started  
**Depends on:** `5.2`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 5 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Implement venue/category/effective-date aware fee schedules.
- Support conventional maker/taker-bps schedules and a configurable probability-price-dependent Polymarket fee curve as separate formulas.
- Make rounding/currency/role explicit; never hard-code one flat taker bps value for all venues/times.
- Record fee schedule identity in execution artifacts.

**Expected Outputs**
- Venue/category/effective-date aware fee schedule abstraction; no universal flat-bps assumption is hard-coded.
- Polymarket probability-price fee curve is configurable separately from conventional maker/taker bps schedules.
- Tests cover maker/taker role, zero/edge prices, rounding, effective dates, and venue/category mismatch.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.
- A pessimistic/insufficient-liquidity scenario must not produce an impossible full fill.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not assume touch=fill, infinite depth, zero fees, or zero latency unless a named benchmark explicitly requires it.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(5.3): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 5.4: Implementation Shortfall Engine

**Status:** `[ ]` Not Started  
**Depends on:** `5.3`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 5 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Compute signed shortfall against declared decision benchmark.
- Decompose price movement, spread/slippage, and fees where possible.
- Unit-test buy/sell sign conventions.

**Expected Outputs**
- Execution component under `src/flowbook/execution/` with explicit timing, liquidity, fee, and partial-fill semantics.
- Tests include insufficient depth/queue ambiguity/latency edge cases where optimistic fills must not be invented.
- Cost/fill outputs remain traceable to source book state and decision/order IDs.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.
- A pessimistic/insufficient-liquidity scenario must not produce an impossible full fill.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not assume touch=fill, infinite depth, zero fees, or zero latency unless a named benchmark explicitly requires it.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(5.4): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 5.5: TWAP Execution Baseline

**Status:** `[ ]` Not Started  
**Depends on:** `5.4`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 5 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Split parent order into scheduled child orders.
- Use real book state/latency/cost rules for each slice.
- Report fill and shortfall.

**Expected Outputs**
- Execution component under `src/flowbook/execution/` with explicit timing, liquidity, fee, and partial-fill semantics.
- Tests include insufficient depth/queue ambiguity/latency edge cases where optimistic fills must not be invented.
- Cost/fill outputs remain traceable to source book state and decision/order IDs.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.
- A pessimistic/insufficient-liquidity scenario must not produce an impossible full fill.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not assume touch=fill, infinite depth, zero fees, or zero latency unless a named benchmark explicitly requires it.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(5.5): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 5.6: Passive Limit Order State Machine

**Status:** `[ ]` Not Started  
**Depends on:** `5.1`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 5 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Represent working/cancelled/partial/filled order states.
- Support limit price, TIF, cancellation, and partial fills.
- Do not treat touch as fill.

**Expected Outputs**
- Execution component under `src/flowbook/execution/` with explicit timing, liquidity, fee, and partial-fill semantics.
- Tests include insufficient depth/queue ambiguity/latency edge cases where optimistic fills must not be invented.
- Cost/fill outputs remain traceable to source book state and decision/order IDs.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.
- A pessimistic/insufficient-liquidity scenario must not produce an impossible full fill.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not assume touch=fill, infinite depth, zero fees, or zero latency unless a named benchmark explicitly requires it.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(5.6): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 5.7: Queue-Ahead Estimator

**Status:** `[ ]` Not Started  
**Depends on:** `5.6`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 5 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Estimate or bound queue ahead using source information available at order arrival.
- Provide pessimistic policy when order-level queue information is missing.
- Expose uncertainty rather than false precision.

**Expected Outputs**
- Execution component under `src/flowbook/execution/` with explicit timing, liquidity, fee, and partial-fill semantics.
- Tests include insufficient depth/queue ambiguity/latency edge cases where optimistic fills must not be invented.
- Cost/fill outputs remain traceable to source book state and decision/order IDs.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.
- A pessimistic/insufficient-liquidity scenario must not produce an impossible full fill.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not assume touch=fill, infinite depth, zero fees, or zero latency unless a named benchmark explicitly requires it.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(5.7): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 5.8: Traded-Volume Queue Fill Model

**Status:** `[ ]` Not Started  
**Depends on:** `5.6, 5.7`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 5 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Consume eligible subsequent executed volume at the limit level against queue ahead.
- Respect latency and order arrival.
- Unit-test no fill, partial fill, and full fill cases.

**Expected Outputs**
- Execution component under `src/flowbook/execution/` with explicit timing, liquidity, fee, and partial-fill semantics.
- Tests include insufficient depth/queue ambiguity/latency edge cases where optimistic fills must not be invented.
- Cost/fill outputs remain traceable to source book state and decision/order IDs.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.
- A pessimistic/insufficient-liquidity scenario must not produce an impossible full fill.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not assume touch=fill, infinite depth, zero fees, or zero latency unless a named benchmark explicitly requires it.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(5.8): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 5.9: Passive Fill Sensitivity Models

**Status:** `[ ]` Not Started  
**Depends on:** `5.8`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 5 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Implement optimistic/base/pessimistic fill assumptions without changing historical book data.
- Compare execution outcomes across assumptions.
- Flag strategies dependent on optimistic fills.

**Expected Outputs**
- Execution component under `src/flowbook/execution/` with explicit timing, liquidity, fee, and partial-fill semantics.
- Tests include insufficient depth/queue ambiguity/latency edge cases where optimistic fills must not be invented.
- Cost/fill outputs remain traceable to source book state and decision/order IDs.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.
- A pessimistic/insufficient-liquidity scenario must not produce an impossible full fill.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not assume touch=fill, infinite depth, zero fees, or zero latency unless a named benchmark explicitly requires it.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(5.9): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 5.10: Post-Fill Adverse Selection Metric

**Status:** `[ ]` Not Started  
**Depends on:** `5.9`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 5 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Measure subsequent mid-price move after fill at configured horizons.
- Separate realized adverse selection from pre-trade predictor.
- Report by liquidity state and order type.

**Expected Outputs**
- Execution component under `src/flowbook/execution/` with explicit timing, liquidity, fee, and partial-fill semantics.
- Tests include insufficient depth/queue ambiguity/latency edge cases where optimistic fills must not be invented.
- Cost/fill outputs remain traceable to source book state and decision/order IDs.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.
- A pessimistic/insufficient-liquidity scenario must not produce an impossible full fill.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not assume touch=fill, infinite depth, zero fees, or zero latency unless a named benchmark explicitly requires it.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(5.10): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 5.11: Order Size / Participation Cap

**Status:** `[ ]` Not Started  
**Depends on:** `5.10`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 5 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Limit parent/child size relative to visible or observed liquidity when self-impact is not modeled.
- Reject oversized executions under no-impact assumption.
- Record size-to-depth ratios.

**Expected Outputs**
- Execution component under `src/flowbook/execution/` with explicit timing, liquidity, fee, and partial-fill semantics.
- Tests include insufficient depth/queue ambiguity/latency edge cases where optimistic fills must not be invented.
- Cost/fill outputs remain traceable to source book state and decision/order IDs.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.
- A pessimistic/insufficient-liquidity scenario must not produce an impossible full fill.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not assume touch=fill, infinite depth, zero fees, or zero latency unless a named benchmark explicitly requires it.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(5.11): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 5.12: Adaptive Execution Policy

**Status:** `[ ]` Not Started  
**Depends on:** `4.7, 4.10, 4.11, 5.2, 5.3, 5.4, 5.6, 5.8, 5.9, 5.10, 5.11`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 5 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Build adaptive action policy from calibrated prediction, liquidity regime, toxicity proxy, and explicit execution state.
- Route every candidate action through configured latency, fee, shortfall, visible-depth/participation, and passive-fill/queue assumptions.
- Actions remain interpretable: market now, passive, wait, smaller slice (or documented equivalent).
- Never let policy code create a separate optimistic fill/cost path.

**Expected Outputs**
- Adaptive policy consumes calibrated signal, liquidity/toxicity state, and fully configured execution-cost/fill components.
- Policy cannot bypass fee, size-cap, queue/fill, latency, or implementation-shortfall assumptions.
- Deterministic policy tests include market/passive/wait/slice branches and adverse edge cases.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.
- A pessimistic/insufficient-liquidity scenario must not produce an impossible full fill.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not assume touch=fill, infinite depth, zero fees, or zero latency unless a named benchmark explicitly requires it.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(5.12): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 5.13: Execution Cost Breakdown Artifact

**Status:** `[ ]` Not Started  
**Depends on:** `5.3, 5.4, 5.10, 5.12`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 5 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Produce spread, fee, slippage, latency, partial-fill/fill-opportunity, adverse-selection, and implementation-shortfall breakdowns.
- Reconcile components to total execution cost using one documented sign convention.
- Include run/config/order identifiers so every row is auditable back to decision/book state.

**Expected Outputs**
- Auditable execution-cost artifact decomposing spread, fee, slippage, latency, fill/partial-fill effects, adverse selection, and shortfall.
- Artifact includes configuration/provenance identifiers and reconciles to total realized execution cost.
- Regression test verifies component sum and sign convention on a tiny deterministic scenario.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.
- A pessimistic/insufficient-liquidity scenario must not produce an impossible full fill.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not assume touch=fill, infinite depth, zero fees, or zero latency unless a named benchmark explicitly requires it.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(5.13): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
## Phase 6 — Replay Backtesting, PnL & Execution Benchmarks

### Task 6.1: Event Replay Engine

**Status:** `[ ]` Not Started  
**Depends on:** `5.13`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 6 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Replay market events/snapshots in deterministic chronological/sequence order.
- Expose state at arbitrary decision timestamps.
- Stop on invalid reconstruction intervals.

**Expected Outputs**
- Deterministic replay/backtest component under `src/flowbook/backtest/` with chronological event processing.
- Tiny regression scenario with exact expected orders/fills/inventory/cost/PnL.
- Backtest artifact records all configs, dataset/run identifiers, and execution assumptions.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.
- A pessimistic/insufficient-liquidity scenario must not produce an impossible full fill.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not assume touch=fill, infinite depth, zero fees, or zero latency unless a named benchmark explicitly requires it.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(6.1): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 6.2: Feature / Prediction Replay Integration

**Status:** `[ ]` Not Started  
**Depends on:** `4.7, 5.1`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 6 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Compute/load feature snapshots and model predictions at replay time only.
- Prevent future cached features from being read early.
- Record model/calibration ids.

**Expected Outputs**
- Deterministic replay/backtest component under `src/flowbook/backtest/` with chronological event processing.
- Tiny regression scenario with exact expected orders/fills/inventory/cost/PnL.
- Backtest artifact records all configs, dataset/run identifiers, and execution assumptions.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.
- A pessimistic/insufficient-liquidity scenario must not produce an impossible full fill.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not assume touch=fill, infinite depth, zero fees, or zero latency unless a named benchmark explicitly requires it.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(6.2): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 6.3: Decision Trigger Engine

**Status:** `[ ]` Not Started  
**Depends on:** `6.2`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 6 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Define when the strategy may issue decisions based on event/time rules.
- Prevent duplicate decisions from the same trigger unless configured.
- Store decision reason.

**Expected Outputs**
- Deterministic replay/backtest component under `src/flowbook/backtest/` with chronological event processing.
- Tiny regression scenario with exact expected orders/fills/inventory/cost/PnL.
- Backtest artifact records all configs, dataset/run identifiers, and execution assumptions.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.
- A pessimistic/insufficient-liquidity scenario must not produce an impossible full fill.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not assume touch=fill, infinite depth, zero fees, or zero latency unless a named benchmark explicitly requires it.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(6.3): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 6.4: Order Lifecycle Replay

**Status:** `[ ]` Not Started  
**Depends on:** `6.1, 6.3, 5.6`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 6 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Advance submitted orders through latency, arrival, working, cancellation, and fill states.
- Use only future events after arrival for fills.
- Support concurrent parent/child order ids.

**Expected Outputs**
- Deterministic replay/backtest component under `src/flowbook/backtest/` with chronological event processing.
- Tiny regression scenario with exact expected orders/fills/inventory/cost/PnL.
- Backtest artifact records all configs, dataset/run identifiers, and execution assumptions.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.
- A pessimistic/insufficient-liquidity scenario must not produce an impossible full fill.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not assume touch=fill, infinite depth, zero fees, or zero latency unless a named benchmark explicitly requires it.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(6.4): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 6.5: Position / Inventory Accounting

**Status:** `[ ]` Not Started  
**Depends on:** `6.4`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 6 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Track filled quantity, average price, inventory, cash/PnL where strategy evaluation needs positions.
- Handle partial fills correctly.
- Keep execution-only shortfall evaluation available without directional inventory strategy.

**Expected Outputs**
- Deterministic replay/backtest component under `src/flowbook/backtest/` with chronological event processing.
- Tiny regression scenario with exact expected orders/fills/inventory/cost/PnL.
- Backtest artifact records all configs, dataset/run identifiers, and execution assumptions.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.
- A pessimistic/insufficient-liquidity scenario must not produce an impossible full fill.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not assume touch=fill, infinite depth, zero fees, or zero latency unless a named benchmark explicitly requires it.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(6.5): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 6.6: Market-Now Benchmark Backtest

**Status:** `[ ]` Not Started  
**Depends on:** `6.5`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 6 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Evaluate immediate aggressive execution under identical latency/fees/size constraints.
- Use as primary cost baseline.
- Report coverage/unfilled quantity.

**Expected Outputs**
- Deterministic replay/backtest component under `src/flowbook/backtest/` with chronological event processing.
- Tiny regression scenario with exact expected orders/fills/inventory/cost/PnL.
- Backtest artifact records all configs, dataset/run identifiers, and execution assumptions.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.
- A pessimistic/insufficient-liquidity scenario must not produce an impossible full fill.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not assume touch=fill, infinite depth, zero fees, or zero latency unless a named benchmark explicitly requires it.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(6.6): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 6.7: TWAP Benchmark Backtest

**Status:** `[ ]` Not Started  
**Depends on:** `6.6`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 6 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Replay TWAP using identical data and cost assumptions.
- Compare implementation shortfall fairly.
- Preserve child-order audit trail.

**Expected Outputs**
- Deterministic replay/backtest component under `src/flowbook/backtest/` with chronological event processing.
- Tiny regression scenario with exact expected orders/fills/inventory/cost/PnL.
- Backtest artifact records all configs, dataset/run identifiers, and execution assumptions.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.
- A pessimistic/insufficient-liquidity scenario must not produce an impossible full fill.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not assume touch=fill, infinite depth, zero fees, or zero latency unless a named benchmark explicitly requires it.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(6.7): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 6.8: Passive Benchmark Backtest

**Status:** `[ ]` Not Started  
**Depends on:** `6.7`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 6 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Replay passive execution under configured fill model.
- Report fill rate/time-to-fill/adverse selection.
- Include fill-model sensitivity.

**Expected Outputs**
- Deterministic replay/backtest component under `src/flowbook/backtest/` with chronological event processing.
- Tiny regression scenario with exact expected orders/fills/inventory/cost/PnL.
- Backtest artifact records all configs, dataset/run identifiers, and execution assumptions.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.
- A pessimistic/insufficient-liquidity scenario must not produce an impossible full fill.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not assume touch=fill, infinite depth, zero fees, or zero latency unless a named benchmark explicitly requires it.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(6.8): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 6.9: Adaptive FlowBook Execution Backtest

**Status:** `[ ]` Not Started  
**Depends on:** `5.12, 6.4`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 6 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Replay adaptive policy using only calibrated contemporaneous predictions/state.
- Use frozen validation-selected thresholds.
- Produce per-decision audit artifacts.

**Expected Outputs**
- Deterministic replay/backtest component under `src/flowbook/backtest/` with chronological event processing.
- Tiny regression scenario with exact expected orders/fills/inventory/cost/PnL.
- Backtest artifact records all configs, dataset/run identifiers, and execution assumptions.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.
- A pessimistic/insufficient-liquidity scenario must not produce an impossible full fill.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not assume touch=fill, infinite depth, zero fees, or zero latency unless a named benchmark explicitly requires it.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(6.9): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 6.10: Latency Stress Grid

**Status:** `[ ]` Not Started  
**Depends on:** `6.9`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 6 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Rerun execution with predefined latency scenarios.
- Do not retune model/policy per stress scenario.
- Report degradation curves.

**Expected Outputs**
- Deterministic replay/backtest component under `src/flowbook/backtest/` with chronological event processing.
- Tiny regression scenario with exact expected orders/fills/inventory/cost/PnL.
- Backtest artifact records all configs, dataset/run identifiers, and execution assumptions.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.
- A pessimistic/insufficient-liquidity scenario must not produce an impossible full fill.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not assume touch=fill, infinite depth, zero fees, or zero latency unless a named benchmark explicitly requires it.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(6.10): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 6.11: Fee / Spread / Fill Stress Grid

**Status:** `[ ]` Not Started  
**Depends on:** `6.10`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 6 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Stress fees and passive fill assumptions without test retuning.
- Report whether economic value survives conservative assumptions.
- Keep scenario ids in results.

**Expected Outputs**
- Deterministic replay/backtest component under `src/flowbook/backtest/` with chronological event processing.
- Tiny regression scenario with exact expected orders/fills/inventory/cost/PnL.
- Backtest artifact records all configs, dataset/run identifiers, and execution assumptions.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.
- A pessimistic/insufficient-liquidity scenario must not produce an impossible full fill.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not assume touch=fill, infinite depth, zero fees, or zero latency unless a named benchmark explicitly requires it.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(6.11): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 6.12: Gross / Net PnL & Shortfall Aggregator

**Status:** `[ ]` Not Started  
**Depends on:** `6.11`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 6 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Aggregate execution and optional strategy PnL with cost decomposition.
- Keep prediction metrics separate from economic results.
- Support day/session/market aggregation.

**Expected Outputs**
- Deterministic replay/backtest component under `src/flowbook/backtest/` with chronological event processing.
- Tiny regression scenario with exact expected orders/fills/inventory/cost/PnL.
- Backtest artifact records all configs, dataset/run identifiers, and execution assumptions.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.
- A pessimistic/insufficient-liquidity scenario must not produce an impossible full fill.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not assume touch=fill, infinite depth, zero fees, or zero latency unless a named benchmark explicitly requires it.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(6.12): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 6.13: Deterministic End-to-End Regression Backtest

**Status:** `[ ]` Not Started  
**Depends on:** `6.6, 6.7, 6.8, 6.9, 6.12`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 6 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Freeze a synthetic fixture run with expected predictions/fills/costs/metrics hashes.
- CI fails on unexplained drift.
- Require explicit fixture version bump for intentional change.

**Expected Outputs**
- Deterministic replay/backtest component under `src/flowbook/backtest/` with chronological event processing.
- Tiny regression scenario with exact expected orders/fills/inventory/cost/PnL.
- Backtest artifact records all configs, dataset/run identifiers, and execution assumptions.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.
- A pessimistic/insufficient-liquidity scenario must not produce an impossible full fill.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not assume touch=fill, infinite depth, zero fees, or zero latency unless a named benchmark explicitly requires it.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(6.13): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
## Phase 7 — Robustness, Statistics & Reproducible Research

### Task 7.1: Extended Prediction Metrics & Evaluation Suite

**Status:** `[ ]` Not Started  
**Depends on:** `4.6, 6.13`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 7 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Extend the shared Task 4.6 prediction metrics into reproducible out-of-sample evaluation artifacts.
- Report aggregate plus per-day/per-market/per-regime views needed for later uncertainty analysis.
- Evaluate only untouched test predictions/artifacts; do not reselect models or thresholds here.

**Expected Outputs**
- Extended out-of-sample prediction evaluation built on the shared core metric API from Task 4.6.
- Outputs include per-market/day breakdowns and uncertainty-ready sample identifiers, not just aggregate headline scores.
- Tests verify untouched-test evaluation and consistent class/label handling.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not optimize/report against the final test set or hide unfavorable runs.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(7.1): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 7.2: Calibration / Reliability Report

**Status:** `[ ]` Not Started  
**Depends on:** `7.1`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 7 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Generate reliability tables/curves and calibration error by day/market.
- Include bin counts.
- Compare raw vs calibrated probabilities.

**Expected Outputs**
- Evaluation/statistical artifact under `src/flowbook/evaluation/` or `src/flowbook/reporting/`.
- Output is reproducible from saved run artifacts and discloses selection/uncertainty assumptions.
- Tests cover aggregation/index alignment and at least one misleading/cherry-pick-prone edge case.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not optimize/report against the final test set or hide unfavorable runs.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(7.2): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 7.3: Execution Metrics Suite

**Status:** `[ ]` Not Started  
**Depends on:** `7.2`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 7 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Compute fill rate, time to fill, VWAP, shortfall, fee/slippage, adverse selection, and partial-fill rates.
- Aggregate by execution policy.
- Preserve sample counts.

**Expected Outputs**
- Evaluation/statistical artifact under `src/flowbook/evaluation/` or `src/flowbook/reporting/`.
- Output is reproducible from saved run artifacts and discloses selection/uncertainty assumptions.
- Tests cover aggregation/index alignment and at least one misleading/cherry-pick-prone edge case.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not optimize/report against the final test set or hide unfavorable runs.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(7.3): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 7.4: Liquidity-State Attribution

**Status:** `[ ]` Not Started  
**Depends on:** `4.10, 6.12`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 7 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Evaluate prediction and execution performance by liquidity/toxicity state.
- Report time/sample share of each state.
- Check whether adaptive policy gains are concentrated in one state.

**Expected Outputs**
- Evaluation/statistical artifact under `src/flowbook/evaluation/` or `src/flowbook/reporting/`.
- Output is reproducible from saved run artifacts and discloses selection/uncertainty assumptions.
- Tests cover aggregation/index alignment and at least one misleading/cherry-pick-prone edge case.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not optimize/report against the final test set or hide unfavorable runs.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(7.4): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 7.5: Feature Ablation Study

**Status:** `[ ]` Not Started  
**Depends on:** `7.4`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 7 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Remove feature families such as microprice, OFI, depth, trade flow one at a time.
- Keep splits/models otherwise comparable.
- Report predictive and economic changes.

**Expected Outputs**
- Evaluation/statistical artifact under `src/flowbook/evaluation/` or `src/flowbook/reporting/`.
- Output is reproducible from saved run artifacts and discloses selection/uncertainty assumptions.
- Tests cover aggregation/index alignment and at least one misleading/cherry-pick-prone edge case.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not optimize/report against the final test set or hide unfavorable runs.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(7.5): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 7.6: Model Complexity Comparison

**Status:** `[ ]` Not Started  
**Depends on:** `4.1, 4.4, 4.5`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 7 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Compare mandatory heuristic/logistic/boosting baselines using identical split, metric, calibration, and cost assumptions.
- Include optional CNN/LSTM/Transformer only when their completed artifacts exist.
- Missing optional baselines must be reported as not-run and must not block this task or final reporting.

**Expected Outputs**
- Complexity comparison for mandatory heuristic/logistic/boosting models; optional deep baselines are included only if artifacts exist.
- Missing optional deep artifacts are reported as not-run, never as a failure of the Core MVP.
- Comparison uses the same split, metrics, and calibration policy across included models.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not optimize/report against the final test set or hide unfavorable runs.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(7.6): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 7.7: Unseen-Day / Unseen-Market Generalization

**Status:** `[ ]` Not Started  
**Depends on:** `7.6`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 7 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Evaluate on held-out days/market lifecycles not used in training.
- For multi-symbol sources, optionally evaluate unseen symbols.
- State exactly what kind of generalization is tested.

**Expected Outputs**
- Evaluation/statistical artifact under `src/flowbook/evaluation/` or `src/flowbook/reporting/`.
- Output is reproducible from saved run artifacts and discloses selection/uncertainty assumptions.
- Tests cover aggregation/index alignment and at least one misleading/cherry-pick-prone edge case.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not optimize/report against the final test set or hide unfavorable runs.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(7.7): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 7.8: Horizon / Threshold Robustness

**Status:** `[ ]` Not Started  
**Depends on:** `7.7`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 7 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Evaluate pre-specified horizons and label thresholds.
- Register all variants.
- Do not choose the test-best horizon after seeing test results.

**Expected Outputs**
- Evaluation/statistical artifact under `src/flowbook/evaluation/` or `src/flowbook/reporting/`.
- Output is reproducible from saved run artifacts and discloses selection/uncertainty assumptions.
- Tests cover aggregation/index alignment and at least one misleading/cherry-pick-prone edge case.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not optimize/report against the final test set or hide unfavorable runs.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(7.8): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 7.9: Dependence-Aware Bootstrap / Confidence Intervals

**Status:** `[ ]` Not Started  
**Depends on:** `7.3, 7.7`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 7 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Bootstrap at day/session/market block level rather than independent ticks where appropriate.
- Compute uncertainty for key metric differences.
- Report block unit and sample count.

**Expected Outputs**
- Evaluation/statistical artifact under `src/flowbook/evaluation/` or `src/flowbook/reporting/`.
- Output is reproducible from saved run artifacts and discloses selection/uncertainty assumptions.
- Tests cover aggregation/index alignment and at least one misleading/cherry-pick-prone edge case.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not optimize/report against the final test set or hide unfavorable runs.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(7.9): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 7.10: Search / Selection Bias Registry

**Status:** `[ ]` Not Started  
**Depends on:** `7.9`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 7 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Summarize number of feature/model/threshold/policy variants searched.
- Keep selection metric and validation results.
- Generate plain-language overfitting disclosure.

**Expected Outputs**
- Evaluation/statistical artifact under `src/flowbook/evaluation/` or `src/flowbook/reporting/`.
- Output is reproducible from saved run artifacts and discloses selection/uncertainty assumptions.
- Tests cover aggregation/index alignment and at least one misleading/cherry-pick-prone edge case.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not optimize/report against the final test set or hide unfavorable runs.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(7.10): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 7.11: Capacity / Self-Impact Limitation Analysis

**Status:** `[ ]` Not Started  
**Depends on:** `7.10`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 7 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Report parent size relative to visible depth and volume.
- Quantify how results change under tighter participation caps.
- Explicitly state that no-impact simulation is not institutional capacity evidence.

**Expected Outputs**
- Evaluation/statistical artifact under `src/flowbook/evaluation/` or `src/flowbook/reporting/`.
- Output is reproducible from saved run artifacts and discloses selection/uncertainty assumptions.
- Tests cover aggregation/index alignment and at least one misleading/cherry-pick-prone edge case.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not optimize/report against the final test set or hide unfavorable runs.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(7.11): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 7.12: Reproducible Research Report Builder

**Status:** `[ ]` Not Started  
**Depends on:** `7.1, 7.2, 7.3, 7.4, 7.5, 7.6, 7.7, 7.8, 7.9, 7.10, 7.11`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 7 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Generate data-quality, prediction, calibration, execution, robustness, and limitation tables/figures.
- Include negative/null results.
- Embed run/config/dataset manifest ids.

**Expected Outputs**
- Evaluation/statistical artifact under `src/flowbook/evaluation/` or `src/flowbook/reporting/`.
- Output is reproducible from saved run artifacts and discloses selection/uncertainty assumptions.
- Tests cover aggregation/index alignment and at least one misleading/cherry-pick-prone edge case.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.
- Run the relevant adversarial reviewer/integrity check and resolve every BLOCKER/HIGH finding.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.
- Do not optimize/report against the final test set or hide unfavorable runs.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(7.12): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
## Phase 8 — Dashboard, CLI, CI/CD & Portfolio Release

### Task 8.1: Streamlit Run / Dataset Selector

**Status:** `[ ]` Not Started  
**Depends on:** `7.12`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 8 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Create read-only dashboard shell loading immutable run artifacts.
- Display dataset/license/version and run integrity metadata.
- Do not silently recompute research.

**Expected Outputs**
- User-facing CLI/dashboard/release component that reads existing artifacts rather than recomputing hidden alternate logic.
- Smoke/integration test exercises the user-visible path on bundled synthetic fixtures.
- No credentials, restricted data, or placeholder performance claims are embedded in release artifacts.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(8.1): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 8.2: Interactive Order Book Ladder

**Status:** `[ ]` Not Started  
**Depends on:** `8.1`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 8 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Visualize bid/ask depth for a selected historical timestamp.
- Show mid, spread, microprice, and sequence/quality status.
- Respect source depth only.

**Expected Outputs**
- User-facing CLI/dashboard/release component that reads existing artifacts rather than recomputing hidden alternate logic.
- Smoke/integration test exercises the user-visible path on bundled synthetic fixtures.
- No credentials, restricted data, or placeholder performance claims are embedded in release artifacts.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(8.2): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 8.3: Microstructure Feature Dashboard

**Status:** `[ ]` Not Started  
**Depends on:** `8.2`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 8 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Display imbalance, OFI, depth, trade flow, activity, volatility, and feature history.
- Show feature config/version.
- Mark missing/source-inapplicable features.

**Expected Outputs**
- User-facing CLI/dashboard/release component that reads existing artifacts rather than recomputing hidden alternate logic.
- Smoke/integration test exercises the user-visible path on bundled synthetic fixtures.
- No credentials, restricted data, or placeholder performance claims are embedded in release artifacts.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(8.3): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 8.4: Forecast & Calibration Dashboard

**Status:** `[ ]` Not Started  
**Depends on:** `8.3`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 8 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Show P(up/flat/down), model comparison, reliability/calibration, and horizon.
- Keep raw/calibrated probabilities distinct.
- Expose final-test status.

**Expected Outputs**
- User-facing CLI/dashboard/release component that reads existing artifacts rather than recomputing hidden alternate logic.
- Smoke/integration test exercises the user-visible path on bundled synthetic fixtures.
- No credentials, restricted data, or placeholder performance claims are embedded in release artifacts.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(8.4): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 8.5: Liquidity / Toxicity State Dashboard

**Status:** `[ ]` Not Started  
**Depends on:** `8.4`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 8 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Show current state, spread/depth/volatility inputs, and adverse-selection proxy.
- Display state thresholds/model version.
- Do not show future adverse-selection outcome as live input.

**Expected Outputs**
- User-facing CLI/dashboard/release component that reads existing artifacts rather than recomputing hidden alternate logic.
- Smoke/integration test exercises the user-visible path on bundled synthetic fixtures.
- No credentials, restricted data, or placeholder performance claims are embedded in release artifacts.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(8.5): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 8.6: Execution Simulator Dashboard

**Status:** `[ ]` Not Started  
**Depends on:** `8.5`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 8 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Allow a research parent order to compare market/TWAP/passive/adaptive policies.
- Display latency, fills, partial fills, fees, and shortfall.
- Use historical run artifacts or deterministic replay, never live real-order submission.

**Expected Outputs**
- User-facing CLI/dashboard/release component that reads existing artifacts rather than recomputing hidden alternate logic.
- Smoke/integration test exercises the user-visible path on bundled synthetic fixtures.
- No credentials, restricted data, or placeholder performance claims are embedded in release artifacts.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(8.6): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 8.7: Backtest / Stress Dashboard

**Status:** `[ ]` Not Started  
**Depends on:** `8.6`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 8 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Show benchmark comparison, gross/net economics, latency stress, fee stress, and fill sensitivity.
- Include sample counts and coverage.
- Keep prediction accuracy separate from execution value.

**Expected Outputs**
- User-facing CLI/dashboard/release component that reads existing artifacts rather than recomputing hidden alternate logic.
- Smoke/integration test exercises the user-visible path on bundled synthetic fixtures.
- No credentials, restricted data, or placeholder performance claims are embedded in release artifacts.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(8.7): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 8.8: Historical Decision Audit Trail

**Status:** `[ ]` Not Started  
**Depends on:** `6.9, 6.12`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 8 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- For one decision, show exact feature snapshot, model/calibrator, prediction, state, action, latency, arrival book, fills, and cost decomposition.
- Trace to raw/dataset snapshot ids.
- Demonstrate no future data was used.

**Expected Outputs**
- User-facing CLI/dashboard/release component that reads existing artifacts rather than recomputing hidden alternate logic.
- Smoke/integration test exercises the user-visible path on bundled synthetic fixtures.
- No credentials, restricted data, or placeholder performance claims are embedded in release artifacts.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(8.8): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 8.9: Typer CLI for Data / Features / Train / Backtest / Report

**Status:** `[ ]` Not Started  
**Depends on:** `8.8`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 8 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Implement practical CLI commands around the pipeline.
- Support fixture demo without external credentials.
- Fail clearly when external dataset paths/tokens are absent.

**Expected Outputs**
- User-facing CLI/dashboard/release component that reads existing artifacts rather than recomputing hidden alternate logic.
- Smoke/integration test exercises the user-visible path on bundled synthetic fixtures.
- No credentials, restricted data, or placeholder performance claims are embedded in release artifacts.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(8.9): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 8.10: End-to-End Portfolio Demo Pipeline

**Status:** `[ ]` Not Started  
**Depends on:** `8.9`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 8 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Provide a documented fixture demo and a real-data MVP command sequence.
- Produce dashboard-ready artifacts.
- Keep raw dataset download separate from repository.

**Expected Outputs**
- User-facing CLI/dashboard/release component that reads existing artifacts rather than recomputing hidden alternate logic.
- Smoke/integration test exercises the user-visible path on bundled synthetic fixtures.
- No credentials, restricted data, or placeholder performance claims are embedded in release artifacts.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(8.10): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 8.11: Release CI & Clean-Clone Regression Gate

**Status:** `[ ]` Not Started  
**Depends on:** `6.13, 8.10`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 8 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Strengthen baseline CI into a release clean-clone gate.
- Run strict repository validation, compile/import smoke, Ruff, format check, Mypy, full tests, leakage/integrity checks, and deterministic regression fixture.
- Require no external market-data credentials in CI and fail on skipped mandatory quality tooling.

**Expected Outputs**
- Release CI runs `python scripts/quality_gate.py --mode repo --strict-tools` in a clean clone.
- CI runs deterministic regression fixtures without external market-data credentials.
- A release gate fails on structure, typing/lint, test, leakage/integrity, or deterministic-regression failures.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(8.11): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 8.12: Secrets / Data License / Dependency Audit

**Status:** `[ ]` Not Started  
**Depends on:** `8.11`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 8 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Check for credentials, restricted raw data, dataset licensing notes, dependency issues, and oversized committed files.
- Generate release checklist.
- Do not upload datasets automatically.

**Expected Outputs**
- User-facing CLI/dashboard/release component that reads existing artifacts rather than recomputing hidden alternate logic.
- Smoke/integration test exercises the user-visible path on bundled synthetic fixtures.
- No credentials, restricted data, or placeholder performance claims are embedded in release artifacts.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(8.12): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.

---
### Task 8.13: Portfolio README Results & Release Checklist

**Status:** `[ ]` Not Started  
**Depends on:** `8.12`  
**Track:** `Core MVP`  

**Purpose**  
Advance Phase 8 while preserving market-data chronology, leakage safety,
execution realism, reproducibility, and strict task scope.

**Task-Specific Implementation Contract**
- Prepare final README result sections, architecture, dataset notes, methodology, limitations, screenshots, and demo commands.
- Require actual measured results rather than placeholder claims.
- Create release/tag instructions without rewriting Git history.

**Expected Outputs**
- User-facing CLI/dashboard/release component that reads existing artifacts rather than recomputing hidden alternate logic.
- Smoke/integration test exercises the user-visible path on bundled synthetic fixtures.
- No credentials, restricted data, or placeholder performance claims are embedded in release artifacts.

**Acceptance Tests**
- Run the narrowest task-specific tests and show the exact command/result.
- Run `python scripts/quality_gate.py --mode changed --strict-tools` before marking the task complete.

**Non-Goals**
- Do not implement downstream roadmap tasks merely because they are convenient.

**Required Verification**
- Run tests directly relevant to this task.
- Run sequence/leakage/execution-integrity checks when applicable.
- Run `git diff --check`.
- Confirm no unrelated files, secrets, or restricted raw data are staged.

**Definition of Done**
- [ ] Task implementation exists.
- [ ] Relevant automated tests pass.
- [ ] Leakage / sequence / execution invariants pass where applicable.
- [ ] Dataset and research provenance are preserved.
- [ ] Documentation and task status are synchronized.
- [ ] Dedicated `task(8.13): ...` commit exists.
- [ ] Commit is pushed and upstream verified when `origin` is configured.
- [ ] Claude stops before the next task.
---

## Progress Summary

| Phase | Tasks | Completed |
|---|---:|---:|
| 1 — Foundation, Data Contracts & Research Protocol | 13 | 3 |
| 2 — Dataset Adapters, Book Reconstruction & Data Quality | 13 | 0 |
| 3 — Microstructure Features, Labels & Leakage-Safe Splits | 14 | 0 |
| 4 — Forecast Models, Calibration & Liquidity State | 13 | 0 |
| 5 — Execution Models, Fill Simulation & Cost Accounting | 13 | 0 |
| 6 — Replay Backtesting, PnL & Execution Benchmarks | 13 | 0 |
| 7 — Robustness, Statistics & Reproducible Research | 12 | 0 |
| 8 — Dashboard, CLI, CI/CD & Portfolio Release | 13 | 0 |
| **Total** | **104** | **3** |
