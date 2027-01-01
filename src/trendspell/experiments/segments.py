"""Transparent rule-based segment membership."""

from ..models.experiment import SegmentDefinition, ViewerInputRecord


def segment_contains(segment: SegmentDefinition, record: ViewerInputRecord) -> bool:
    viewer = record.viewer
    values = {
        "age": viewer.age,
        "city_type": viewer.city_type,
        "state_or_region": viewer.state_or_region,
        "preferred_language": viewer.preferred_language,
        "price_sensitivity": viewer.price_sensitivity,
        "shopping_frequency": viewer.shopping_frequency,
        "purchase_research_habit": viewer.purchase_research_habit,
        "discount_responsiveness": viewer.discount_responsiveness,
        "category_involvement": record.category_involvement,
        "interests": viewer.interests,
        "product_preferences": viewer.product_preferences,
        "understood_languages": viewer.understood_languages,
    }
    actual = values[segment.field]
    if segment.operator in {"contains_any", "contains_all"}:
        normalized_actual = {str(value).casefold() for value in actual}
        normalized_required = {str(value).casefold() for value in segment.value}
        matched = (
            bool(normalized_actual & normalized_required)
            if segment.operator == "contains_any"
            else normalized_required <= normalized_actual
        )
    elif segment.operator == "eq":
        matched = actual == segment.value
    elif segment.operator == "ge":
        matched = actual >= segment.value  # type: ignore[operator]
    elif segment.operator == "lt":
        matched = actual < segment.value  # type: ignore[operator]
    else:
        matched = actual in segment.value  # type: ignore[operator]
    return not matched if segment.negate else matched


def segment_member_ids(
    segment: SegmentDefinition, records: tuple[ViewerInputRecord, ...]
) -> frozenset[str]:
    return frozenset(record.viewer_id for record in records if segment_contains(segment, record))
