from collections.abc import Sequence

from ..models.behavioural import IndividualBehaviouralResponse
from ..models.behavioural_summary import BehaviouralPopulationSummary


def aggregate_responses(
    responses: Sequence[IndividualBehaviouralResponse],
) -> BehaviouralPopulationSummary:
    """Summarize one scenario; relevance/trust means are weighted by attention probability."""
    count = len(responses)
    if count:
        contexts = {
            (
                r.scenario_id,
                r.creator_id,
                r.content_id,
                r.product_id,
                r.parameter_set_id,
                r.model_version,
            )
            for r in responses
        }
        if len(contexts) != 1:
            raise ValueError("responses must share a scenario and parameter version")
        viewer_ids = [r.viewer_id for r in responses]
        if len(viewer_ids) != len(set(viewer_ids)):
            raise ValueError("viewer identifiers must be unique in aggregation")

    def mean(values: list[float]) -> float:
        return sum(values) / count if count else 0.0

    expected_attention = sum(r.probabilities.attention for r in responses)
    avg_relevance_when_attentive = (
        sum(
            r.probabilities.attention * r.probabilities.relevance
            for r in responses
        )
        / expected_attention
        if expected_attention
        else 0.0
    )
    avg_trust_when_attentive = (
        sum(r.probabilities.attention * r.probabilities.trust for r in responses)
        / expected_attention
        if expected_attention
        else 0.0
    )

    return BehaviouralPopulationSummary(
        viewer_count=count,
        attention_rate_sampled=mean([float(r.attention) for r in responses]),
        attention_probability_expected=mean(
            [r.probabilities.attention for r in responses]
        ),
        average_relevance_probability=avg_relevance_when_attentive,
        average_trust_probability=avg_trust_when_attentive,
        average_affordability_probability=mean(
            [r.probabilities.affordability for r in responses]
        ),
        consideration_rate_sampled=mean(
            [float(r.consideration) for r in responses]
        ),
        consideration_probability_expected=mean(
            [r.probabilities.consideration for r in responses]
        ),
        engagement_rate_sampled=mean([float(r.engagement) for r in responses]),
        engagement_probability_expected=mean(
            [r.probabilities.engagement for r in responses]
        ),
        baseline_intention_rate_sampled=mean(
            [float(r.baseline_intention) for r in responses]
        ),
        baseline_intention_probability_expected=mean(
            [r.baseline_intention_probability for r in responses]
        ),
        exposure_attributed_intention_rate_sampled=mean(
            [float(r.exposure_attributed_intention) for r in responses]
        ),
        exposure_attributed_intention_probability_expected=mean(
            [r.probabilities.exposure_attributed_intention for r in responses]
        ),
        total_intention_rate_sampled=mean(
            [float(r.total_intention) for r in responses]
        ),
        total_intention_probability_expected=mean(
            [r.probabilities.total_intention for r in responses]
        ),
    )
