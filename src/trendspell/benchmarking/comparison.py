import json
from collections import Counter
from pathlib import Path
from typing import Any

from pydantic import ValidationError

from ..models.viewer import Viewer
from .models import BenchmarkDefinition, DataRegistry


PHASE1_VIEWER_POPULATION_ID = "trendspell.phase1.synthetic_viewers.age_18_25.v1"
_MISSING = object()


def load_population_artifact(path: str | Path) -> tuple[list[Viewer], dict[str, Any]]:
    """Read the existing exported viewers.json envelope without modifying it."""
    try:
        with Path(path).open(encoding="utf-8") as handle:
            payload = json.load(handle)
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"could not read population artifact {path}: {exc}") from exc

    if not isinstance(payload, dict) or not isinstance(payload.get("viewers"), list):
        raise ValueError("population artifact must be a viewers.json object with a viewers list")
    metadata = payload.get("metadata", {})
    if not isinstance(metadata, dict):
        raise ValueError("population artifact metadata must be an object")
    try:
        viewers = [Viewer.model_validate(record) for record in payload["viewers"]]
    except ValidationError as exc:
        raise ValueError(f"invalid viewer record in population artifact: {exc}") from exc
    return viewers, metadata


def load_benchmark_definition(path: str | Path) -> BenchmarkDefinition:
    try:
        with Path(path).open(encoding="utf-8") as handle:
            payload = json.load(handle)
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"could not read benchmark definition {path}: {exc}") from exc
    try:
        return BenchmarkDefinition.model_validate(payload)
    except ValidationError as exc:
        raise ValueError(f"invalid benchmark definition {path}: {exc}") from exc


