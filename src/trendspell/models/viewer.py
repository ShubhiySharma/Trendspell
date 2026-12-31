from typing import Literal

from pydantic import BaseModel, Field, field_validator


Language = Literal[
    "Hindi", "English", "Hinglish", "Tamil", "Telugu", "Bengali",
    "Marathi", "Kannada", "Malayalam", "Gujarati", "Bhojpuri",
]
ContentFormat = Literal["Reels", "Short videos", "Long-form video", "Stories", "Posts"]


class Viewer(BaseModel):
    model_config = {"extra": "forbid"}

    viewer_id: str = Field(pattern=r"^V\d{3,}$")
    age: int = Field(ge=18, le=25)
    state_or_region: str = Field(min_length=1)
    city_type: Literal["Tier 1", "Tier 2", "Tier 3", "Rural"]
    preferred_language: Language
    understood_languages: list[Language] = Field(min_length=1)
    interests: list[str] = Field(min_length=1)
    monthly_discretionary_budget: float = Field(ge=0.0)
    price_sensitivity: float = Field(ge=0.0, le=1.0)
    creator_trust: float = Field(ge=0.0, le=1.0)
    ad_tolerance: float = Field(ge=0.0, le=1.0)
    shopping_frequency: Literal["Rare", "Monthly", "Weekly", "Frequent"]
    product_preferences: list[str] = Field(min_length=1)
    purchase_research_habit: Literal["Low", "Medium", "High"]
    discount_responsiveness: float = Field(ge=0.0, le=1.0)
    content_format_preferences: list[ContentFormat] = Field(min_length=1)

    @field_validator(
        "understood_languages", "interests", "product_preferences",
        "content_format_preferences",
    )
    @classmethod
    def unique_values(cls, values: list[str]) -> list[str]:
        if len(values) != len(set(values)):
            raise ValueError("list values must be unique")
        return values

    @field_validator("understood_languages")
    @classmethod
    def preferred_language_must_be_understood(cls, values: list[str], info):
        preferred = info.data.get("preferred_language")
        if preferred is not None and preferred not in values:
            raise ValueError("preferred_language must appear in understood_languages")
        return values

