import json
import sys
from pathlib import Path

from pydantic import BaseModel

from ..models.scenario import BehaviouralSimulationInputs
from .aggregation import aggregate_responses
from .parameters import ScenarioParameters
from .simulator import simulate_population


class SimulationBatch(BaseModel):
    model_config = {"extra": "forbid"}

    seed: int
    parameters: ScenarioParameters
    scenarios: list[BehaviouralSimulationInputs]


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) != 1:
        print("Usage: python -m trendspell.behavioural <scenario.json>", file=sys.stderr)
        return 2

    with Path(args[0]).open("r", encoding="utf-8") as handle:
        batch = SimulationBatch.model_validate_json(handle.read())
    responses = simulate_population(batch.scenarios, batch.parameters, batch.seed)
    result = {
        "responses": [response.model_dump(mode="json") for response in responses],
        "summary": aggregate_responses(responses).model_dump(mode="json"),
    }
    json.dump(result, sys.stdout, indent=2, ensure_ascii=False)
    sys.stdout.write("\n")
    return 0
