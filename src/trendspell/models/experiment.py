"""Versioned, explicit inputs for reproducible synthetic experiments."""

import hashlib
import json
import math
from typing import Literal

from pydantic import BaseModel, Field, field_validator, model_validator

from .content import ContentItem, Product
from .creator import Creator, Platform
from .viewer import Viewer


SUPPORTED_FEATURE_MAPPING_VERSION = "phase2-feature-mapping-v1"
SUPPORTED_RANDOMIZATION_POLICY_VERSION = "crn-v1"


class ViewerInputRecord(BaseModel):
    """Immutable serialized copy of one Phase 1 viewer and Phase 2 inputs."""

    model_config = {"frozen": True, "extra": "forbid", "allow_inf_nan": False}

    viewer_id: str = Field(min_length=1)
    viewer_json: str = Field(min_length=2)
    platform_match: float = Field(ge=0.0, le=1.0)
    category_involvement: float = Field(ge=0.0, le=1.0)
    perceived_risk: float = Field(ge=0.0, le=1.0)
    brand_familiarity: float = Field(ge=0.0, le=1.0)
    social_engagement_propensity: float = Field(ge=0.0, le=1.0)
    q_0: float = Field(ge=0.0, le=1.0)

    @model_validator(mode="after")
    def validate_viewer_payload(self) -> "ViewerInputRecord":
        viewer = self.viewer
        if viewer.viewer_id != self.viewer_id:
            raise ValueError("viewer_id must match viewer_json")
        if not math.isfinite(viewer.monthly_discretionary_budget):
            raise ValueError("viewer monthly_discretionary_budget must be finite")
        canonical = json.dumps(
            viewer.model_dump(mode="json"), sort_keys=True, separators=(",", ":")
        )
        object.__setattr__(self, "viewer_json", canonical)
        return self

    @property
    def viewer(self) -> Viewer:
        # Parsing returns a fresh model, so mutable Phase 1 lists cannot mutate the snapshot.
        return Viewer.model_validate_json(self.viewer_json)

    @classmethod
    def from_inputs(
        cls,
        viewer: Viewer,
        *,
        platform_match: float,
        category_involvement: float,
        perceived_risk: float,
        brand_familiarity: float,
        social_engagement_propensity: float,
        q_0: float,
    ) -> "ViewerInputRecord":
        viewer_json = json.dumps(
            viewer.model_dump(mode="json"), sort_keys=True, separators=(",", ":")
        )
        return cls(
            viewer_id=viewer.viewer_id,
            viewer_json=viewer_json,
            platform_match=platform_match,
            category_involvement=category_involvement,
            perceived_risk=perceived_risk,
            brand_familiarity=brand_familiarity,
            social_engagement_propensity=social_engagement_propensity,
            q_0=q_0,
        )


class ViewerInputSnapshot(BaseModel):
    model_config = {"frozen": True, "extra": "forbid"}

    snapshot_id: str = Field(min_length=1)
    snapshot_version: Literal[1]
    feature_mapping_version: Literal["phase2-feature-mapping-v1"]
    source_description: str = Field(min_length=1)
    records: tuple[ViewerInputRecord, ...]

    @field_validator("records")
    @classmethod
    def unique_viewer_ids(cls, values: tuple[ViewerInputRecord, ...]):
        ids = [record.viewer_id for record in values]
        if len(ids) != len(set(ids)):
            raise ValueError("viewer input snapshot must have unique viewer IDs")
        return values

    @property
    def content_hash(self) -> str:
        payload = json.dumps(
            {
                "snapshot_id": self.snapshot_id,
                "snapshot_version": self.snapshot_version,
                "feature_mapping_version": self.feature_mapping_version,
                "source_description": self.source_description,
                "records": [
                    record.model_dump(mode="json")
                    for record in sorted(self.records, key=lambda item: item.viewer_id)
                ],
            },
            sort_keys=True,
            separators=(",", ":"),
        ).encode()
        return hashlib.sha256(payload).hexdigest()


class ScenarioVariant(BaseModel):
    model_config = {"frozen": True, "extra": "forbid"}

    variant_id: str = Field(min_length=1)
    label: str = Field(min_length=1)
    creator_json: str = Field(min_length=2)
    content_json: str = Field(min_length=2)
    product_json: str = Field(min_length=2)
    exposure_platform: Platform | None = None
    platform_match_by_viewer: tuple[tuple[str, float], ...] = ()
    q_0_by_viewer: tuple[tuple[str, float], ...] = ()
    declared_changed_fields: tuple[str, ...] = ()

    @model_validator(mode="before")
    @classmethod
    def snapshot_entities(cls, value):
        if not isinstance(value, dict):
            return value
        data = dict(value)
        for name in ("creator", "content", "product"):
            json_name = f"{name}_json"
            if name not in data:
                continue
            if json_name in data:
                raise ValueError(f"provide {name} or {json_name}, not both")
            entity = data.pop(name)
            if hasattr(entity, "model_dump"):
                entity = entity.model_dump(mode="json")
            data[json_name] = json.dumps(entity, sort_keys=True, separators=(",", ":"))
        return data

    @property
    def creator(self) -> Creator:
        return Creator.model_validate_json(self.creator_json)

    @property
    def content(self) -> ContentItem:
        return ContentItem.model_validate_json(self.content_json)

    @property
    def product(self) -> Product:
        return Product.model_validate_json(self.product_json)

    @model_validator(mode="after")
    def validate_entity_snapshots(self) -> "ScenarioVariant":
        for field_name, entity in (
            ("creator_json", self.creator),
            ("content_json", self.content),
            ("product_json", self.product),
        ):
            canonical = json.dumps(
                entity.model_dump(mode="json"), sort_keys=True, separators=(",", ":")
            )
            object.__setattr__(self, field_name, canonical)
        return self

    @field_validator("platform_match_by_viewer", "q_0_by_viewer")
    @classmethod
    def stable_override_order(cls, value: tuple[tuple[str, float], ...]):
        return tuple(sorted(value))

    @model_validator(mode="after")
    def validate_viewer_overrides(self) -> "ScenarioVariant":
        for name, pairs in (
            ("platform_match_by_viewer", self.platform_match_by_viewer),
            ("q_0_by_viewer", self.q_0_by_viewer),
        ):
            ids = [viewer_id for viewer_id, _ in pairs]
            if len(ids) != len(set(ids)):
                raise ValueError(f"{name} must not contain duplicate viewer IDs")
        for _, value in self.platform_match_by_viewer:
            if not 0.0 <= value <= 1.0:
                raise ValueError("platform match overrides must be in [0, 1]")
        for _, value in self.q_0_by_viewer:
            if not 0.0 <= value <= 1.0:
                raise ValueError("q_0 overrides must be in [0, 1]")
        return self


