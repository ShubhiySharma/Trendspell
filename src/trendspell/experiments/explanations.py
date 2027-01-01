"""Deterministic, non-LLM comparison explanation text."""

from ..models.experiment import ExperimentDefinition
from .definitions import actual_changed_fields


def _field_value(variant, path: str):
    current = variant
    for part in path.split("."):
        current = getattr(current, part)
    return current


def _all_entity_paths(variant) -> set[str]:
    paths = set()
    for name in ("creator", "content", "product"):
        for field_name in type(getattr(variant, name)).model_fields:
            paths.add(f"{name}.{field_name}")
    paths.update(("exposure_platform", "platform_match_by_viewer", "q_0_by_viewer"))
    return paths


def explain_experiment(experiment: ExperimentDefinition) -> str:
    baseline = next(v for v in experiment.variants if v.variant_id == experiment.baseline_variant_id)
    changes = []
    for variant in experiment.variants:
        if variant.variant_id == baseline.variant_id:
            continue
        changed = actual_changed_fields(baseline, variant)
        changed_text = "; ".join(
            f"{path}={_field_value(baseline, path)!r} -> {_field_value(variant, path)!r}"
            for path in changed
        ) or "none"
        changes.append(
            f"{baseline.variant_id} to {variant.variant_id}: changed inputs {changed_text}."
        )
        held = sorted(_all_entity_paths(baseline) - set(changed))
        changes.append(f"Held constant fields: {', '.join(held)}.")
    return (
        f"Compared {len(experiment.variants)} variants using {len(experiment.viewer_snapshot.records)} "
        f"frozen viewer inputs (snapshot {experiment.viewer_snapshot.snapshot_id}, "
        f"hash {experiment.viewer_snapshot.content_hash}). "
        + " ".join(changes)
        + f" Parameter set {experiment.parameter_set_id}; {experiment.replicate_count} "
        f"replicate(s), stage-keyed CRN policy {experiment.randomization_policy_version}. "
        "Phase 2 features and probabilities are recalculated from each variant's effective inputs. "
        "Sampled paired-rate Monte Carlo standard errors, when reported, are conditional on this "
        "synthetic snapshot and parameter set; they are not real-world confidence intervals. "
        "These are synthetic conditional scenario comparisons, not real-world causal effects or conversions."
    )
