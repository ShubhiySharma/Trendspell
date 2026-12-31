import json
from datetime import datetime, timezone
from pathlib import Path

from pydantic import BaseModel

from ..models.population import Population
from ..population.distributions import AFFINITY_WEIGHTS
from ..validation.population_validator import population_summary


def model_dump(model: BaseModel) -> dict:
    if hasattr(model, "model_dump"):
        return model.model_dump()
    return model.dict()


def export_population(
    population: Population,
    output_directory: str | Path,
    seed: int,
    creator_count: int,
    viewer_count: int,
) -> dict:
    directory = Path(output_directory)
    directory.mkdir(parents=True, exist_ok=True)

    metadata = {
        "generation_timestamp": datetime.now(timezone.utc).isoformat(),
        "random_seed": seed,
        "creator_count": creator_count,
        "viewer_count": viewer_count,
        "relationship_count": len(population.relationships),
        "model_version": "phase-1-v1",
        "assumption_labels": {
            "distributions": "provisional",
            "budgets": "provisional",
            "affinity_weights": "assumed",
            "representativeness": "not nationally representative",
        },
        "affinity_weights": AFFINITY_WEIGHTS,
    }

    creators_payload = {
        "metadata": metadata,
        "creators": [model_dump(creator) for creator in population.creators],
    }
    viewers_payload = {
        "metadata": metadata,
        "viewers": [model_dump(viewer) for viewer in population.viewers],
    }
    relationships_payload = {
        "metadata": metadata,
        "relationships": [
            model_dump(relationship) for relationship in population.relationships
        ],
    }
    summary = population_summary(population)
    summary_payload = {
        "metadata": metadata,
        "summary": summary,
    }

    payloads = (
        ("creators.json", creators_payload),
        ("viewers.json", viewers_payload),
        ("affinity_relationships.json", relationships_payload),
        ("population_summary.json", summary_payload),
    )
    for filename, payload in payloads:
        with (directory / filename).open("w", encoding="utf-8") as handle:
            json.dump(payload, handle, indent=2, ensure_ascii=False)
    return summary_payload