SegmentField = Literal[
    "age", "city_type", "state_or_region", "preferred_language", "price_sensitivity",
    "shopping_frequency", "purchase_research_habit", "discount_responsiveness",
    "category_involvement", "interests", "product_preferences", "understood_languages",
]


class SegmentDefinition(BaseModel):
    model_config = {"frozen": True, "extra": "forbid", "allow_inf_nan": False}

    segment_id: str = Field(min_length=1)
    label: str = Field(min_length=1)
    field: SegmentField
    operator: Literal["eq", "ge", "lt", "in", "contains_any", "contains_all"]
    value: str | int | float | tuple[str, ...]
    negate: bool = False
    version: str = Field(min_length=1)

    @model_validator(mode="before")
    @classmethod
    def reject_boolean_thresholds(cls, value):
        if isinstance(value, dict) and isinstance(value.get("value"), bool):
            raise ValueError("boolean values are not valid segment thresholds")
        return value

    @model_validator(mode="after")
    def validate_operator_value(self) -> "SegmentDefinition":
        numeric_fields = {"age", "price_sensitivity", "discount_responsiveness", "category_involvement"}
        if self.operator in {"ge", "lt"}:
            if self.field not in numeric_fields:
                raise ValueError("ge and lt operators are only valid for numeric segment fields")
            if not isinstance(self.value, (int, float)) or isinstance(self.value, bool):
                raise ValueError("ge and lt segment operators require a numeric value")
        collection_fields = {"interests", "product_preferences", "understood_languages"}
        if self.operator in {"contains_any", "contains_all"}:
            if not isinstance(self.value, tuple) or self.field not in collection_fields:
                raise ValueError("contains_any/contains_all require a collection field and tuple of strings")
        elif self.operator == "in":
            if not isinstance(self.value, tuple) or self.field in numeric_fields | collection_fields:
                raise ValueError("in requires a tuple of strings and a scalar categorical field")
        elif self.field in numeric_fields:
            if not isinstance(self.value, (int, float)) or isinstance(self.value, bool):
                raise ValueError("numeric segment fields require a numeric value")
        elif not isinstance(self.value, str):
            raise ValueError("categorical segment fields require a string value")
        return self


class ExperimentDefinition(BaseModel):
    model_config = {"frozen": True, "extra": "forbid"}

    experiment_id: str = Field(min_length=1)
    version: str = Field(min_length=1)
    viewer_snapshot: ViewerInputSnapshot
    variants: tuple[ScenarioVariant, ...] = Field(min_length=1)
    parameter_set_id: str = Field(min_length=1)
    master_seed: int
    replicate_count: int = Field(default=1, ge=1)
    small_segment_threshold: int | None = Field(default=None, ge=1)
    baseline_variant_id: str = Field(min_length=1)
    segments: tuple[SegmentDefinition, ...] = ()
    randomization_policy_version: Literal["crn-v1"]

    @model_validator(mode="after")
    def validate_variants(self) -> "ExperimentDefinition":
        ids = [variant.variant_id for variant in self.variants]
        if len(ids) != len(set(ids)):
            raise ValueError("variant IDs must be unique")
        if self.baseline_variant_id not in ids:
            raise ValueError("baseline_variant_id must reference a variant")
        if any(":" in value or "->" in value for value in ids):
            raise ValueError("variant IDs must not contain ':' or '->'")
        segment_ids = [segment.segment_id for segment in self.segments]
        if len(segment_ids) != len(set(segment_ids)):
            raise ValueError("segment IDs must be unique")
        if "all" in segment_ids:
            raise ValueError("segment ID 'all' is reserved for the full selected audience")
        if any(":" in value or "->" in value for value in segment_ids):
            raise ValueError("segment IDs must not contain ':' or '->'")
        baseline = next(v for v in self.variants if v.variant_id == self.baseline_variant_id)
        baseline_product_identity = (
            baseline.product.product_id,
            baseline.product.brand_id,
            baseline.product.category,
            baseline.product.product_value,
        )
        viewer_ids = {record.viewer_id for record in self.viewer_snapshot.records}
        for variant in self.variants:
            product_identity = (
                variant.product.product_id,
                variant.product.brand_id,
                variant.product.category,
                variant.product.product_value,
            )
            if product_identity != baseline_product_identity:
                supplied_q0 = {viewer_id for viewer_id, _ in variant.q_0_by_viewer}
                if supplied_q0 != viewer_ids:
                    raise ValueError(
                        f"product-changing variant {variant.variant_id!r} must supply q_0 "
                        "for every viewer in the frozen snapshot"
                    )
        return self


__all__ = [
    "ExperimentDefinition", "ScenarioVariant", "SegmentDefinition",
    "ViewerInputRecord", "ViewerInputSnapshot",
]
