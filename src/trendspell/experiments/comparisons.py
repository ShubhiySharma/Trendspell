"""Absolute and relative contrasts; relative changes are undefined at zero baseline."""

import math

from ..models.experiment_results import ExperimentMetrics, MetricContrast


METRIC_FIELDS = (
    "attention_probability_expected", "attention_rate_sampled",
    "relevance_probability_expected", "trust_probability_expected",
    "affordability_probability_expected", "consideration_probability_expected",
    "consideration_rate_sampled", "engagement_probability_expected",
    "engagement_rate_sampled", "baseline_intention_probability_expected",
    "baseline_intention_rate_sampled", "exposure_attributed_intention_probability_expected",
    "exposure_attributed_intention_rate_sampled", "total_intention_probability_expected",
    "total_intention_rate_sampled",
)


def contrast(
    metric: str,
    baseline: float | None,
    treatment: float | None,
    n: int,
    baseline_expected_attentive_count: float | None = None,
    treatment_expected_attentive_count: float | None = None,
) -> MetricContrast:
    conditional_attention_metric = metric in {
        "relevance_probability_expected", "trust_probability_expected"
    }
    if baseline is None or treatment is None:
        return MetricContrast(
            metric=metric, baseline=baseline, treatment=treatment,
            absolute_difference=None, percentage_point_difference=None,
            relative_change_percent=None, denominator_viewer_count=n,
            denominator_kind=("expected_attention" if conditional_attention_metric else "viewer_count"),
            baseline_expected_attentive_count=baseline_expected_attentive_count,
            treatment_expected_attentive_count=treatment_expected_attentive_count,
            relative_change_undefined_reason="metric undefined because expected attention is zero",
        )
    difference = treatment - baseline
    return MetricContrast(
        metric=metric,
        baseline=baseline,
        treatment=treatment,
        absolute_difference=difference,
        percentage_point_difference=100.0 * difference if "probability" in metric or "rate_sampled" in metric else None,
        relative_change_percent=(
            100.0 * difference / baseline
            if baseline > 0.0 and math.isfinite(100.0 * difference / baseline)
            else None
        ),
        denominator_viewer_count=n,
        denominator_kind=("expected_attention" if conditional_attention_metric else "viewer_count"),
        baseline_expected_attentive_count=baseline_expected_attentive_count,
        treatment_expected_attentive_count=treatment_expected_attentive_count,
        relative_change_undefined_reason=(
            None
            if baseline > 0.0 and math.isfinite(100.0 * difference / baseline)
            else "baseline metric is zero"
            if baseline == 0.0
            else "relative change exceeds finite floating-point range"
        ),
    )


def metrics_contrasts(a: ExperimentMetrics, b: ExperimentMetrics) -> tuple[MetricContrast, ...]:
    return tuple(
        contrast(
            name,
            getattr(a, name),
            getattr(b, name),
            a.viewer_count,
            a.expected_attentive_count,
            b.expected_attentive_count,
        )
        for name in METRIC_FIELDS
    )
