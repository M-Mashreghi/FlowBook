"""Load and validate FlowBook YAML configs, resolving research-config references."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, TypeVar

import yaml
from pydantic import BaseModel, ValidationError

from flowbook.config.models import (
    DatasetConfig,
    ExecutionConfig,
    FeatureConfig,
    LabelConfig,
    ModelConfig,
    ResearchConfig,
)

ConfigT = TypeVar("ConfigT", bound=BaseModel)

REFERENCE_TYPES: dict[str, type[BaseModel]] = {
    "dataset_config": DatasetConfig,
    "feature_config": FeatureConfig,
    "label_config": LabelConfig,
    "model_config": ModelConfig,
    "execution_config": ExecutionConfig,
}


class ConfigError(ValueError):
    """A config file is missing, malformed, or fails validation."""


class _UniqueKeyLoader(yaml.SafeLoader):
    """SafeLoader that rejects duplicate mapping keys instead of keeping the last one."""


def _construct_unique_mapping(
    loader: _UniqueKeyLoader, node: yaml.MappingNode, deep: bool = False
) -> dict[Any, Any]:
    seen: set[Any] = set()
    for key_node, _ in node.value:
        key = loader.construct_object(key_node, deep=deep)
        if key in seen:
            raise yaml.constructor.ConstructorError(
                None, None, f"duplicate key {key!r}", key_node.start_mark
            )
        seen.add(key)
    return loader.construct_mapping(node, deep=deep)


_UniqueKeyLoader.add_constructor(
    yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _construct_unique_mapping
)


def read_yaml(path: Path) -> dict[str, Any]:
    if not path.is_file():
        raise ConfigError(f"Config file not found: {path}")
    try:
        data = yaml.load(path.read_text(encoding="utf-8"), Loader=_UniqueKeyLoader)
    except yaml.YAMLError as exc:
        raise ConfigError(f"Invalid YAML in {path}: {exc}") from exc
    if not isinstance(data, dict):
        raise ConfigError(f"Config {path} must be a YAML mapping at the top level")
    return data


def load_config(path: str | Path, model: type[ConfigT]) -> ConfigT:
    """Load ``path`` and validate it against ``model``."""
    path = Path(path)
    try:
        return model.model_validate(read_yaml(path))
    except ValidationError as exc:
        raise ConfigError(f"{path} is not a valid {model.__name__}:\n{exc}") from exc


def find_project_root(path: Path) -> Path:
    """Nearest ancestor of ``path`` that contains ``pyproject.toml`` and ``configs/``."""
    for candidate in path.resolve().parents:
        if (candidate / "pyproject.toml").is_file() and (candidate / "configs").is_dir():
            return candidate
    raise ConfigError(f"Cannot find FlowBook project root above {path}")


def resolve_reference(root: Path, reference: str) -> Path:
    """Resolve a repo-relative reference; absolute paths and escapes from ``root`` are rejected."""
    if Path(reference).is_absolute():
        raise ConfigError(f"Config reference must be relative to the project root: {reference}")
    root = root.resolve()
    resolved = (root / reference).resolve()
    if not resolved.is_relative_to(root):
        raise ConfigError(f"Config reference escapes the project root: {reference}")
    if not resolved.is_file():
        raise ConfigError(f"Referenced config not found: {reference}")
    return resolved


@dataclass(frozen=True)
class ResolvedResearchConfig:
    """A research config plus every config it references, all validated."""

    path: Path
    root: Path
    config: ResearchConfig
    paths: dict[str, Path]
    dataset: DatasetConfig | None = None
    features: FeatureConfig | None = None
    labels: LabelConfig | None = None
    models: ModelConfig | None = None
    execution: ExecutionConfig | None = None


def load_research_config(
    path: str | Path, root: str | Path | None = None
) -> ResolvedResearchConfig:
    """Load a research config and deterministically resolve and validate its references.

    References are resolved against ``root`` (default: the project root above
    ``path``), never against the current working directory.
    """
    path = Path(path)
    config = load_config(path, ResearchConfig)
    project_root = Path(root).resolve() if root is not None else find_project_root(path)

    paths: dict[str, Path] = {}
    loaded: dict[str, BaseModel] = {}
    for field, reference in sorted(config.references().items()):
        try:
            resolved = resolve_reference(project_root, reference)
        except ConfigError as exc:
            raise ConfigError(f"{path}: {field}: {exc}") from exc
        paths[field] = resolved
        loaded[field] = load_config(resolved, REFERENCE_TYPES[field])

    resolved_config = ResolvedResearchConfig(
        path=path.resolve(),
        root=project_root,
        config=config,
        paths=paths,
        dataset=_typed(loaded, "dataset_config", DatasetConfig),
        features=_typed(loaded, "feature_config", FeatureConfig),
        labels=_typed(loaded, "label_config", LabelConfig),
        models=_typed(loaded, "model_config", ModelConfig),
        execution=_typed(loaded, "execution_config", ExecutionConfig),
    )
    _check_cross_references(resolved_config)
    return resolved_config


def _typed(loaded: dict[str, BaseModel], key: str, model: type[ConfigT]) -> ConfigT | None:
    value = loaded.get(key)
    assert value is None or isinstance(value, model)
    return value


def _check_cross_references(resolved: ResolvedResearchConfig) -> None:
    settings = resolved.config.research
    if settings is None:
        return
    if resolved.labels is None:
        raise ConfigError(f"{resolved.path}: research.primary_horizon needs a label_config")
    horizons = resolved.labels.classification.horizons.clock
    if settings.primary_horizon not in horizons:
        raise ConfigError(
            f"{resolved.path}: research.primary_horizon {settings.primary_horizon!r} "
            f"is not a label horizon {horizons}"
        )
