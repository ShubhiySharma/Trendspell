"""Scenario invariants and declared treatment-field validation."""

from ..models.experiment import ExperimentDefinition, ScenarioVariant


def _changed_paths(left: object, right: object, prefix: str) -> set[str]:
    if hasattr(left, "model_dump") and hasattr(right, "model_dump"):
        a, b = left.model_dump(mode="python"), right.model_dump(mode="python")
        return {
            path
            for key in a.keys() | b.keys()
            for path in _changed_paths(a.get(key), b.get(key), f"{prefix}.{key}")
        }
    if left != right:
        return {prefix}
    return set()


def actual_changed_fields(baseline: ScenarioVariant, treatment: ScenarioVariant) -> tuple[str, ...]:
    changed: set[str] = set()
    for name in ("creator", "content", "product"):
        changed |= _changed_paths(getattr(baseline, name), getattr(treatment, name), name)
    for name in ("exposure_platform", "platform_match_by_viewer", "q_0_by_viewer"):
        if getattr(baseline, name) != getattr(treatment, name):
            changed.add(name)
    return tuple(sorted(changed))


def validate_experiment_definition(experiment: ExperimentDefinition) -> None:
    baseline = next(v for v in experiment.variants if v.variant_id == experiment.baseline_variant_id)
    for variant in experiment.variants:
        if variant.variant_id == baseline.variant_id:
            continue
        actual = set(actual_changed_fields(baseline, variant))
        declared = set(variant.declared_changed_fields)
        if actual != declared:
            raise ValueError(
                f"variant {variant.variant_id!r} declares changed fields {sorted(declared)} "
                f"but effective fields differ at {sorted(actual)}"
            )
        product_identity = (
            variant.product.product_id,
            variant.product.brand_id,
            variant.product.category,
            variant.product.product_value,
        )
        baseline_product_identity = (
            baseline.product.product_id,
            baseline.product.brand_id,
            baseline.product.category,
            baseline.product.product_value,
        )
        if product_identity != baseline_product_identity:
            expected_viewers = {record.viewer_id for record in experiment.viewer_snapshot.records}
            supplied_viewers = {viewer_id for viewer_id, _ in variant.q_0_by_viewer}
            if supplied_viewers != expected_viewers:
                raise ValueError(
                    f"product-changing variant {variant.variant_id!r} must supply q_0 "
                    "for every viewer in the frozen snapshot"
                )
        if variant.exposure_platform != baseline.exposure_platform:
            expected_viewers = {record.viewer_id for record in experiment.viewer_snapshot.records}
            supplied_viewers = {viewer_id for viewer_id, _ in variant.platform_match_by_viewer}
            if supplied_viewers != expected_viewers:
                raise ValueError(
                    f"platform-changing variant {variant.variant_id!r} must supply platform match "
                    "for every viewer in the frozen snapshot"
                )
        for name in ("platform_match_by_viewer", "q_0_by_viewer"):
            pairs = getattr(variant, name)
            if pairs and {viewer_id for viewer_id, _ in pairs} != {
                record.viewer_id for record in experiment.viewer_snapshot.records
            }:
                raise ValueError(f"{name} must cover every viewer in the snapshot when supplied")
