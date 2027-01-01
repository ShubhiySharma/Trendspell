from collections.abc import Iterable
import math

from ..models.behavioural import BehaviouralFeatures
from ..models.scenario import BehaviouralSimulationInputs
from .parameters import ScenarioParameters


def _normalized(values: Iterable[str]) -> set[str]:
    raw = list(values)
    if any(not value.strip() for value in raw):
        raise ValueError("feature terms must not be blank")
    return {value.strip().casefold() for value in raw}


def _jaccard(left: set[str], right: set[str]) -> float:
    union = left | right
    return 0.0 if not union else len(left & right) / len(union)


def prepare_features(
    inputs: BehaviouralSimulationInputs,
    parameters: ScenarioParameters,
) -> BehaviouralFeatures:
    viewer = inputs.viewer
    content = inputs.content
    product = inputs.product
    creator = inputs.creator

    viewer_terms = _normalized([*viewer.interests, *viewer.product_preferences])
    content_terms = _normalized([*content.topic_terms, product.category])
    if not viewer_terms:
        raise ValueError("viewer interests and product preferences contain no usable terms")
    if not content_terms:
        raise ValueError("content topics and product category contain no usable terms")
    topic_need_match = _jaccard(content_terms, viewer_terms)

    content_languages = set(content.languages)
    if viewer.preferred_language in content_languages:
        language_match = 1.0
    elif content_languages.intersection(viewer.understood_languages):
        language_match = 0.75
    else:
        language_match = 0.0

    format_match = float(content.format in viewer.content_format_preferences)
    relevance_raw = (
        parameters.relevance_weight_topic * topic_need_match
        + parameters.relevance_weight_language * language_match
        + parameters.relevance_weight_format * format_match
        + parameters.relevance_weight_usefulness * content.usefulness
    )

    if product.category not in creator.brand_category_fit:
        raise ValueError(
            f"creator brand_category_fit is missing product category {product.category!r}"
        )

    category_budget = viewer.monthly_discretionary_budget * parameters.spend_share
    net_price = product.net_price_inr
    budget_ratio = net_price / max(category_budget, parameters.budget_floor_inr)
    if not math.isfinite(budget_ratio):
        raise ValueError("price-to-budget ratio exceeds finite floating-point range")

    research_mapping = {"Low": 0.0, "Medium": 0.5, "High": 1.0}
    return BehaviouralFeatures(
        topic_need_match=topic_need_match,
        language_match=language_match,
        format_match=format_match,
        relevance_raw=relevance_raw,
        platform_match=inputs.platform_match,
        exposure_intensity=content.exposure_intensity,
        creator_product_fit=creator.brand_category_fit[product.category],
        disclosure_clarity=content.disclosure_clarity,
        item_clarity=content.clarity,
        usefulness=content.usefulness,
        quality=content.quality,
        entertainment=content.entertainment,
        involvement=inputs.category_involvement,
        brand_familiarity=inputs.brand_familiarity,
        purchase_research_habit=research_mapping[viewer.purchase_research_habit],
        perceived_risk=inputs.perceived_risk,
        product_value=product.product_value,
        social_engagement_propensity=inputs.social_engagement_propensity,
        call_to_action=content.call_to_action,
        promotion_irritation=content.promotion_irritation,
        category_budget_inr=category_budget,
        net_price_inr=net_price,
        discount_fraction=product.discount_fraction,
        price_budget_ratio=budget_ratio,
    )
