from __future__ import annotations

import shutil
from pathlib import Path

import pytest

from flowbook.config import (
    ConfigError,
    DatasetConfig,
    ExecutionConfig,
    FeatureConfig,
    LabelConfig,
    ModelConfig,
    load_config,
    load_research_config,
)

ROOT = Path(__file__).resolve().parents[2]
CONFIGS = ROOT / "configs"


@pytest.fixture
def project(tmp_path: Path) -> Path:
    """A throwaway copy of the repo's configs with a project-root marker."""
    (tmp_path / "pyproject.toml").write_text("[project]\nname = 'x'\n", encoding="utf-8")
    shutil.copytree(CONFIGS, tmp_path / "configs")
    return tmp_path


def edit(path: Path, old: str, new: str) -> None:
    text = path.read_text(encoding="utf-8")
    assert old in text, f"{old!r} not in {path}"
    path.write_text(text.replace(old, new, 1), encoding="utf-8")


@pytest.mark.parametrize(
    ("folder", "model"),
    [
        ("datasets", DatasetConfig),
        ("features", FeatureConfig),
        ("labels", LabelConfig),
        ("models", ModelConfig),
        ("execution", ExecutionConfig),
    ],
)
def test_every_repo_config_validates(folder: str, model: type) -> None:
    files = sorted((CONFIGS / folder).glob("*.yaml"))
    assert files
    for path in files:
        assert isinstance(load_config(path, model), model)


@pytest.mark.parametrize("name", ["polymarket_mvp", "lob_prediction", "execution_backtest"])
def test_every_research_config_resolves(name: str) -> None:
    resolved = load_research_config(CONFIGS / "research" / f"{name}.yaml")

    assert resolved.root == ROOT
    assert set(resolved.paths) == set(resolved.config.references())
    for field, path in resolved.paths.items():
        assert path == (ROOT / resolved.config.references()[field]).resolve()


def test_polymarket_mvp_loads_all_referenced_configs() -> None:
    resolved = load_research_config(CONFIGS / "research" / "polymarket_mvp.yaml")

    assert resolved.dataset is not None and resolved.dataset.dataset_id == "polymarket_btc_5m_l2"
    assert resolved.features is not None and resolved.features.causal_only is True
    assert resolved.labels is not None and resolved.models is not None
    assert resolved.execution is not None
    assert resolved.execution.passive.touch_is_fill is False


def test_references_resolve_against_root_not_cwd(
    project: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    elsewhere = tmp_path / "elsewhere"
    elsewhere.mkdir()
    monkeypatch.chdir(elsewhere)

    resolved = load_research_config(project / "configs/research/lob_prediction.yaml")

    assert resolved.root == project.resolve()
    assert resolved.paths["label_config"].is_relative_to(project.resolve())


def test_unknown_field_is_rejected(project: Path) -> None:
    path = project / "configs/execution/execution_v1.yaml"
    edit(path, "  touch_is_fill: false", "  touch_is_fil: false")

    with pytest.raises(ConfigError, match="touch_is_fil"):
        load_config(path, ExecutionConfig)


def test_duplicate_key_is_rejected(project: Path) -> None:
    path = project / "configs/execution/execution_v1.yaml"
    edit(path, "  touch_is_fill: false", "  touch_is_fill: false\n  touch_is_fill: true")

    with pytest.raises(ConfigError, match="duplicate key"):
        load_config(path, ExecutionConfig)


def test_features_cannot_disable_causality(project: Path) -> None:
    path = project / "configs/features/microstructure_v1.yaml"
    edit(path, "causal_only: true", "causal_only: false")

    with pytest.raises(ConfigError, match="causal_only"):
        load_config(path, FeatureConfig)


def test_model_selection_must_be_validation_only(project: Path) -> None:
    path = project / "configs/models/baselines_v1.yaml"
    edit(path, "validation_only: true", "validation_only: false")

    with pytest.raises(ConfigError, match="validation_only"):
        load_config(path, ModelConfig)


def test_fee_schedule_requires_formula_parameters(project: Path) -> None:
    path = project / "configs/execution/execution_v1.yaml"
    edit(path, "      taker_bps: 5\n", "")

    with pytest.raises(ConfigError, match="require maker_bps and taker_bps"):
        load_config(path, ExecutionConfig)


def test_missing_reference_is_rejected(project: Path) -> None:
    (project / "configs/labels/short_horizon_v1.yaml").unlink()

    with pytest.raises(ConfigError, match="label_config: Referenced config not found"):
        load_research_config(project / "configs/research/lob_prediction.yaml")


def test_reference_of_wrong_kind_is_rejected(project: Path) -> None:
    path = project / "configs/research/lob_prediction.yaml"
    edit(path, "configs/labels/short_horizon_v1.yaml", "configs/models/baselines_v1.yaml")

    with pytest.raises(ConfigError, match="not a valid LabelConfig"):
        load_research_config(path)


@pytest.mark.parametrize("reference", ["../outside.yaml", "/etc/hosts"])
def test_reference_outside_root_is_rejected(project: Path, reference: str) -> None:
    (project.parent / "outside.yaml").write_text("model_set: x\n", encoding="utf-8")
    path = project / "configs/research/lob_prediction.yaml"
    edit(path, "configs/models/baselines_v1.yaml", reference)

    with pytest.raises(ConfigError, match="project root"):
        load_research_config(path)


def test_research_without_references_is_rejected(project: Path) -> None:
    path = project / "configs/research/empty.yaml"
    path.write_text("name: empty\n", encoding="utf-8")

    with pytest.raises(ConfigError, match="at least one other config"):
        load_research_config(path)


def test_primary_horizon_must_be_a_label_horizon(project: Path) -> None:
    path = project / "configs/research/polymarket_mvp.yaml"
    edit(path, "primary_horizon: 5s", "primary_horizon: 30s")

    with pytest.raises(ConfigError, match="not a label horizon"):
        load_research_config(path)


@pytest.mark.parametrize("content", ["", "- just\n- a list\n", "a: [unclosed\n"])
def test_non_mapping_or_malformed_yaml_is_rejected(tmp_path: Path, content: str) -> None:
    path = tmp_path / "bad.yaml"
    path.write_text(content, encoding="utf-8")

    with pytest.raises(ConfigError):
        load_config(path, ModelConfig)
