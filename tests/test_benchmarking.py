import json
from pathlib import Path

import pytest

from trendspell.benchmarking.comparison import (
    PHASE1_VIEWER_POPULATION_ID,
    compare_population_artifact,
    load_benchmark_definition,
    load_population_artifact,
)
from trendspell.benchmarking.models import BenchmarkDefinition
from trendspell.benchmarking.registry import load_registry
from trendspell.population.viewer_generator import generate_viewers


ROOT = Path(__file__).resolve().parents[1]
REGISTRY_PATH = ROOT / "research" / "data_registry.json"
FIXTURE_PATH = ROOT / "examples" / "population_benchmark_test_fixture.json"
POPULATION_PATH = ROOT / "data" / "generated" / "viewers.json"


def _benchmark_payload(**dimension_overrides):
    payload = {
        "schema_version": "1.0",
        "benchmark_id": "unit-test-benchmark",
        "source_id": "synthetic_test_fixture",
        "dataset_year": "test fixture",
        "geographic_scope": "not applicable",
        "population_definition_id": PHASE1_VIEWER_POPULATION_ID,
        "population_definition": "Synthetic software test population; not real survey data.",
        "evidence_class": "synthetic_test_fixture",
        "dimensions": [
            {
                "dimension_id": "age_groups",
                "label": "Age groups",
                "population_field": "age",
                "source_variable": "age_fixture",
                "value_mapping": {"18": "young", "19": "young", "20": "older", "21": "older"},
                "reference_denominator": {"label": "known fixture rows", "value": 4, "unit": "fixture persons"},
                "reference_counts": {"young": 1, "older": 3},
                "reference_missing_count": 0,
                "missing_data_treatment": "exclude",
                "missing_category": None,
                "transformation": "Map exact fixture ages into two categories.",
                "assumptions": ["synthetic fixture only"]
            }
        ]
    }
    for key, value in dimension_overrides.items():
        payload[key] = value
    return payload


def _four_viewers():
    viewers = generate_viewers(4, seed=18)
    ages = (18, 18, 20, 21)
    return [viewer.model_copy(update={"age": age}) for viewer, age in zip(viewers, ages)]


def _compare(viewers, payload=None):
    benchmark = BenchmarkDefinition.model_validate(payload or _benchmark_payload())
    return compare_population_artifact(
        viewers,
        {"model_version": "phase-1-v1", "random_seed": 18},
        benchmark,
        load_registry(REGISTRY_PATH),
    )


def test_valid_registry_benchmark_and_existing_phase1_artifact_compatibility():
    viewers, metadata = load_population_artifact(POPULATION_PATH)
    benchmark = load_benchmark_definition(FIXTURE_PATH)
    report = compare_population_artifact(
        viewers, metadata, benchmark, load_registry(REGISTRY_PATH)
    )

    assert len(viewers) == metadata["viewer_count"] == 150
    assert report["status"] == "complete"
    assert all(row["status"] == "supported" for row in report["comparisons"])
    assert report["benchmark"]["evidence_class"] == "synthetic_test_fixture"
    assert report["synthetic_population"]["artifact_random_seed"] == metadata["random_seed"]


def test_invalid_benchmark_schema_rejects_counts_not_equal_to_denominator():
    payload = _benchmark_payload()
    payload["dimensions"][0]["reference_denominator"]["value"] = 5
    with pytest.raises(ValueError, match="reference category counts must sum"):
        BenchmarkDefinition.model_validate(payload)


def test_missing_categories_are_reported_in_both_directions():
    viewers = _four_viewers()
    payload = _benchmark_payload()
    payload["dimensions"][0]["reference_counts"] = {"young": 1, "older": 2, "not-observed": 1}
    payload["dimensions"][0]["reference_denominator"]["value"] = 4
    payload["dimensions"][0]["value_mapping"]["21"] = "synthetic-only"
    result = _compare(viewers, payload)["comparisons"][0]

    assert result["category_coverage"]["missing_in_synthetic"] == ["not-observed"]
    assert result["category_coverage"]["missing_in_reference"] == ["synthetic-only"]
    assert "not-observed" in {row["category"] for row in result["categories"]}


