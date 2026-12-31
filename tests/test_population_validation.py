import json
from pathlib import Path

import pytest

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
