from __future__ import annotations

import json
import math
import runpy
from pathlib import Path
from statistics import fmean, stdev

import pytest

from scripts.run_skincare_content_strategy import generate_artifacts
from trendspell.behavioural.decisions import BEHAVIOURAL_STAGES


ROOT = Path(__file__).resolve().parents[1]
POPULATION = ROOT / "data" / "generated"


def _parameter_file(path: Path) -> None:
    namespace = runpy.run_path(str(ROOT / "tests" / "test_behavioural_engine.py"))
    parameters = namespace["make_parameters"]()
    path.write_text(parameters.model_dump_json(indent=2), encoding="utf-8")


def test_skincare_experiment_reproducible_and_paired(tmp_path: Path) -> None:
    parameter_path = tmp_path / "parameter_set.json"
    _parameter_file(parameter_path)
    first, second = tmp_path / "first", tmp_path / "second"
    generate_artifacts(POPULATION, parameter_path, first)
    generate_artifacts(POPULATION, parameter_path, second)

    first_files = {p.name: p.read_bytes() for p in first.iterdir()}
    second_files = {p.name: p.read_bytes() for p in second.iterdir()}
    assert first_files == second_files
    results = json.loads(first_files["full_results.json"])
    assert results["randomization_policy_version"] == "crn-v1"
    assert results["replicate_count"] == 20
    assert {key.split(":", 1)[1] for key in results["contrasts"]} == {
        "educational->testimonial", "educational->promotional"
    }

    segments = {item["segment_id"]: item for item in json.loads(first_files["segment_membership.json"])}
    assert segments["all"]["member_count"] == 150
    high = set(segments["price-sensitivity-high"]["viewer_ids"])
    complement = set(segments["price-sensitivity-complement"]["viewer_ids"])
    assert len(high) == 46
    assert len(complement) == 104
    assert not high & complement
    assert high | complement == set(segments["all"]["viewer_ids"])

    variants = json.loads(first_files["resolved_variants.json"])
    assert len({json.dumps(item["creator"], sort_keys=True) for item in variants}) == 1
    assert len({json.dumps(item["product"], sort_keys=True) for item in variants}) == 1
    assert len({item["content"]["content_id"] for item in variants}) == 1
    assert variants[0]["changed_from_educational"] == []
    assert set(variants[1]["changed_from_educational"]) == {
        "content.call_to_action", "content.clarity", "content.entertainment",
        "content.quality", "content.topic_terms", "content.usefulness",
    }
    assert set(variants[2]["changed_from_educational"]) == {
        "content.call_to_action", "content.clarity", "content.entertainment",
        "content.promotion_irritation", "content.quality", "content.topic_terms",
        "content.usefulness",
    }

    for segment in results["segments"]:
        for variant in segment["variants"]:
            metric = variant["metrics"]
            assert metric["viewer_count"] == segment["member_count"]
            for name, value in metric.items():
                if name.endswith("probability_expected") or name.endswith("rate_sampled"):
                    assert value is None or 0.0 <= value <= 1.0

    comparison = json.loads(first_files["pairwise_comparisons.json"])["comparisons"]
    comparison_document = json.loads(first_files["pairwise_comparisons.json"])
    assert {key.split(":", 1)[1] for key in comparison} == {
        "educational->testimonial", "educational->promotional", "testimonial->promotional"
    }
    assert len(comparison) == 9
    assert all(len(metrics) == 17 for metrics in comparison.values())
    assert all(metric["denominator_viewer_count"] >= 0 for metrics in comparison.values() for metric in metrics)
    assert all(
        metric["sampled_paired_difference_mcse"] is not None
        for metrics in comparison.values()
        for metric in metrics
        if metric["metric"].endswith("rate_sampled")
    )

    # The point estimate, arm values, and MCSE must all use the same replicate
    # aggregation. Replicate rows already contain per-replicate segment rates;
    # subtracting those rates is algebraically the same as averaging same-viewer
    # treatment-minus-baseline binary outcomes within that replicate.
    metric_names = {
        "attention_probability_expected", "relevance_probability_expected",
        "trust_probability_expected", "affordability_probability_expected",
        "consideration_probability_expected", "engagement_probability_expected",
        "baseline_intention_probability_expected",
        "exposure_attributed_intention_probability_expected",
        "total_intention_probability_expected",
        "consideration_given_attention_probability_expected",
        "engagement_given_attention_probability_expected",
        "attention_rate_sampled", "consideration_rate_sampled",
        "engagement_rate_sampled", "baseline_intention_rate_sampled",
        "exposure_attributed_intention_rate_sampled", "total_intention_rate_sampled",
    }
    assert all({metric["metric"] for metric in metrics} == metric_names for metrics in comparison.values())
    observed_non_rep0_estimate = False
    for segment in results["segments"]:
        segment_id = segment["segment_id"]
        variants = {
            variant_id: {
                row["replicate_id"]: row["metrics"]
                for row in segment["variants"]
                if row["variant_id"] == variant_id
            }
            for variant_id in ("educational", "testimonial", "promotional")
        }
        for left, right in (("educational", "testimonial"), ("educational", "promotional"), ("testimonial", "promotional")):
            rows = {metric["metric"]: metric for metric in comparison[f"{segment_id}:{left}->{right}"]}
            for metric_name, row in rows.items():
                if metric_name.endswith("rate_sampled"):
                    baseline_rates = [variants[left][rep][metric_name] for rep in range(20)]
                    treatment_rates = [variants[right][rep][metric_name] for rep in range(20)]
                    paired_differences = [t - b for b, t in zip(baseline_rates, treatment_rates)]
                    baseline_mean = fmean(baseline_rates)
                    treatment_mean = fmean(treatment_rates)
                    difference_mean = fmean(paired_differences)
                    expected_mcse = stdev(paired_differences) / math.sqrt(20)
                    assert row["baseline"] == pytest.approx(baseline_mean, abs=1e-14)
                    assert row["treatment"] == pytest.approx(treatment_mean, abs=1e-14)
                    assert row["absolute_difference"] == pytest.approx(difference_mean, abs=1e-14)
                    assert row["sampled_paired_difference_mean"] == pytest.approx(difference_mean, abs=1e-14)
                    assert row["treatment"] - row["baseline"] == pytest.approx(difference_mean, abs=1e-14)
                    assert row["percentage_point_difference"] == pytest.approx(100 * difference_mean, abs=1e-12)
                    assert row["sampled_paired_difference_mcse"] == pytest.approx(expected_mcse, abs=1e-14)
                    if not math.isclose(paired_differences[0], difference_mean, abs_tol=1e-12):
                        observed_non_rep0_estimate = True
                else:
                    # Expected probability contrasts remain the difference of
                    # the analytic metrics, not sampled outcome rates.
                    left_metrics = [variants[left][rep] for rep in range(20)]
                    right_metrics = [variants[right][rep] for rep in range(20)]
                    if metric_name.endswith("given_attention_probability_expected"):
                        raw_name = (
                            "consideration_probability_expected"
                            if metric_name.startswith("consideration")
                            else "engagement_probability_expected"
                        )
                        left_value = fmean(m[raw_name] for m in left_metrics) / fmean(
                            m["attention_probability_expected"] for m in left_metrics
                        )
                        right_value = fmean(m[raw_name] for m in right_metrics) / fmean(
                            m["attention_probability_expected"] for m in right_metrics
                        )
                    else:
                        left_value = fmean(m[metric_name] for m in left_metrics)
                        right_value = fmean(m[metric_name] for m in right_metrics)
                    assert row["baseline"] == pytest.approx(left_value, abs=1e-14)
                    assert row["treatment"] == pytest.approx(right_value, abs=1e-14)
                    assert row["absolute_difference"] == pytest.approx(right_value - left_value, abs=1e-14)
                    assert row["sampled_paired_difference_mcse"] is None
    assert observed_non_rep0_estimate

    # A fixed expected contrast guards that the reporting-only correction did
    # not change the existing expected probability estimand.
    expected_trust = comparison["all:educational->testimonial"]
    expected_trust = next(item for item in expected_trust if item["metric"] == "trust_probability_expected")
    assert expected_trust["absolute_difference"] == pytest.approx(0.0026367876240067645, abs=1e-14)

    randomization = json.loads(first_files["randomization_metadata.json"])
    assert randomization["behavioural_stages"] == list(BEHAVIOURAL_STAGES)
    assert randomization["behavioural_stages"] == [
        "attention", "consideration", "engagement", "baseline-intention", "attributed-intention"
    ]
    assert comparison_document["sampled_rate_point_estimator"].find("all configured replicates") >= 0
    assert comparison_document["sampled_paired_difference_estimator"].find("same viewer segment") >= 0

    config = json.loads(first_files["experiment_config.json"])
    implementation = config["implementation"]
    assert len(implementation["runner_source_sha256"]) == 64
    assert len(implementation["source_fingerprint_sha256"]) == 64
    assert implementation["source_file_sha256"]["scripts/run_skincare_content_strategy.py"] == implementation["runner_source_sha256"]
    assert "does not guarantee complete reproducibility" in implementation["reproducibility_note"]
    assert implementation["dependency_versions"]["pydantic"]

    report = first_files["report.md"].decode("utf-8")
    assert "mean of those replicate-level differences" in report
    assert "paired MCSE" in report


def test_experiment_does_not_modify_phase1_population_files(tmp_path: Path) -> None:
    parameter_path = tmp_path / "parameter_set.json"
    _parameter_file(parameter_path)
    before = {name: (POPULATION / name).read_bytes() for name in ("creators.json", "viewers.json")}
    generate_artifacts(POPULATION, parameter_path, tmp_path / "outputs")
    assert before == {name: (POPULATION / name).read_bytes() for name in before}
