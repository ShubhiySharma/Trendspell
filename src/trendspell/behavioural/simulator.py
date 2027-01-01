from collections.abc import Sequence

from ..models.behavioural import IndividualBehaviouralResponse
from ..models.scenario import BehaviouralSimulationInputs
from .decisions import simulate_viewer
from .parameters import ScenarioParameters


def simulate_population(
    inputs: Sequence[BehaviouralSimulationInputs],
    parameters: ScenarioParameters,
    seed: int,
) -> list[IndividualBehaviouralResponse]:
    if not inputs:
        return []
    viewer_ids = [item.viewer.viewer_id for item in inputs]
    if len(viewer_ids) != len(set(viewer_ids)):
        raise ValueError("viewer identifiers must be unique within a simulation batch")
    context_ids = {
        (
            item.scenario_id,
            item.creator.creator_id,
            item.content.content_id,
            item.product.product_id,
        )
        for item in inputs
    }
    if len(context_ids) != 1:
        raise ValueError(
            "a population batch must share scenario, creator, content, and product"
        )
    return [simulate_viewer(item, parameters, seed) for item in inputs]
