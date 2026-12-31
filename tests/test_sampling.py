import random

import pytest

from trendspell.population.sampling import stratified_sample, weighted_choice


def test_weighted_choice_rejects_weights_not_summing_to_one():
    with pytest.raises(ValueError):
        weighted_choice(["A", "B"], [0.4, 0.4], random.Random(1))


def test_stratified_sample_preserves_total_and_categories():
    categories = ["Tier 1", "Tier 2", "Rural"]
    distribution = {"Tier 1": 0.5, "Tier 2": 0.25, "Rural": 0.25}
    sample = stratified_sample(categories, 10, distribution, random.Random(12))
    assert len(sample) == 10
    assert sample.count("Tier 1") == 5
    assert sample.count("Tier 2") in (2, 3)
    assert sample.count("Rural") in (2, 3)


def test_stratified_sample_is_seed_reproducible():
    categories = ["A", "B"]
    distribution = {"A": 0.6, "B": 0.4}
    first = stratified_sample(categories, 7, distribution, random.Random(99))
    second = stratified_sample(categories, 7, distribution, random.Random(99))
    assert first == second
