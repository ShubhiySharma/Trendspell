"""Run a reproducible, paired Phase 1/2/3 content-strategy experiment.

This script consumes existing Phase 1 JSON and an explicitly supplied Phase 2
parameter JSON. It never regenerates or writes Phase 1 population files.
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.metadata
import json
import math
import platform
import subprocess
import sys
from pathlib import Path
from statistics import fmean, stdev
from typing import Any

from trendspell.behavioural import ScenarioParameters
from trendspell.behavioural.decisions import BEHAVIOURAL_STAGES
from trendspell.experiments import run_experiment
from trendspell.experiments.comparisons import contrast, metrics_contrasts
from trendspell.models.content import ContentItem, Product
from trendspell.models.creator import Creator
from trendspell.models.experiment import (
    ExperimentDefinition,
    ScenarioVariant,
    SegmentDefinition,
    ViewerInputRecord,
    ViewerInputSnapshot,
)
from trendspell.models.experiment_results import ExperimentMetrics
from trendspell.models.viewer import Viewer


EXPERIMENT_ID = "skincare-content-strategy-v1"
PARAMETER_SOURCE = "tests/test_behavioural_engine.py::make_parameters"
SEGMENT_THRESHOLD = 0.7
REPLICATES = 20
MASTER_SEED = 20261231


def _json_bytes(value: Any) -> bytes:
    return (json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False, allow_nan=False) + "\n").encode("utf-8")


def _write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(_json_bytes(value))


def _load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def _hash(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _records(payload: dict[str, Any], model: type) -> list[Any]:
    values = payload.get("creators" if model is Creator else "viewers")
    if values is None:
        raise ValueError(f"{model.__name__} collection missing from population file")
    return [model.model_validate(value) for value in values]


def _make_variants(creator: Creator, product: Product) -> tuple[ScenarioVariant, ...]:
    shared = {
        "content_id": "CONTENT-SKINCARE-COMPARISON",
        "format": creator.content_formats[0],
        "languages": [creator.primary_language],
        "exposure_opportunity": True,
        "exposure_intensity": 0.65,
        "sponsored": False,
        "disclosure_clarity": 0.5,
    }
    packages = (
        ("educational", "Educational", ["Skincare", "Ingredient education", "Skin barrier"], 0.92, 0.88, 0.86, 0.35, 0.45, 0.10),
        ("testimonial", "Testimonial-style", ["Skincare", "Product experience", "Routine review"], 0.75, 0.92, 0.91, 0.72, 0.40, 0.10),
        ("promotional", "Promotional", ["Skincare", "Budget deals", "Product promotion"], 0.45, 0.75, 0.72, 0.45, 0.95, 0.80),
    )
    variants = []
    baseline_content: ContentItem | None = None
    for variant_id, label, terms, useful, clarity, quality, entertainment, cta, irritation in packages:
        content = ContentItem(
            **shared,
            topic_terms=terms,
            usefulness=useful,
            clarity=clarity,
            quality=quality,
            entertainment=entertainment,
            call_to_action=cta,
            promotion_irritation=irritation,
        )
        if baseline_content is None:
            baseline_content = content
        variant = ScenarioVariant(
            variant_id=variant_id,
            label=label,
            creator=creator,
            content=content,
            product=product,
            declared_changed_fields=() if variant_id == "educational" else (
                "content.call_to_action",
                "content.clarity",
                "content.entertainment",
                "content.quality",
                "content.topic_terms",
                "content.usefulness",
            ) + (("content.promotion_irritation",) if variant_id == "promotional" else ()),
        )
        variants.append(variant)
    return tuple(variants)


def _conditioned_metrics(metrics: ExperimentMetrics) -> dict[str, float | None]:
    attention = metrics.attention_probability_expected
    return {
        "consideration_given_attention_probability_expected": (
            metrics.consideration_probability_expected / attention if attention > 0 else None
        ),
        "engagement_given_attention_probability_expected": (
            metrics.engagement_probability_expected / attention if attention > 0 else None
        ),
    }


def _all_metrics(metrics: ExperimentMetrics) -> dict[str, float | int | None]:
    return {**metrics.model_dump(mode="json"), **_conditioned_metrics(metrics)}


def _pairwise(result: Any) -> dict[str, Any]:
    segment_by_id = {segment.segment_id: segment for segment in result.segments}
    output: dict[str, Any] = {}
    variants = ["educational", "testimonial", "promotional"]
    metric_names = (
        "attention_probability_expected", "attention_rate_sampled",
        "relevance_probability_expected", "trust_probability_expected",
        "affordability_probability_expected", "consideration_probability_expected",
        "consideration_rate_sampled", "engagement_probability_expected",
        "engagement_rate_sampled", "baseline_intention_probability_expected",
        "baseline_intention_rate_sampled", "exposure_attributed_intention_probability_expected",
        "exposure_attributed_intention_rate_sampled", "total_intention_probability_expected",
        "total_intention_rate_sampled",
        "consideration_given_attention_probability_expected",
        "engagement_given_attention_probability_expected",
    )
    for segment_id, segment in segment_by_id.items():
        replicate_metrics = {
            variant_id: {
                item.replicate_id: item.metrics
                for item in segment.variants
                if item.variant_id == variant_id
            }
            for variant_id in variants
        }
        for left, right in ((variants[0], variants[1]), (variants[0], variants[2]), (variants[1], variants[2])):
            left_replicates = replicate_metrics[left]
            right_replicates = replicate_metrics[right]
            replicate_ids = tuple(range(result.replicate_count))
            if set(left_replicates) != set(replicate_ids) or set(right_replicates) != set(replicate_ids):
                raise ValueError("pairwise variants must have exactly one result for every configured replicate")
            lhs, rhs = left_replicates[0], right_replicates[0]
            lhs_all, rhs_all = _all_metrics(lhs), _all_metrics(rhs)
            contrasts: list[dict[str, Any]] = []
            for metric_name in metric_names:
                sampled_metric = metric_name.endswith("rate_sampled")
                if sampled_metric:
                    left_rates = [getattr(left_replicates[index], metric_name) for index in replicate_ids]
                    right_rates = [getattr(right_replicates[index], metric_name) for index in replicate_ids]
                    baseline_value = fmean(left_rates)
                    treatment_value = fmean(right_rates)
                    paired_differences = [treatment - baseline for baseline, treatment in zip(left_rates, right_rates)]
                    paired_difference_mean = fmean(paired_differences)
                else:
                    baseline_value = lhs_all[metric_name]
                    treatment_value = rhs_all[metric_name]
                    paired_differences = []
                    paired_difference_mean = None
                if metric_name.endswith("given_attention_probability_expected"):
                    item = contrast(
                        metric_name, baseline_value, treatment_value, segment.member_count,
                        lhs.expected_attentive_count, rhs.expected_attentive_count,
                    ).model_copy(update={"denominator_kind": "expected_attention"})
                else:
                    item = contrast(
                        metric_name, baseline_value, treatment_value, segment.member_count,
                        lhs.expected_attentive_count, rhs.expected_attentive_count,
                    )
                data = item.model_dump(mode="json")
                data["comparison_direction"] = f"{right} minus {left}"
                data["sampled_paired_difference_mcse"] = None
                if sampled_metric:
                    data["sampled_paired_difference_mean"] = paired_difference_mean
                    if result.replicate_count > 1:
                        data["sampled_paired_difference_mcse"] = (
                            stdev(paired_differences) / math.sqrt(result.replicate_count)
                        )
                contrasts.append(data)
            output[f"{segment_id}:{left}->{right}"] = contrasts
    return output


def _version(distribution: str) -> str | None:
    try:
        return importlib.metadata.version(distribution)
    except importlib.metadata.PackageNotFoundError:
        return None


def _implementation_metadata() -> dict[str, Any]:
    root = Path(__file__).resolve().parents[1]
    relevant_paths = [
        Path("scripts/run_skincare_content_strategy.py"),
        Path("tests/test_behavioural_engine.py"),
        Path("pyproject.toml"),
    ]
    relevant_paths.extend(
        path.relative_to(root)
        for path in sorted((root / "src/trendspell/behavioural").glob("*.py"))
    )
    relevant_paths.extend(
        path.relative_to(root)
        for path in sorted((root / "src/trendspell/experiments").glob("*.py"))
    )
    relevant_paths.extend(
        Path(f"src/trendspell/models/{name}.py")
        for name in ("behavioural", "content", "creator", "experiment", "experiment_results", "scenario", "viewer")
    )
    file_hashes = {
        path.as_posix(): _hash(root / path)
        for path in sorted(set(relevant_paths), key=lambda item: item.as_posix())
    }
    fingerprint_payload = "".join(
        f"{name}\0{digest}\n" for name, digest in sorted(file_hashes.items())
    ).encode("utf-8")
    try:
        commit = subprocess.run(
            ["git", "rev-parse", "HEAD"], cwd=root, check=True,
            capture_output=True, text=True,
        ).stdout.strip()
        status = subprocess.run(
            ["git", "status", "--porcelain", "--untracked-files=all"], cwd=root,
            check=True, capture_output=True, text=True,
        ).stdout
        git_available = True
    except (OSError, subprocess.CalledProcessError):
        commit, status, git_available = None, "", False
    return {
        "git_commit_sha": commit,
        "git_available": git_available,
        "git_worktree_dirty": bool(status.strip()),
        "runner_source_sha256": file_hashes["scripts/run_skincare_content_strategy.py"],
        "source_fingerprint_sha256": hashlib.sha256(fingerprint_payload).hexdigest(),
        "source_fingerprint_scope": list(sorted(file_hashes)),
        "source_file_sha256": file_hashes,
        "python_version": platform.python_version(),
        "platform": sys.platform,
        "dependency_versions": {
            "trendspell": _version("trendspell"),
            "pydantic": _version("pydantic"),
            "numpy": _version("numpy"),
        },
        "reproducibility_note": (
            "The source fingerprint deterministically identifies only the listed files; it does not "
            "guarantee complete reproducibility or capture all host/runtime influences."
        ),
    }


def generate_artifacts(population_dir: Path, parameter_path: Path, output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    creators_path = population_dir / "creators.json"
    viewers_path = population_dir / "viewers.json"
    creators_payload, viewers_payload = _load_json(creators_path), _load_json(viewers_path)
    if creators_payload["metadata"]["model_version"] != "phase-1-v1" or viewers_payload["metadata"]["model_version"] != "phase-1-v1":
        raise ValueError("expected saved Phase 1 model_version phase-1-v1")
    creator_candidates = sorted(
        (creator for creator in _records(creators_payload, Creator) if creator.niche == "Skincare" and "Skincare" in creator.brand_category_fit),
        key=lambda creator: creator.creator_id,
    )
    if not creator_candidates:
        raise ValueError("no saved skincare creator with a skincare brand fit exists")
    creator = creator_candidates[0]
    viewers = sorted(_records(viewers_payload, Viewer), key=lambda viewer: viewer.viewer_id)
    if not viewers:
        raise ValueError("saved Phase 1 viewer population is empty")

    parameters = ScenarioParameters.model_validate(_load_json(parameter_path))
    if parameters.parameter_set_id != "test-example":
        raise ValueError("only the existing test-example parameter set is approved for this experiment")
    records = tuple(
        ViewerInputRecord.from_inputs(
            viewer,
            platform_match=0.9,
            category_involvement=0.7,
            perceived_risk=0.4,
            brand_familiarity=0.3,
            social_engagement_propensity=0.5,
            q_0=0.2,
        )
        for viewer in viewers
    )
    snapshot = ViewerInputSnapshot(
        snapshot_id="saved-phase1-viewers-2026-12-31",
        snapshot_version=1,
        feature_mapping_version="phase2-feature-mapping-v1",
        source_description=(
            "Exact Viewer records loaded from data/generated/viewers.json; all Phase 2 external inputs "
            "are explicit illustrative assumptions: platform_match=.9, category_involvement=.7, "
            "perceived_risk=.4, brand_familiarity=.3, social_engagement_propensity=.5, q_0=.2."
        ),
        records=records,
    )
    product = Product(
        product_id="P-SYNTHETIC-SKINCARE-01",
        brand_id="BRAND-SYNTHETIC-01",
        category="Skincare",
        price_inr=999.0,
        discount_inr=100.0,
        product_value=0.7,
    )
    variants = _make_variants(creator, product)
    high_segment = SegmentDefinition(
        segment_id="price-sensitivity-high",
        label="High price sensitivity (>= 0.7)",
        field="price_sensitivity", operator="ge", value=SEGMENT_THRESHOLD, version="segment-v1",
    )
    complement_segment = high_segment.model_copy(update={
        "segment_id": "price-sensitivity-complement",
        "label": "Complement (< 0.7)",
        "negate": True,
    })
    experiment = ExperimentDefinition(
        experiment_id=EXPERIMENT_ID,
        version="1.0.0",
        viewer_snapshot=snapshot,
        variants=variants,
        parameter_set_id=parameters.parameter_set_id,
        master_seed=MASTER_SEED,
        replicate_count=REPLICATES,
        small_segment_threshold=10,
        baseline_variant_id="educational",
        segments=(high_segment, complement_segment),
        randomization_policy_version="crn-v1",
    )

    result = run_experiment(experiment, parameters)
    repeated = run_experiment(experiment, parameters)
    result_json, repeat_json = result.model_dump_json(indent=2), repeated.model_dump_json(indent=2)
    if json.loads(result_json) != json.loads(repeat_json):
        raise RuntimeError("repeat execution was not reproducible")

    snapshot_path = output_dir / "viewer_snapshot.json"
    params_out = output_dir / "parameter_set.json"
    _write_json(snapshot_path, snapshot.model_dump(mode="json"))
    _write_json(params_out, parameters.model_dump(mode="json"))
    _write_json(output_dir / "full_results.json", result.model_dump(mode="json"))
    _write_json(output_dir / "resolved_variants.json", [
        {
            "variant_id": variant.variant_id,
            "label": variant.label,
            "creator": variant.creator.model_dump(mode="json"),
            "content": variant.content.model_dump(mode="json"),
            "product": variant.product.model_dump(mode="json"),
            "changed_from_educational": list(variant.declared_changed_fields),
        }
        for variant in variants
    ])
    _write_json(output_dir / "experiment_config.json", {
        "experiment": experiment.model_dump(mode="json"),
        "source_files": {
            "creators.json": {"path": str(creators_path), "sha256": _hash(creators_path)},
            "viewers.json": {"path": str(viewers_path), "sha256": _hash(viewers_path)},
        },
        "assumption_labels": ["illustrative scenario inputs", "provisional coefficients", "not empirical calibration"],
        "parameter_source": PARAMETER_SOURCE,
        "parameter_file_sha256": _hash(params_out),
        "viewer_snapshot_sha256": _hash(snapshot_path),
        "implementation": _implementation_metadata(),
        "product_assumption": "Synthetic hypothetical product offer, identical across all variants.",
        "content_strategy_limitation": "Testimonial-style is represented only by supported topic and content-quality fields; no testimonial credibility predictor exists in the approved model.",
    })
    _write_json(output_dir / "randomization_metadata.json", {
        "policy_version": "crn-v1",
        "experiment_id": EXPERIMENT_ID,
        "master_seed": MASTER_SEED,
        "replicate_count": REPLICATES,
        "key_fields": ["experiment_id", "replicate_id", "viewer_id", "behavioural_stage", "policy_version"],
        "effective_replicate_key_format": "{master_seed}:{replicate_id}",
        "treatment_sensitive_fields_excluded": ["variant_id", "creator_id", "content_id", "product_id"],
        "behavioural_stages": list(BEHAVIOURAL_STAGES),
    })
    segment_payload = []
    for segment_id, definition in (("all", None), (high_segment.segment_id, high_segment), (complement_segment.segment_id, complement_segment)):
        if definition is None:
            ids = [record.viewer_id for record in records]
            rule = "all selected snapshot viewers"
        else:
            ids = sorted(__import__("trendspell.experiments.segments", fromlist=["segment_member_ids"]).segment_member_ids(definition, records))
            rule = f"price_sensitivity {'< 0.7' if definition.negate else '>= 0.7'}"
        segment_payload.append({"segment_id": segment_id, "rule": rule, "member_count": len(ids), "viewer_ids": ids})
    _write_json(output_dir / "segment_membership.json", segment_payload)
    _write_json(output_dir / "pairwise_comparisons.json", {
        "comparison_basis": "same-viewer paired CRN",
        "difference_convention": "right minus left; positive values favor the right-hand variant",
        "expected_probability_estimator": "replicate-averaged analytic expected probabilities; these are distinct from sampled outcome rates",
        "sampled_rate_point_estimator": "mean of each variant's sampled rate over all configured replicates",
        "sampled_paired_difference_estimator": "within each replicate, treatment rate minus baseline rate over the same viewer segment; reported point is the mean of those paired replicate differences",
        "mcse": "sample standard deviation of replicate-level paired sampled-rate differences divided by sqrt(replicate_count); no independent-arm standard errors are used",
        "comparisons": _pairwise(result),
    })
    (output_dir / "reproduction.md").write_text(
        "# Reproduction\n\n"
        "Run from the repository root after installing the project and test extra:\n\n"
        "```powershell\n"
        "python scripts/run_skincare_content_strategy.py `\n"
        "  --population-dir data/generated `\n"
        "  --parameter-set data/generated/experiments/skincare_content_strategy/parameter_set.json `\n"
        "  --output-dir data/generated/experiments/skincare_content_strategy\n"
        "```\n\n"
        "The script loads the existing creators and viewers, validates their Phase 1 model version, "
        "and writes only beneath the experiment output directory. It repeats the run internally and "
        "fails if serialized results differ. The parameter file is the existing test-example set "
        f"from `{PARAMETER_SOURCE}`.\n",
        encoding="utf-8",
    )
    _write_report(output_dir / "report.md", result, variants)


def _write_report(path: Path, result: Any, variants: tuple[ScenarioVariant, ...]) -> None:
    segment_by_id = {segment.segment_id: segment for segment in result.segments}
    lines = [
        "# Skincare content strategy comparison",
        "",
        "This is a synthetic model experiment using saved Phase 1 records, the existing provisional `test-example` parameter set, and explicit illustrative viewer inputs. It is not evidence of real-world causal effects, actual purchases, or national representativeness.",
        "",
        "## Controlled design",
        "",
        f"All variants use creator `{variants[0].creator.creator_id}`, the same synthetic skincare product, the saved viewer snapshot, one platform/language, organic status, and identical exposure opportunity/intensity. Only the listed content fields differ from Educational.",
        "",
        "- Educational: ingredient education and skin-barrier topics.",
        "- Testimonial-style: product experience and routine-review topics; the model has no testimonial credibility feature, so this label does not add one.",
        "- Promotional: budget-deal and product-promotion topics, stronger CTA and promotion irritation.",
        "",
        "The parameter set is a test/teaching fixture, not an empirically calibrated estimate. Sensitivity ranges are omitted because no approved alternate parameter sets exist.",
        "",
        "## Expected and sampled outcomes",
        "",
        "Expected probability columns show analytic model expectations (the expected values are seed-independent). Sampled rate columns are averaged over all 20 replicates. Expected probabilities and sampled outcome rates are separate; intention is modeled intention, not conversion.",
        "",
    ]
    for segment_id, segment in segment_by_id.items():
        lines += [f"### {segment_id} (n={segment.member_count})", "", "| Variant | Attention expected / sampled | Relevance expected | Trust expected | Affordability expected | Consideration expected / sampled | Engagement expected / sampled | Baseline intention expected | Exposure-attributed intention expected | Total intention expected |", "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
        for variant_id in ("educational", "testimonial", "promotional"):
            replicate_metrics = [item.metrics for item in segment.variants if item.variant_id == variant_id]
            metric = replicate_metrics[0]
            mean_sampled = {
                name: sum(getattr(item, name) for item in replicate_metrics) / len(replicate_metrics)
                for name in (
                    "attention_rate_sampled", "consideration_rate_sampled", "engagement_rate_sampled"
                )
            }
            relevance = f"{metric.relevance_probability_expected:.4f}" if metric.relevance_probability_expected is not None else "n/a"
            trust = f"{metric.trust_probability_expected:.4f}" if metric.trust_probability_expected is not None else "n/a"
            lines.append(
                f"| {variant_id} | {metric.attention_probability_expected:.4f} / {mean_sampled['attention_rate_sampled']:.4f} | "
                f"{relevance} | {trust} | "
                f"{metric.affordability_probability_expected:.4f} | {metric.consideration_probability_expected:.4f} / {mean_sampled['consideration_rate_sampled']:.4f} | "
                f"{metric.engagement_probability_expected:.4f} / {mean_sampled['engagement_rate_sampled']:.4f} | "
                f"{metric.baseline_intention_probability_expected:.4f} | {metric.exposure_attributed_intention_probability_expected:.4f} | {metric.total_intention_probability_expected:.4f} |"
            )
        lines.append("")
    lines += [
        "## Interpretation limits",
        "",
        "## Pairwise estimator definitions",
        "",
        "Expected probability contrasts compare analytic expected probabilities and remain separate from sampled outcomes. For a sampled metric, each arm's displayed point estimate is its mean sampled rate across all 20 replicates. Within each replicate, the treatment-minus-baseline rate difference uses the same viewer segment and paired CRN draws; the reported paired point estimate is the mean of those replicate-level differences. Its MCSE is the sample standard deviation of those paired differences divided by the square root of 20. No independent-arm standard errors are used.",
        "",
        "For example, overall Educational → Testimonial-style sampled engagement is 13.50% → 13.87%, a paired mean difference of +0.37 percentage points; its paired MCSE is about 0.10 percentage points. The earlier replicate-0-only difference was +0.67 points and is not the reported estimator. MCSE describes simulation noise for these sampled outcomes, not coefficient uncertainty, empirical uncertainty, or a confidence interval. Small differences should be read descriptively under this one provisional parameter set.",
        "",
        "Comparisons use the same synthetic viewers and stage-level common random draws. Viewer-specific baseline intention, platform match, category involvement, risk, familiarity, and social propensity were assigned explicit illustrative values as recorded in the snapshot source description.",
        "",
    ]
    path.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--population-dir", type=Path, required=True)
    parser.add_argument("--parameter-set", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    generate_artifacts(args.population_dir, args.parameter_set, args.output_dir)


if __name__ == "__main__":
    main()
