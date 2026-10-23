# Config Contract

Typed YAML configs live under `configs/` and are loaded by `flowbook.config`.

| Folder | Model | Loader |
|---|---|---|
| `configs/datasets/` | `DatasetConfig` | `load_config(path, DatasetConfig)` |
| `configs/features/` | `FeatureConfig` | `load_config(path, FeatureConfig)` |
| `configs/labels/` | `LabelConfig` | `load_config(path, LabelConfig)` |
| `configs/models/` | `ModelConfig` | `load_config(path, ModelConfig)` |
| `configs/execution/` | `ExecutionConfig` | `load_config(path, ExecutionConfig)` |
| `configs/research/` | `ResearchConfig` | `load_research_config(path)` |

## Rules

- Unknown fields are errors at every nesting level; a typo never falls back to a default.
- Duplicate YAML keys are errors (PyYAML would otherwise keep the last one silently).
- `features.causal_only` must be `true` and `models.selection.validation_only`
  must be `true`; a config cannot switch off these research invariants.
- Fee schedules must carry the parameters their `formula` needs
  (`maker_bps`/`taker_bps` or `rate`), with unique `fee_schedule_id`s.

## Research references

A research config names other configs with `dataset_config`, `feature_config`,
`label_config`, `model_config`, and `execution_config`, and must reference at
least one. `load_research_config`:

1. resolves each reference relative to the project root (the nearest ancestor
   with `pyproject.toml` and `configs/`, or an explicit `root`), never the
   current working directory;
2. rejects absolute paths, paths that escape the root, and missing files;
3. validates each referenced file against the model for its field, so pointing
   `label_config` at a model config fails;
4. requires `research.primary_horizon` to be one of the label config's
   classification horizons.

It returns a `ResolvedResearchConfig` with the research config, the resolved
paths, and every loaded sub-config. Errors are raised as `ConfigError`.