def test_incompatible_population_definition_is_unsupported():
    payload = _benchmark_payload()
    payload["population_definition_id"] = "india_residents_all_ages"
    report = _compare(_four_viewers(), payload)

    assert report["comparisons"][0]["status"] == "unsupported"
    assert "does not match" in report["comparisons"][0]["reason"]
    assert report["comparisons"][0]["reference_denominator"]["value"] == 4


def test_percentage_point_and_relative_difference_calculations():
    result = _compare(_four_viewers())["comparisons"][0]
    young = next(row for row in result["categories"] if row["category"] == "young")
    older = next(row for row in result["categories"] if row["category"] == "older")

    assert young["synthetic_percent"] == 50
    assert young["reference_percent"] == 25
    assert young["difference_percentage_points"] == 25
    assert young["absolute_difference_percentage_points"] == 25
    assert young["relative_difference_percent"] == 100
    assert older["difference_percentage_points"] == -25
    assert older["relative_difference_percent"] == pytest.approx(-100 / 3)


def test_unmapped_synthetic_values_are_excluded_and_reported():
    payload = _benchmark_payload()
    viewers = _four_viewers()
    result = _compare(viewers, payload)["comparisons"][0]

    assert result["denominators"]["synthetic"]["value"] == 4
    assert result["denominators"]["synthetic"]["excluded_missing_count"] == 0

    payload["dimensions"][0]["value_mapping"].pop("21")
    excluded = _compare(viewers, payload)["comparisons"][0]
    assert excluded["denominators"]["synthetic"]["value"] == 3
    assert excluded["denominators"]["synthetic"]["excluded_missing_count"] == 1


def test_zero_reference_share_has_no_relative_difference():
    payload = _benchmark_payload()
    payload["dimensions"][0]["reference_counts"] = {"young": 0, "older": 4}
    payload["dimensions"][0]["reference_denominator"]["value"] = 4
    result = _compare(_four_viewers(), payload)["comparisons"][0]
    young = next(row for row in result["categories"] if row["category"] == "young")

    assert young["relative_difference_percent"] is None
    assert young["relative_difference_status"] == "not_defined_reference_share_is_zero"


def test_phase1_missing_field_is_reported_as_unsupported():
    payload = _benchmark_payload()
    payload["dimensions"][0]["population_field"] = "gender"
    result = _compare(_four_viewers(), payload)["comparisons"][0]

    assert result["status"] == "unsupported"
    assert "has no field 'gender'" in result["reason"]


def test_report_is_deterministic_and_preserves_provenance():
    viewers = _four_viewers()
    first = _compare(viewers)
    second = _compare(viewers)
    row = first["comparisons"][0]

    assert first == second
    assert row["provenance"]["source_variable"] == "age_fixture"
    assert row["provenance"]["transformation"] == "Map exact fixture ages into two categories."
    assert row["provenance"]["assumptions"] == ["synthetic fixture only"]


def test_included_missing_category_is_counted_in_both_denominators():
    payload = _benchmark_payload()
    dimension = payload["dimensions"][0]
    dimension["missing_data_treatment"] = "include_category"
    dimension["missing_category"] = "Missing"
    dimension["reference_counts"]["Missing"] = 1
    dimension["reference_denominator"]["value"] = 5
    dimension["value_mapping"].pop("21")
    result = _compare(_four_viewers(), payload)["comparisons"][0]

    assert result["denominators"]["synthetic"]["value"] == 4
    missing = next(row for row in result["categories"] if row["category"] == "Missing")
    assert missing["synthetic_count"] == 1
    assert missing["reference_count"] == 1


def test_benchmark_fixture_is_valid_json_and_has_explicit_synthetic_label():
    payload = json.loads(FIXTURE_PATH.read_text(encoding="utf-8"))
    benchmark = BenchmarkDefinition.model_validate(payload)

    assert benchmark.evidence_class == "synthetic_test_fixture"
    assert benchmark.source_id == "synthetic_test_fixture"
