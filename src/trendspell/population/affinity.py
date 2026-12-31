from collections.abc import Iterable, Mapping

from ..models.creator import Creator
from ..models.population import AffinityRelationship
from ..models.viewer import Viewer
from .distributions import AFFINITY_WEIGHTS


def jaccard(left: Iterable[str], right: Iterable[str]) -> float:
    left_set = {value.lower() for value in left}
    right_set = {value.lower() for value in right}
    union = left_set | right_set
    return 0.0 if not union else len(left_set & right_set) / len(union)


def niche_relevance(creator: Creator, viewer: Viewer) -> float:
    niche_terms = {
        "Skincare": {"skincare", "beauty", "personal care", "wellness"},
        "Beauty": {"beauty", "makeup", "fashion", "skincare"},
        "Personal care": {"personal care", "haircare", "hygiene", "wellness", "grooming"},
        "Lifestyle": {"fashion", "shopping", "travel", "entertainment", "wellness", "budget deals"},
    }
    return jaccard(niche_terms[creator.niche], viewer.interests)


def language_compatibility(creator: Creator, viewer: Viewer) -> float:
    if creator.primary_language == viewer.preferred_language:
        return 1.0
    creator_languages = {language.lower() for language in creator.content_languages}
    understood = {language.lower() for language in viewer.understood_languages}
    if creator_languages & understood:
        overlap = creator_languages & understood
        return 0.85 if viewer.preferred_language.lower() in overlap else 0.75
    return 0.0


def format_compatibility(creator: Creator, viewer: Viewer) -> float:
    return jaccard(creator.content_formats, viewer.content_format_preferences)


def validate_affinity_weights(weights: Mapping[str, float]) -> None:
    required = set(AFFINITY_WEIGHTS)
    if set(weights) != required:
        raise ValueError("affinity weights must contain exactly the four model components")
    if any(value < 0.0 or value > 1.0 for value in weights.values()):
        raise ValueError("affinity weights must be between 0 and 1")
    total = sum(weights.values())
    if abs(total - 1.0) > 1e-9:
        raise ValueError("affinity weights must sum to 1")


def generate_affinity_relationships(
    creators: list[Creator],
    viewers: list[Viewer],
    weights: Mapping[str, float] | None = None,
) -> list[AffinityRelationship]:
    selected_weights = dict(AFFINITY_WEIGHTS if weights is None else weights)
    validate_affinity_weights(selected_weights)

    relationships: list[AffinityRelationship] = []
    for creator in creators:
        for viewer in viewers:
            niche = niche_relevance(creator, viewer)
            language = language_compatibility(creator, viewer)
            shared = jaccard(creator.audience_interests, viewer.interests)
            format_score = format_compatibility(creator, viewer)
            affinity = (
                selected_weights["niche_relevance"] * niche
                + selected_weights["language_compatibility"] * language
                + selected_weights["shared_interest_similarity"] * shared
                + selected_weights["format_compatibility"] * format_score
            )
            relationships.append(AffinityRelationship(
                creator_id=creator.creator_id,
                viewer_id=viewer.viewer_id,
                niche_relevance=round(niche, 6),
                language_compatibility=round(language, 6),
                shared_interest_similarity=round(shared, 6),
                format_compatibility=round(format_score, 6),
                affinity_score=round(affinity, 6),
            ))
    return relationships
