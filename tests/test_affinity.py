import pytest

from trendspell.models.creator import Creator
from trendspell.models.viewer import Viewer
from trendspell.population.affinity import (
    format_compatibility,
    generate_affinity_relationships,
    jaccard,
    language_compatibility,
)


def make_creator(**overrides):
    values = {
        "creator_id": "C001",
        "niche": "Skincare",
        "sub_niche": "Acne care",
        "platform": "Instagram",
        "follower_range": "Micro",
        "content_languages": ["Hindi", "English"],
        "primary_language": "Hindi",
        "content_style": "Educational",
        "content_formats": ["Reels", "Short videos"],
        "sponsorship_frequency": "Occasional",
        "audience_age_range": (18, 25),
        "audience_location_type": "Mixed",
        "audience_interests": ["Skincare", "Beauty"],
        "credibility_score": 0.8,
        "authenticity_score": 0.9,
        "brand_category_fit": {"Skincare": 0.9},
    }
    values.update(overrides)
    return Creator(**values)


def make_viewer(**overrides):
    values = {
        "viewer_id": "V001",
        "age": 21,
        "state_or_region": "Delhi, Delhi",
        "city_type": "Tier 1",
        "preferred_language": "Hindi",
        "understood_languages": ["Hindi", "English"],
        "interests": ["Skincare", "Beauty"],
        "monthly_discretionary_budget": 2500,
        "price_sensitivity": 0.7,
        "creator_trust": 0.6,
        "ad_tolerance": 0.5,
        "shopping_frequency": "Monthly",
        "product_preferences": ["Skincare"],
        "purchase_research_habit": "Medium",
        "discount_responsiveness": 0.7,
        "content_format_preferences": ["Reels", "Posts"],
    }
    values.update(overrides)
    return Viewer(**values)


def test_jaccard_overlap():
    assert jaccard(["A", "B"], ["B", "C"]) == pytest.approx(1 / 3)


def test_language_primary_match_and_secondary_match():
    creator = make_creator()
    assert language_compatibility(creator, make_viewer()) == 1.0
    assert language_compatibility(
        creator,
        make_viewer(preferred_language="Tamil", understood_languages=["Tamil", "English"]),
    ) == pytest.approx(0.75)


def test_format_jaccard():
    creator = make_creator()
    viewer = make_viewer()
    assert format_compatibility(creator, viewer) == pytest.approx(1 / 3)


def test_affinity_relationship_is_normalized():
    relationship = generate_affinity_relationships(
        [make_creator()],
        [make_viewer()],
    )[0]
    assert 0 <= relationship.affinity_score <= 1
    assert relationship.niche_relevance >= 0
    assert relationship.language_compatibility == 1.0


def test_invalid_affinity_weights_are_rejected():
    with pytest.raises(ValueError):
        generate_affinity_relationships(
            [make_creator()],
            [make_viewer()],
            {
                "niche_relevance": 0.4,
                "language_compatibility": 0.2,
                "shared_interest_similarity": 0.2,
                "format_compatibility": 0.1,
            },
        )
