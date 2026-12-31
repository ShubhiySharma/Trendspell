import json
from pathlib import Path

import pytest

from trendspell.population.affinity import AFFINITY_WEIGHTS
from trendspell.population.population_generator import generate_population
from trendspell.utils.serialization import export_population
from trendspell.validation.population_validator import (
    PopulationValidationError,
    population_summary,
    validate_population,
)


def test_population_validation_and_counts():
    population = generate_population(15, 150, seed=42)
    assert validate_population(
        population,
        expected_creators=15,
        expected_viewers=150,
    ) == []


def test_population_summary_affinity_range():
    population = generate_population(10, 100, seed=15)
    summary = population_summary(population)
    affinity = summary["affinity_statistics"]
    assert affinity["relationship_count"] == 1000
    assert affinity["minimum"] >= 0
    assert affinity["maximum"] <= 1
    assert affinity["minimum"] <= affinity["mean"] <= affinity["maximum"]


def test_duplicate_relationship_rejected(tmp_path):
    population = generate_population(1, 1, seed=3)
    duplicate = population.relationships[0].model_copy()
    population.relationships.append(duplicate)
    with pytest.raises(PopulationValidationError):
        validate_population(population)


def test_missing_relationship_rejected():
    population = generate_population(2, 2, seed=3)
    population.relationships.pop()
    with pytest.raises(PopulationValidationError, match="missing creator-viewer relationship"):
        validate_population(population)


def test_invalid_creator_and_viewer_references_rejected():
    population = generate_population(1, 1, seed=3)
    invalid_creator = population.relationships[0].model_copy(
        update={"creator_id": "C999"}
    )
    invalid_viewer = population.relationships[0].model_copy(
        update={"viewer_id": "V999"}
    )
    population.relationships = [invalid_creator, invalid_viewer]
    with pytest.raises(PopulationValidationError) as exc_info:
        validate_population(population)
    message = str(exc_info.value)
    assert "unknown creator C999" in message
    assert "unknown viewer V999" in message


def test_duplicate_creator_and_viewer_ids_rejected():
    population = generate_population(2, 2, seed=3)
    population = population.model_copy(update={
        "creators": [
            population.creators[0],
            population.creators[0].model_copy(),
        ],
        "viewers": [
            population.viewers[0],
            population.viewers[0].model_copy(),
        ],
    })
    with pytest.raises(PopulationValidationError) as exc_info:
        validate_population(population)
    message = str(exc_info.value)
    assert "creator identifiers are not unique" in message
    assert "viewer identifiers are not unique" in message


def test_incorrect_affinity_calculation_rejected():
    population = generate_population(1, 1, seed=3)
    relationship = population.relationships[0]
    incorrect = relationship.model_copy(update={"affinity_score": 0.999999})
    population.relationships = [incorrect]
    with pytest.raises(PopulationValidationError, match="does not match weighted components"):
        validate_population(
            population,
            affinity_weights=AFFINITY_WEIGHTS,
        )


def test_complete_population_is_reproducible():
    first = generate_population(15, 150, seed=42)
    second = generate_population(15, 150, seed=42)
    assert first.model_dump() == second.model_dump()


def test_empty_population_edge_case():
    population = generate_population(0, 0, seed=42)
    assert validate_population(
        population,
        expected_creators=0,
        expected_viewers=0,
    ) == []
    summary = population_summary(population)
    assert summary["creator_statistics"]["count"] == 0
    assert summary["viewer_statistics"]["count"] == 0
    assert summary["affinity_statistics"]["relationship_count"] == 0
    assert summary["affinity_statistics"]["minimum"] is None
    assert summary["affinity_statistics"]["maximum"] is None
    assert summary["affinity_statistics"]["mean"] is None


def test_affinity_component_scores_must_be_normalized():
    population = generate_population(1, 1, seed=3)
    relationship = population.relationships[0].model_copy(
        update={"niche_relevance": 1.1}
    )
    population.relationships = [relationship]
    with pytest.raises(PopulationValidationError, match="invalid affinity score"):
        validate_population(population)


def test_summary_counts_match_generated_population():
    population = generate_population(15, 150, seed=42)
    summary = population_summary(population)
    assert summary["creator_statistics"]["count"] == len(population.creators)
    assert summary["viewer_statistics"]["count"] == len(population.viewers)
    assert sum(summary["creator_statistics"]["by_niche"].values()) == len(population.creators)
    assert sum(summary["viewer_statistics"]["by_geographic_category"].values()) == len(population.viewers)
    assert sum(summary["affinity_statistics"]["distribution"].values()) == len(population.relationships)


def test_json_export_is_readable(tmp_path):
    population = generate_population(3, 5, seed=8)
    export_population(population, tmp_path, seed=8, creator_count=3, viewer_count=5)

    expected = {
        "creators.json",
        "viewers.json",
        "affinity_relationships.json",
        "population_summary.json",
    }
    assert expected == {path.name for path in Path(tmp_path).iterdir()}
    for path in Path(tmp_path).glob("*.json"):
        with path.open(encoding="utf-8") as handle:
            json.load(handle)
