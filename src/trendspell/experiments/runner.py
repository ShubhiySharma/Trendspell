"""Viewer-by-viewer paired simulation with streaming segment accumulators."""

import hashlib
import json
import math
import sys

import pydantic

from ..behavioural.decisions import simulate_viewer
from ..behavioural.parameters import ScenarioParameters
from ..models.experiment import ExperimentDefinition
from ..models.experiment import SUPPORTED_FEATURE_MAPPING_VERSION, SUPPORTED_RANDOMIZATION_POLICY_VERSION
from ..models.experiment_results import (
    ExperimentMetrics,
    ExperimentRunResult,
    SegmentRunResult,
    VariantRunResult,
)
from .aggregation import MetricsAccumulator
from .comparisons import METRIC_FIELDS, metrics_contrasts
from .definitions import validate_experiment_definition
from .explanations import explain_experiment
from .pairing import stage_uniforms
from .resolution import resolve_inputs
from .segments import segment_member_ids


def _mean_metrics(values: list[ExperimentMetrics]) -> ExperimentMetrics:
    if not values:
        raise ValueError("at least one replicate is required")
    data = values[0].model_dump()
    for field in METRIC_FIELDS:
        candidates = [getattr(value, field) for value in values]
        defined = [value for value in candidates if value is not None]
        data[field] = sum(defined) / len(defined) if defined else None
    data["viewer_count"] = values[0].viewer_count
    data["expected_attentive_count"] = values[0].expected_attentive_count
    return ExperimentMetrics.model_validate(data)


