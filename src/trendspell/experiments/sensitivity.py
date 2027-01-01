"""Sensitivity runs over caller-supplied provisional parameter sets."""

from collections.abc import Mapping

from ..behavioural.parameters import ScenarioParameters
from ..models.experiment import ExperimentDefinition
from ..models.experiment_results import (
    SensitivityAnalysisResult,
    SensitivityContrast,
    SensitivityValue,
)
from .comparisons import METRIC_FIELDS
from .runner import run_experiment


def run_sensitivity(
    experiment: ExperimentDefinition,
    parameter_sets: Mapping[str, ScenarioParameters],
    metric: str = "consideration_probability_expected",
) -> SensitivityAnalysisResult:
    if not parameter_sets:
        raise ValueError("at least one explicit parameter set is required")
    if metric not in METRIC_FIELDS:
        raise ValueError(f"unsupported sensitivity metric: {metric}")
    runs = {}
    for name, parameters in parameter_sets.items():
        if name != parameters.parameter_set_id:
            raise ValueError("sensitivity keys must equal explicit parameter_set_id values")
        configured = ExperimentDefinition.model_validate(
            {**experiment.model_dump(), "parameter_set_id": parameters.parameter_set_id}
        )
        runs[name] = run_experiment(configured, parameters)

    result_values = list(runs.values())
    common_keys = set(result_values[0].contrasts)
    for result in result_values[1:]:
        common_keys.intersection_update(result.contrasts)
    comparison_keys = sorted(common_keys)
    summaries = []
    for key in comparison_keys:
        values = []
        differences = []
        for parameter_set_id, result in runs.items():
            item = next(c for c in result.contrasts[key] if c.metric == metric)
            values.append(
                SensitivityValue(
                    parameter_set_id=parameter_set_id,
                    baseline_value=item.baseline,
                    treatment_value=item.treatment,
                    absolute_difference=item.absolute_difference,
                    percentage_point_difference=item.percentage_point_difference,
                    relative_change_percent=item.relative_change_percent,
                )
            )
            if item.absolute_difference is not None:
                differences.append(item.absolute_difference)
        signs = {1 if value > 0 else -1 if value < 0 else 0 for value in differences}
        summaries.append(
            SensitivityContrast(
                comparison_id=key,
                metric=metric,
                values=tuple(values),
                contrast_min=min(differences) if differences else None,
                contrast_max=max(differences) if differences else None,
                direction_stable_across_supplied_sets=(len(signs) <= 1) if differences else None,
            )
        )
    return SensitivityAnalysisResult(
        experiment_id=experiment.experiment_id,
        runs=runs,
        comparisons=tuple(summaries),
        interpretation=(
            "Ranges and direction stability describe only the explicitly supplied provisional "
            "parameter sets; they are not empirical confidence intervals or calibration evidence."
        ),
    )
