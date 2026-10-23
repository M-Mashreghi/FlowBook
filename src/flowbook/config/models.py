"""Typed schemas for FlowBook YAML configs.

Every model forbids unknown fields so a misspelled or stale key fails loudly
instead of being silently ignored. Research invariants that a config must not
be able to switch off (causal features, validation-only model selection) are
typed as ``Literal[True]``.
"""

from __future__ import annotations

from datetime import date
from typing import Annotated, Literal

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    NonNegativeInt,
    PositiveInt,
    StringConstraints,
    field_validator,
    model_validator,
)

Duration = Annotated[str, StringConstraints(pattern=r"^[1-9][0-9]*(ms|s|m|h)$")]
Name = Annotated[str, StringConstraints(min_length=1, strip_whitespace=True)]


class StrictModel(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)


def _unique(values: list[str], what: str) -> list[str]:
    duplicates = sorted({v for v in values if values.count(v) > 1})
    if duplicates:
        raise ValueError(f"duplicate {what}: {duplicates}")
    return values


# ---- datasets ---------------------------------------------------------------


class DatasetSchema(StrictModel):
    type: Name
    preserve_market_lifecycle: bool = False
    preserve_token_outcome_id: bool = False


class DatasetSubset(StrictModel):
    max_days: PositiveInt | None = None
    max_symbols: PositiveInt | None = None


class DatasetConfig(StrictModel):
    dataset_id: Name
    provider: Name
    url: Annotated[str, StringConstraints(pattern=r"^https?://")]
    mode: Name
    license_note: str | None = None
    source_schema: DatasetSchema | None = Field(default=None, alias="schema")
    streams: dict[str, Name] | None = None
    symbols: list[Name] | None = None
    depth: PositiveInt | None = None
    files: dict[str, Literal["required", "optional"]] | None = None
    guards: dict[str, bool] = Field(default_factory=dict)
    default_subset: DatasetSubset | None = None


# ---- features ---------------------------------------------------------------


class RollingWindows(StrictModel):
    clock: list[Duration] = Field(min_length=1)


class FeatureConfig(StrictModel):
    feature_set: Name
    levels: list[PositiveInt] = Field(min_length=1)
    features: list[Name] = Field(min_length=1)
    rolling_windows: RollingWindows
    causal_only: Literal[True]

    @field_validator("features")
    @classmethod
    def _features_unique(cls, value: list[str]) -> list[str]:
        return _unique(value, "features")


# ---- labels -----------------------------------------------------------------


class Horizons(StrictModel):
    clock: list[Duration] = Field(min_length=1)


class LabelThreshold(StrictModel):
    type: Name
    ticks: PositiveInt


class ClassificationLabels(StrictModel):
    classes: list[Name] = Field(min_length=2)
    horizons: Horizons
    threshold: LabelThreshold

    @field_validator("classes")
    @classmethod
    def _classes_unique(cls, value: list[str]) -> list[str]:
        return _unique(value, "classes")


class RegressionLabels(StrictModel):
    enabled: bool
    target: Name


class LabelConfig(StrictModel):
    label_set: Name
    anchor_price: Name
    classification: ClassificationLabels
    regression: RegressionLabels | None = None
    emit_overlap_intervals: bool


# ---- models -----------------------------------------------------------------


class ModelSelection(StrictModel):
    validation_only: Literal[True]


class CalibrationSettings(StrictModel):
    enabled: bool
    methods: list[Name] = Field(default_factory=list)


class ModelConfig(StrictModel):
    model_set: Name
    models: list[Name] = Field(min_length=1)
    optional_models: list[Name] = Field(default_factory=list)
    selection: ModelSelection
    calibration: CalibrationSettings

    @model_validator(mode="after")
    def _no_overlap(self) -> ModelConfig:
        _unique(self.models + self.optional_models, "models across models/optional_models")
        return self


# ---- execution --------------------------------------------------------------


class ParentOrder(StrictModel):
    notional_mode: Name
    max_fraction: float = Field(gt=0, le=1)


class Latency(StrictModel):
    model_ms: NonNegativeInt
    decision_ms: NonNegativeInt
    network_ms: NonNegativeInt


class FeeSchedule(StrictModel):
    fee_schedule_id: Name
    venue: Name
    category: Name
    effective_from: date | None
    effective_to: date | None
    formula: Literal["maker_taker_bps", "probability_price_curve"]
    maker_bps: float | None = None
    taker_bps: float | None = None
    rate: float | None = Field(default=None, ge=0)
    rounding_decimals: NonNegativeInt | None = None
    maker_rate: float | None = Field(default=None, ge=0)

    @model_validator(mode="after")
    def _formula_parameters(self) -> FeeSchedule:
        if self.formula == "maker_taker_bps" and (self.maker_bps is None or self.taker_bps is None):
            raise ValueError("maker_taker_bps schedules require maker_bps and taker_bps")
        if self.formula == "probability_price_curve" and self.rate is None:
            raise ValueError("probability_price_curve schedules require rate")
        if self.effective_from and self.effective_to and self.effective_to < self.effective_from:
            raise ValueError("effective_to is before effective_from")
        return self


class Fees(StrictModel):
    default_model: Name
    schedules: list[FeeSchedule] = Field(min_length=1)

    @model_validator(mode="after")
    def _ids_unique(self) -> Fees:
        _unique([s.fee_schedule_id for s in self.schedules], "fee_schedule_id")
        return self


class MarketOrder(StrictModel):
    walk_visible_book: bool
    allow_infinite_depth: bool


class PassiveOrder(StrictModel):
    touch_is_fill: bool
    fill_model: Name
    pessimistic_queue_if_unknown: bool


class Twap(StrictModel):
    slices: PositiveInt


class Impact(StrictModel):
    self_impact_model: Name
    require_size_cap_when_none: bool


class ExecutionConfig(StrictModel):
    execution_config: Name
    parent_order: ParentOrder
    latency: Latency
    fees: Fees
    market_order: MarketOrder
    passive: PassiveOrder
    twap: Twap
    impact: Impact


# ---- research ---------------------------------------------------------------


class SplitSettings(StrictModel):
    type: Name
    group_by: Name | None = None
    purge_overlap: bool
    embargo_ms: NonNegativeInt | None = None


class ResearchSettings(StrictModel):
    primary_horizon: Duration
    final_test_locked: bool


class ResearchConfig(StrictModel):
    """Research run config; ``*_config`` fields are repo-relative paths to other configs."""

    # ``model_config`` is also a YAML reference field, so it is read through an
    # alias into ``model_config_ref``.
    model_config = ConfigDict(extra="forbid", frozen=True, protected_namespaces=())

    name: Name
    dataset_config: Name | None = None
    feature_config: Name | None = None
    label_config: Name | None = None
    model_config_ref: Name | None = Field(default=None, alias="model_config")
    execution_config: Name | None = None
    split: SplitSettings | None = None
    research: ResearchSettings | None = None
    benchmarks: list[Name] | None = None
    report: dict[str, bool] | None = None

    def references(self) -> dict[str, str]:
        """Referenced config paths keyed by their YAML field name."""
        values = {
            "dataset_config": self.dataset_config,
            "feature_config": self.feature_config,
            "label_config": self.label_config,
            "model_config": self.model_config_ref,
            "execution_config": self.execution_config,
        }
        return {key: value for key, value in values.items() if value is not None}

    @model_validator(mode="after")
    def _has_reference(self) -> ResearchConfig:
        if not self.references():
            raise ValueError("research config must reference at least one other config")
        return self
