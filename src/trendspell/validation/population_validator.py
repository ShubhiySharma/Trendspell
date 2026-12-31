from collections import Counter
from math import isfinite, isclose

from ..models.population import Population
from ..population.affinity import validate_affinity_weights
from ..population.distributions import AFFINITY_WEIGHTS


class PopulationValidationError(ValueError):
    pass


def validate_population(
    population: Population,
    expected_creators: int | None = None,
    expected_viewers: int | None = None,
    affinity_weights: dict[str, float] | None = None,
    require_full_pairs: bool = True,
) -> list[str]:
    errors: list[str] = []
    if expected_creators is not None and len(population.creators) != expected_creators:
        errors.append(f"expected {expected_creators} creators, got {len(population.creators)}")
    if expected_viewers is not None and len(population.viewers) != expected_viewers:
        errors.append(f"expected {expected_viewers} viewers, got {len(population.viewers)}")

    creator_ids = [creator.creator_id for creator in population.creators]
    viewer_ids = [viewer.viewer_id for viewer in population.viewers]
    if len(set(creator_ids)) != len(creator_ids):
        errors.append("creator identifiers are not unique")
    if len(set(viewer_ids)) != len(viewer_ids):
        errors.append("viewer identifiers are not unique")

    for viewer in population.viewers:
        if not 18 <= viewer.age <= 25:
            errors.append(f"{viewer.viewer_id} has invalid age")
        if not isfinite(viewer.monthly_discretionary_budget) or viewer.monthly_discretionary_budget < 0:
            errors.append(f"{viewer.viewer_id} has invalid discretionary budget")

    for creator in population.creators:
        for score in (creator.credibility_score, creator.authenticity_score):
            if not isfinite(score) or not 0 <= score <= 1:
                errors.append(f"{creator.creator_id} has invalid score")

    creator_id_set = set(creator_ids)
    viewer_id_set = set(viewer_ids)
    relationship_keys: set[tuple[str, str]] = set()
    for relationship in population.relationships:
        if relationship.creator_id not in creator_id_set:
            errors.append(f"relationship references unknown creator {relationship.creator_id}")
        if relationship.viewer_id not in viewer_id_set:
            errors.append(f"relationship references unknown viewer {relationship.viewer_id}")
        key = (relationship.creator_id, relationship.viewer_id)
        if key in relationship_keys:
            errors.append(f"duplicate relationship {key}")
        relationship_keys.add(key)
        component_scores = (
            relationship.niche_relevance,
            relationship.language_compatibility,
            relationship.shared_interest_similarity,
            relationship.format_compatibility,
        )
        for score in (*component_scores, relationship.affinity_score):
            if not isfinite(score) or not 0 <= score <= 1:
                errors.append(f"relationship {key} has invalid affinity score")

    selected_weights = AFFINITY_WEIGHTS if affinity_weights is None else affinity_weights
    try:
        validate_affinity_weights(selected_weights)
    except ValueError as exc:
        errors.append(str(exc))
    else:
        for relationship in population.relationships:
            expected_affinity = (
                selected_weights["niche_relevance"] * relationship.niche_relevance
                + selected_weights["language_compatibility"] * relationship.language_compatibility
                + selected_weights["shared_interest_similarity"] * relationship.shared_interest_similarity
                + selected_weights["format_compatibility"] * relationship.format_compatibility
            )
            if not isclose(
                relationship.affinity_score,
                expected_affinity,
                rel_tol=1e-9,
                abs_tol=1e-6,
            ):
                errors.append(
                    f"relationship {(relationship.creator_id, relationship.viewer_id)} "
                    f"affinity score {relationship.affinity_score} does not match "
                    f"weighted components {expected_affinity}"
                )

    if require_full_pairs:
        expected_relationship_count = len(population.creators) * len(population.viewers)
        if len(population.relationships) != expected_relationship_count:
            errors.append(
                f"expected {expected_relationship_count} relationships for full-pair generation, "
                f"got {len(population.relationships)}"
            )

        expected_keys = {
            (creator_id, viewer_id)
            for creator_id in creator_ids
            for viewer_id in viewer_ids
        }
        missing_keys = expected_keys - relationship_keys
        extra_keys = relationship_keys - expected_keys
        for key in sorted(missing_keys):
            errors.append(f"missing creator-viewer relationship {key}")
        for key in sorted(extra_keys):
            errors.append(f"unexpected creator-viewer relationship {key}")

    if errors:
        raise PopulationValidationError("; ".join(errors))
    return errors


def _count(items) -> dict[str, int]:
    return dict(sorted(Counter(items).items()))


def population_summary(population: Population) -> dict:
    creators = population.creators
    viewers = population.viewers
    relationships = population.relationships

    language_counts: Counter[str] = Counter()
    for creator in creators:
        language_counts.update(creator.content_languages)

    major_interest_counts: Counter[str] = Counter()
    for viewer in viewers:
        major_interest_counts.update(viewer.interests)

    affinity_scores = [relationship.affinity_score for relationship in relationships]
    affinity_bins = {
        "0.0-0.2": 0,
        "0.2-0.4": 0,
        "0.4-0.6": 0,
        "0.6-0.8": 0,
        "0.8-1.0": 0,
    }
    for score in affinity_scores:
        if score < 0.2:
            affinity_bins["0.0-0.2"] += 1
        elif score < 0.4:
            affinity_bins["0.2-0.4"] += 1
        elif score < 0.6:
            affinity_bins["0.4-0.6"] += 1
        elif score < 0.8:
            affinity_bins["0.6-0.8"] += 1
        else:
            affinity_bins["0.8-1.0"] += 1

    budget_bins = Counter()
    for viewer in viewers:
        budget = viewer.monthly_discretionary_budget
        if budget < 1000:
            budget_bins["0-999"] += 1
        elif budget < 2500:
            budget_bins["1000-2499"] += 1
        elif budget < 5000:
            budget_bins["2500-4999"] += 1
        elif budget < 10000:
            budget_bins["5000-9999"] += 1
        else:
            budget_bins["10000+"] += 1

    return {
        "assumption_notice": (
            "Summary describes a synthetic population and is not nationally representative."
        ),
        "creator_statistics": {
            "count": len(creators),
            "by_niche": _count(c.niche for c in creators),
            "by_platform": _count(c.platform for c in creators),
            "by_language": dict(sorted(language_counts.items())),
            "by_follower_range": _count(c.follower_range for c in creators),
        },
        "viewer_statistics": {
            "count": len(viewers),
            "by_age": _count(v.age for v in viewers),
            "by_geographic_category": _count(v.city_type for v in viewers),
            "by_preferred_language": _count(v.preferred_language for v in viewers),
            "by_major_interest": dict(sorted(major_interest_counts.items())),
            "monthly_discretionary_budget_distribution": dict(sorted(budget_bins.items())),
        },
        "affinity_statistics": {
            "minimum": min(affinity_scores) if affinity_scores else None,
            "maximum": max(affinity_scores) if affinity_scores else None,
            "mean": (
                sum(affinity_scores) / len(affinity_scores)
                if affinity_scores else None
            ),
            "distribution": affinity_bins,
            "relationship_count": len(relationships),
        },
    }
