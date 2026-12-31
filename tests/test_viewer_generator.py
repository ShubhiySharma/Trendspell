from trendspell.population.viewer_generator import generate_viewers


def test_viewer_count_and_ids():
    viewers = generate_viewers(150, seed=123)
    assert len(viewers) == 150
    assert viewers[0].viewer_id == "V001"
    assert viewers[-1].viewer_id == "V150"


def test_viewer_generation_is_reproducible():
    first = generate_viewers(100, seed=44)
    second = generate_viewers(100, seed=44)
    assert [viewer.model_dump() for viewer in first] == [
        viewer.model_dump() for viewer in second
    ]


def test_viewer_age_budget_and_language_constraints():
    viewers = generate_viewers(200, seed=5)
    assert all(18 <= viewer.age <= 25 for viewer in viewers)
    assert all(viewer.monthly_discretionary_budget >= 0 for viewer in viewers)
    assert all(
        viewer.preferred_language in viewer.understood_languages
        for viewer in viewers
    )