def compare_population_artifact(
    viewers: list[Viewer],
    population_metadata: dict[str, Any],
    benchmark: BenchmarkDefinition,
    registry: DataRegistry,
) -> dict[str, Any]:
    """Compare mapped viewer distributions to declared aggregate category counts."""
    source = registry.get(benchmark.source_id)
    if not viewers:
        raise ValueError("cannot benchmark an empty synthetic viewer population")

    target_matches = benchmark.population_definition_id == PHASE1_VIEWER_POPULATION_ID
    comparisons: list[dict[str, Any]] = []
    for dimension in benchmark.dimensions:
        field_exists = dimension.population_field in Viewer.model_fields
        if not target_matches:
            comparisons.append(
                _unsupported(
                    dimension,
                    "reference population definition does not match the declared Phase 1 viewer benchmark target",
                    benchmark_denominator=dimension.reference_denominator.model_dump(),
                )
            )
            continue
        if not field_exists:
            comparisons.append(
                _unsupported(
                    dimension,
                    f"Phase 1 Viewer has no field {dimension.population_field!r}",
                    benchmark_denominator=dimension.reference_denominator.model_dump(),
                )
            )
            continue

        synthetic_counts: Counter[str] = Counter()
        missing_synthetic = 0
        for viewer in viewers:
            raw_value = getattr(viewer, dimension.population_field, _MISSING)
            mapped = dimension.value_mapping.get(str(raw_value)) if raw_value is not _MISSING else None
            if mapped is None:
                if dimension.missing_data_treatment == "include_category":
                    mapped = dimension.missing_category
                else:
                    missing_synthetic += 1
                    continue
            synthetic_counts[mapped] += 1

        synthetic_denominator = sum(synthetic_counts.values())
        if synthetic_denominator == 0:
            comparisons.append(
                _unsupported(
                    dimension,
                    "no synthetic rows remain after missing-data treatment",
                    benchmark_denominator=dimension.reference_denominator.model_dump(),
                )
            )
            continue

        categories = sorted(set(synthetic_counts) | set(dimension.reference_counts))
        category_rows = []
        missing_in_synthetic = []
        missing_in_reference = []
        for category in categories:
            synthetic_count = synthetic_counts.get(category, 0)
            reference_count = dimension.reference_counts.get(category, 0.0)
            if category not in synthetic_counts:
                missing_in_synthetic.append(category)
            if category not in dimension.reference_counts:
                missing_in_reference.append(category)
            synthetic_percent = synthetic_count / synthetic_denominator * 100.0
            reference_percent = reference_count / dimension.reference_denominator.value * 100.0
            signed_pp = synthetic_percent - reference_percent
            relative_percent = (
                signed_pp / reference_percent * 100.0
                if reference_percent > 0
                else None
            )
            category_rows.append(
                {
                    "category": category,
                    "synthetic_count": synthetic_count,
                    "synthetic_denominator": synthetic_denominator,
                    "synthetic_percent": synthetic_percent,
                    "reference_count": reference_count,
                    "reference_denominator": dimension.reference_denominator.value,
                    "reference_percent": reference_percent,
                    "difference_percentage_points": signed_pp,
                    "absolute_difference_percentage_points": abs(signed_pp),
                    "relative_difference_percent": relative_percent,
                    "relative_difference_status": (
                        "defined" if relative_percent is not None else "not_defined_reference_share_is_zero"
                    ),
                }
            )

        comparisons.append(
            {
                "dimension_id": dimension.dimension_id,
                "label": dimension.label,
                "status": "supported",
                "population_field": dimension.population_field,
                "denominators": {
                    "synthetic": {
                        "value": synthetic_denominator,
                        "unit": "synthetic viewer records",
                        "excluded_missing_count": missing_synthetic,
                    },
                    "reference": dimension.reference_denominator.model_dump(),
                    "reference_excluded_missing_count": dimension.reference_missing_count,
                },
                "categories": category_rows,
                "category_coverage": {
                    "missing_in_synthetic": missing_in_synthetic,
                    "missing_in_reference": missing_in_reference,
                },
                "provenance": {
                    "source_variable": dimension.source_variable,
                    "variable_mapping": dimension.value_mapping,
                    "transformation": dimension.transformation,
                    "missing_data_treatment": dimension.missing_data_treatment,
                    "assumptions": dimension.assumptions,
                },
            }
        )

    return {
        "schema_version": "1.0",
        "report_type": "synthetic_population_benchmark_comparison",
        "status": "complete_with_unsupported_comparisons" if any(
            row["status"] == "unsupported" for row in comparisons
        ) else "complete",
        "benchmark": {
            "benchmark_id": benchmark.benchmark_id,
            "source_id": benchmark.source_id,
            "source_name": source.dataset_name,
            "source_verification_status": source.verification.status,
            "dataset_year": benchmark.dataset_year,
            "geographic_scope": benchmark.geographic_scope,
            "population_definition_id": benchmark.population_definition_id,
            "population_definition": benchmark.population_definition,
            "evidence_class": benchmark.evidence_class,
        },
        "synthetic_population": {
            "population_definition_id": PHASE1_VIEWER_POPULATION_ID,
            "population_definition": "Trendspell Phase 1 synthetic Viewer records, age 18–25; not a national probability sample.",
            "artifact_model_version": population_metadata.get("model_version"),
            "artifact_random_seed": population_metadata.get("random_seed"),
            "viewer_count": len(viewers),
        },
        "comparisons": comparisons,
        "interpretation": "Descriptive distribution comparison only; no automatic recalibration or representativeness claim.",
    }


def _unsupported(
    dimension,
    reason: str,
    benchmark_denominator: dict[str, Any],
) -> dict[str, Any]:
    return {
        "dimension_id": dimension.dimension_id,
        "label": dimension.label,
        "status": "unsupported",
        "reason": reason,
        "reference_denominator": benchmark_denominator,
        "provenance": {
            "source_variable": dimension.source_variable,
            "variable_mapping": dimension.value_mapping,
            "transformation": dimension.transformation,
            "missing_data_treatment": dimension.missing_data_treatment,
            "assumptions": dimension.assumptions,
        },
    }
