"""Resolve frozen viewer-input records and immutable scenario variants."""

from ..models.experiment import ScenarioVariant, ViewerInputRecord
from ..models.scenario import BehaviouralSimulationInputs


def resolve_inputs(
    experiment_id: str,
    record: ViewerInputRecord,
    variant: ScenarioVariant,
) -> BehaviouralSimulationInputs:
    platform_matches = dict(variant.platform_match_by_viewer)
    q_0_values = dict(variant.q_0_by_viewer)
    return BehaviouralSimulationInputs(
        scenario_id=f"{experiment_id}:{variant.variant_id}",
        viewer=record.viewer,
        creator=variant.creator,
        content=variant.content,
        product=variant.product,
        platform_match=platform_matches.get(record.viewer_id, record.platform_match),
        category_involvement=record.category_involvement,
        perceived_risk=record.perceived_risk,
        brand_familiarity=record.brand_familiarity,
        social_engagement_propensity=record.social_engagement_propensity,
        q_0=q_0_values.get(record.viewer_id, record.q_0),
    )
