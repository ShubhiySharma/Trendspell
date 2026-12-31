from typing import Literal

from pydantic import BaseModel, Field, field_validator, model_validator


FollowerRange = Literal["Nano", "Micro", "Mid-tier", "Macro"]
CreatorNiche = Literal["Skincare", "Beauty", "Personal care", "Lifestyle"]
Platform = Literal["Instagram", "YouTube"]
Language = Literal[
    "Hindi", "English", "Hinglish", "Tamil", "Telugu", "Bengali",
    "Marathi", "Kannada", "Malayalam", "Gujarati", "Bhojpuri",
]
ContentFormat = Literal["Reels", "Short videos", "Long-form video", "Stories", "Posts"]
ContentStyle = Literal["Educational", "Entertainment", "Review", "Routine", "Vlog"]


class Creator(BaseModel):
    model_config = {"extra": "forbid"}

    creator_id: str = Field(pattern=r"^C\d{3,}$")
    niche: CreatorNiche
    sub_niche: str = Field(min_length=1)
    platform: Platform
    follower_range: FollowerRange
    content_languages: list[Language] = Field(min_length=1)
    primary_language: Language
    content_style: ContentStyle
    content_formats: list[ContentFormat] = Field(min_length=1)
    sponsorship_frequency: Literal["Rare", "Occasional", "Regular"]
    audience_age_range: tuple[int, int]
    audience_location_type: Literal["Tier 1", "Tier 2", "Tier 3", "Rural", "Mixed"]
    audience_interests: list[str] = Field(min_length=1)
    credibility_score: float = Field(ge=0.0, le=1.0)
    authenticity_score: float = Field(ge=0.0, le=1.0)
    brand_category_fit: dict[str, float]

    @field_validator("content_languages", "content_formats", "audience_interests")
    @classmethod
    def unique_values(cls, values: list[str]) -> list[str]:
        if len(values) != len(set(values)):
            raise ValueError("list values must be unique")
        return values

    @model_validator(mode="after")
    def validate_relationships(self) -> "Creator":
        low, high = self.audience_age_range
        if low < 18 or high > 25 or low > high:
            raise ValueError("audience age range must be within 18-25")
        if self.primary_language not in self.content_languages:
            raise ValueError("primary_language must appear in content_languages")
        for name, score in self.brand_category_fit.items():
            if not 0.0 <= score <= 1.0:
                raise ValueError(f"brand_category_fit[{name}] must be between 0 and 1")
        return self

