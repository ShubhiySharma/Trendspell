import hashlib
import random
import math
from collections.abc import Mapping

from ..models.behavioural import IndividualBehaviouralResponse
from ..models.scenario import BehaviouralSimulationInputs
from .features import prepare_features
from .parameters import ScenarioParameters
from .probabilities import calculate_probabilities


BEHAVIOURAL_STAGES = (
    "attention",
    "consideration",
    "engagement",
    "baseline-intention",
    "attributed-intention",
)


def _stage_seed(
    seed: int,
    scenario_id: str,
    viewer_id: str,
    creator_id: str,
    content_id: str,
    product_id: str,
    stage: str,
) -> int:
    payload = "\0".join(
        map(
            str,
            (seed, scenario_id, viewer_id, creator_id, content_id, product_id, stage),
        )
    ).encode("utf-8")
    return int.from_bytes(hashlib.sha256(payload).digest()[:16], "big")


def _draw(probability: float, seed: int) -> bool:
    return random.Random(seed).random() < probability


def simulate_viewer(
    inputs: BehaviouralSimulationInputs,
    parameters: ScenarioParameters,
    seed: int,
    stage_uniforms: Mapping[str, float] | None = None,
) -> IndividualBehaviouralResponse:
    if stage_uniforms is not None:
        if any(not isinstance(key, str) for key in stage_uniforms):
            raise ValueError("stage_uniforms keys must be stage-name strings")
        supplied_stages = set(stage_uniforms)
        missing = set(BEHAVIOURAL_STAGES) - supplied_stages
        extra = supplied_stages - set(BEHAVIOURAL_STAGES)
        if missing or extra:
            raise ValueError(
                f"stage_uniforms must contain exactly {BEHAVIOURAL_STAGES}; "
                f"missing={sorted(missing)}, extra={sorted(extra)}"
            )
        for stage, value in stage_uniforms.items():
            if (
                isinstance(value, bool)
                or not isinstance(value, (int, float))
                or not math.isfinite(value)
                or not 0.0 <= value < 1.0
            ):
                raise ValueError(f"uniform for {stage!r} must be finite and in [0, 1)")
    features = prepare_features(inputs, parameters)
    probabilities = calculate_probabilities(inputs, features, parameters)
    ids = (
        seed,
        inputs.scenario_id,
        inputs.viewer.viewer_id,
        inputs.creator.creator_id,
        inputs.content.content_id,
        inputs.product.product_id,
    )

    def stage_seed(stage: str) -> int:
        return _stage_seed(*ids, stage)

    def draw(stage: str, probability: float) -> bool:
        if stage_uniforms is not None:
            return stage_uniforms[stage] < probability
        return _draw(probability, stage_seed(stage))

    attention = draw("attention", probabilities.attention)
    consideration = attention and draw(
        "consideration", probabilities.consideration_given_attention
    )
    engagement = attention and draw(
        "engagement", probabilities.engagement_given_attention
    )
    baseline_intention = draw("baseline-intention", inputs.q_0)
    attributed_intention = (
        attention
        and consideration
        and not baseline_intention
        and draw("attributed-intention", probabilities.attributed_intention_given_consideration)
    )

    return IndividualBehaviouralResponse(
        scenario_id=inputs.scenario_id,
        viewer_id=inputs.viewer.viewer_id,
        creator_id=inputs.creator.creator_id,
        content_id=inputs.content.content_id,
        product_id=inputs.product.product_id,
        parameter_set_id=parameters.parameter_set_id,
        model_version=parameters.model_version,
        seed=seed,
        features=features,
        probabilities=probabilities,
        baseline_intention_probability=inputs.q_0,
        attention=attention,
        consideration=consideration,
        engagement=engagement,
        baseline_intention=baseline_intention,
        exposure_attributed_intention=attributed_intention,
        total_intention=baseline_intention or attributed_intention,
    )
