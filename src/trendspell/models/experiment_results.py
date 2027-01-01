"""Typed aggregate and contrast outputs for Phase 3 runs."""

from typing import Literal
import math

from pydantic import BaseModel, Field, model_validator


class ExperimentMetrics(BaseModel):
    model_config = {"frozen": True, "extra": "forbid", "allow_inf_nan": False}

    viewer_count: int = Field(ge=0)
    expected_attentive_count: float = Field(ge=0.0)
    attention_probability_expected: float = Field(ge=0.0, le=1.0)
    attention_rate_sampled: float = Field(ge=0.0, le=1.0)
    relevance_probability_expected: float | None = Field(default=None, ge=0.0, le=1.0)
    trust_probability_expected: float | None = Field(default=None, ge=0.0, le=1.0)
    affordability_probability_expected: float = Field(ge=0.0, le=1.0)
    consideration_probability_expected: float = Field(ge=0.0, le=1.0)
    consideration_rate_sampled: float = Field(ge=0.0, le=1.0)
    engagement_probability_expected: float = Field(ge=0.0, le=1.0)
    engagement_rate_sampled: float = Field(ge=0.0, le=1.0)
    baseline_intention_probability_expected: float = Field(ge=0.0, le=1.0)
    baseline_intention_rate_sampled: float = Field(ge=0.0, le=1.0)
    exposure_attributed_intention_probability_expected: float = Field(ge=0.0, le=1.0)
    exposure_attributed_intention_rate_sampled: float = Field(ge=0.0, le=1.0)
    total_intention_probability_expected: float = Field(ge=0.0, le=1.0)
    total_intention_rate_sampled: float = Field(ge=0.0, le=1.0)

    @model_validator(mode="after")
    def validate_attention_denominator(self) -> "ExperimentMetrics":
        expected_count = self.attention_probability_expected * self.viewer_count
        if not math.isclose(self.expected_attentive_count, expected_count, rel_tol=1e-9, abs_tol=1e-9):
            raise ValueError("expected_attentive_count must equal mean attention probability times viewer_count")
        if self.viewer_count == 0 and (
            self.relevance_probability_expected is not None
            or self.trust_probability_expected is not None
        ):
            raise ValueError("conditional relevance/trust must be null for an empty population")
        return self


class MetricContrast(BaseModel):
    model_config = {"frozen": True, "extra": "forbid", "allow_inf_nan": False}

    metric: str
    baseline: float | None = Field(default=None, ge=0.0, le=1.0)
    treatment: float | None = Field(default=None, ge=0.0, le=1.0)
    absolute_difference: float | None = Field(default=None, ge=-1.0, le=1.0)
    percentage_point_difference: float | None = Field(default=None, ge=-100.0, le=100.0)
    relative_change_percent: float | None
    sampled_paired_difference_mcse: float | None = Field(default=None, ge=0.0)
    denominator_viewer_count: int = Field(ge=0)
    denominator_kind: Literal["viewer_count", "expected_attention"] = "viewer_count"
    baseline_expected_attentive_count: float | None = Field(default=None, ge=0.0)
    treatment_expected_attentive_count: float | None = Field(default=None, ge=0.0)
    relative_change_undefined_reason: str | None = None

    @model_validator(mode="after")
    def validate_conditional_denominators(self) -> "MetricContrast":
        if self.denominator_kind == "expected_attention" and (
            self.baseline_expected_attentive_count is None
            or self.treatment_expected_attentive_count is None
        ):
            raise ValueError("conditional contrast must record expected-attention denominators for A and B")
        return self


class VariantRunResult(BaseModel):
    model_config = {"frozen": True, "extra": "forbid"}

    variant_id: str
    replicate_id: int = Field(ge=0)
    metrics: ExperimentMetrics


class SegmentRunResult(BaseModel):
    model_config = {"frozen": True, "extra": "forbid"}

    segment_id: str
    definition_version: str | None = None
    predicate: str | None = None
    selected_population_count: int = Field(ge=0)
    member_count: int = Field(ge=0)
    excluded_count: int = Field(ge=0)
    empty: bool
    small_segment: bool
    variants: tuple[VariantRunResult, ...]

    @model_validator(mode="after")
    def validate_segment_denominators(self) -> "SegmentRunResult":
        if self.member_count + self.excluded_count != self.selected_population_count:
            raise ValueError("segment member and excluded counts must sum to selected population count")
        if self.empty != (self.member_count == 0):
            raise ValueError("empty flag must match the segment member count")
        if any(item.metrics.viewer_count != self.member_count for item in self.variants):
            raise ValueError("segment metric viewer_count must equal segment member_count")
        return self


class ExperimentRunResult(BaseModel):
    model_config = {"frozen": True, "extra": "forbid"}

    experiment_id: str
    experiment_version: str
    engine_version: str
    python_version: str
    pydantic_version: str
    parameter_set_id: str
    parameter_model_version: str
    parameter_provisional: bool
    parameter_hash: str
    viewer_snapshot_id: str
    viewer_snapshot_hash: str
    viewer_snapshot_source_description: str
    viewer_snapshot_version: int
    feature_mapping_version: str
    small_segment_threshold: int | None
    variant_input_hashes: dict[str, str]
    variant_entity_ids: dict[str, dict[str, str]]
    randomization_policy_version: str
    master_seed: int
    replicate_count: int
    segments: tuple[SegmentRunResult, ...]
    contrasts: dict[str, tuple[MetricContrast, ...]]
    sensitivity_parameter_set_ids: tuple[str, ...]
    explanation: str


class SensitivityValue(BaseModel):
    model_config = {"frozen": True, "extra": "forbid", "allow_inf_nan": False}

    parameter_set_id: str
    baseline_value: float | None = Field(default=None, ge=0.0, le=1.0)
    treatment_value: float | None = Field(default=None, ge=0.0, le=1.0)
    absolute_difference: float | None = Field(default=None, ge=-1.0, le=1.0)
    percentage_point_difference: float | None = Field(default=None, ge=-100.0, le=100.0)
    relative_change_percent: float | None = None


class SensitivityContrast(BaseModel):
    model_config = {"frozen": True, "extra": "forbid", "allow_inf_nan": False}

    comparison_id: str
    metric: str
    values: tuple[SensitivityValue, ...]
    contrast_min: float | None
    contrast_max: float | None
    direction_stable_across_supplied_sets: bool | None


class SensitivityAnalysisResult(BaseModel):
    model_config = {"frozen": True, "extra": "forbid"}

    experiment_id: str
    runs: dict[str, ExperimentRunResult]
    comparisons: tuple[SensitivityContrast, ...]
    interpretation: str


__all__ = [
    "ExperimentMetrics", "ExperimentRunResult", "MetricContrast",
    "SegmentRunResult", "SensitivityAnalysisResult", "SensitivityContrast",
    "SensitivityValue", "VariantRunResult",
]