def run_experiment(
    experiment: ExperimentDefinition,
    parameters: ScenarioParameters,
) -> ExperimentRunResult:
    # Validate and detach caller-owned mutable parameter instances for a stable run.
    parameters = ScenarioParameters.model_validate(parameters.model_dump(mode="python"))
    if experiment.parameter_set_id != parameters.parameter_set_id:
        raise ValueError("experiment parameter_set_id does not match supplied parameters")
    if experiment.viewer_snapshot.snapshot_version != 1:
        raise ValueError("unsupported viewer-input snapshot version")
    if experiment.viewer_snapshot.feature_mapping_version != SUPPORTED_FEATURE_MAPPING_VERSION:
        raise ValueError("unsupported viewer-input feature mapping version")
    if experiment.randomization_policy_version != SUPPORTED_RANDOMIZATION_POLICY_VERSION:
        raise ValueError("unsupported randomization policy version")
    validate_experiment_definition(experiment)

    records = tuple(sorted(experiment.viewer_snapshot.records, key=lambda item: item.viewer_id))
    segment_specs = [("all", frozenset(r.viewer_id for r in records), None)]
    for segment in experiment.segments:
        members = segment_member_ids(segment, records)
        segment_specs.append((segment.segment_id, members, segment))

    segment_results: list[SegmentRunResult] = []
    contrast_results = {}
    for segment_id, members, segment in segment_specs:
        metrics_by_variant: dict[str, list[ExperimentMetrics]] = {
            variant.variant_id: [] for variant in experiment.variants
        }
        for replicate_id in range(experiment.replicate_count):
            accumulators = {
                variant.variant_id: MetricsAccumulator() for variant in experiment.variants
            }
            for record in records:
                if record.viewer_id not in members:
                    continue
                shared_draws = stage_uniforms(
                    experiment.experiment_id,
                    f"{experiment.master_seed}:{replicate_id}",
                    record.viewer_id,
                    experiment.randomization_policy_version,
                )
                for variant in experiment.variants:
                    inputs = resolve_inputs(experiment.experiment_id, record, variant)
                    response = simulate_viewer(
                        inputs,
                        parameters,
                        seed=experiment.master_seed,
                        stage_uniforms=shared_draws,
                    )
                    accumulators[variant.variant_id].add(response)
            for variant in experiment.variants:
                metrics_by_variant[variant.variant_id].append(
                    accumulators[variant.variant_id].finish()
                )

        variant_results = tuple(
            VariantRunResult(
                variant_id=variant.variant_id,
                replicate_id=replicate_id,
                metrics=metrics_by_variant[variant.variant_id][replicate_id],
            )
            for variant in experiment.variants
            for replicate_id in range(experiment.replicate_count)
        )
        averaged = {
            variant_id: _mean_metrics(run_metrics)
            for variant_id, run_metrics in metrics_by_variant.items()
        }
        baseline = averaged[experiment.baseline_variant_id]
        for variant in experiment.variants:
            if variant.variant_id == experiment.baseline_variant_id:
                continue
            key = f"{segment_id}:{experiment.baseline_variant_id}->{variant.variant_id}"
            base_contrasts = metrics_contrasts(baseline, averaged[variant.variant_id])
            paired_contrasts = []
            for item in base_contrasts:
                mcse = None
                if item.metric.endswith("rate_sampled") and experiment.replicate_count > 1:
                    differences = [
                        getattr(metrics_by_variant[variant.variant_id][replicate], item.metric)
                        - getattr(metrics_by_variant[experiment.baseline_variant_id][replicate], item.metric)
                        for replicate in range(experiment.replicate_count)
                    ]
                    center = sum(differences) / len(differences)
                    variance = sum((value - center) ** 2 for value in differences) / (len(differences) - 1)
                    mcse = math.sqrt(variance / len(differences))
                paired_contrasts.append(
                    item.model_copy(update={"sampled_paired_difference_mcse": mcse})
                )
            contrast_results[key] = tuple(paired_contrasts)
        segment_results.append(
            SegmentRunResult(
                segment_id=segment_id,
                definition_version=segment.version if segment is not None else None,
                predicate=(
                    f"{segment.field} {segment.operator} {segment.value!r}"
                    + (" (complement)" if segment.negate else "")
                    if segment is not None else None
                ),
                selected_population_count=len(records),
                member_count=len(members),
                excluded_count=len(records) - len(members),
                empty=not members,
                small_segment=(
                    experiment.small_segment_threshold is not None
                    and len(members) < experiment.small_segment_threshold
                ),
                variants=variant_results,
            )
        )

    return ExperimentRunResult(
        experiment_id=experiment.experiment_id,
        experiment_version=experiment.version,
        engine_version="phase3-v1",
        python_version=sys.version.split()[0],
        pydantic_version=pydantic.__version__,
        parameter_set_id=parameters.parameter_set_id,
        parameter_model_version=parameters.model_version,
        parameter_provisional=parameters.provisional,
        parameter_hash=hashlib.sha256(
            json.dumps(parameters.model_dump(mode="json"), sort_keys=True, separators=(",", ":")).encode()
        ).hexdigest(),
        viewer_snapshot_id=experiment.viewer_snapshot.snapshot_id,
        viewer_snapshot_hash=experiment.viewer_snapshot.content_hash,
        viewer_snapshot_source_description=experiment.viewer_snapshot.source_description,
        viewer_snapshot_version=experiment.viewer_snapshot.snapshot_version,
        feature_mapping_version=experiment.viewer_snapshot.feature_mapping_version,
        small_segment_threshold=experiment.small_segment_threshold,
        variant_input_hashes={
            variant.variant_id: hashlib.sha256(
                json.dumps(variant.model_dump(mode="json"), sort_keys=True, separators=(",", ":")).encode()
            ).hexdigest()
            for variant in experiment.variants
        },
        variant_entity_ids={
            variant.variant_id: {
                "creator_id": variant.creator.creator_id,
                "content_id": variant.content.content_id,
                "product_id": variant.product.product_id,
            }
            for variant in experiment.variants
        },
        randomization_policy_version=experiment.randomization_policy_version,
        master_seed=experiment.master_seed,
        replicate_count=experiment.replicate_count,
        segments=tuple(segment_results),
        contrasts=contrast_results,
        sensitivity_parameter_set_ids=(parameters.parameter_set_id,),
        explanation=explain_experiment(experiment),
    )


