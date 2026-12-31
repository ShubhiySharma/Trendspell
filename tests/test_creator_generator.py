from trendspell.population.creator_generator import generate_creators


def test_creator_count_and_ids():
    creators = generate_creators(15, seed=123)
    assert len(creators) == 15
    assert [creator.creator_id for creator in creators] == [
        f"C{index:03d}" for index in range(1, 16)
    ]


def test_creator_generation_is_reproducible():
    first = generate_creators(20, seed=91)
    second = generate_creators(20, seed=91)
    assert [creator.model_dump() for creator in first] == [
        creator.model_dump() for creator in second
    ]


def test_creator_platform_and_niche_are_valid():
    creators = generate_creators(25, seed=7)
    assert {creator.platform for creator in creators} <= {"Instagram", "YouTube"}
    assert {creator.niche for creator in creators} <= {
        "Skincare", "Beauty", "Personal care", "Lifestyle"
    }
