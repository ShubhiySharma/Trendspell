from pydantic import BaseModel, Field, field_validator, model_validator

from .creator import ContentFormat, Language


class ContentItem(BaseModel):
    model_config = {"extra": "forbid", "allow_inf_nan": False}

    content_id: str = Field(min_length=1)
    format: ContentFormat
    languages: list[Language] = Field(min_length=1)
    topic_terms: list[str] = Field(min_length=1)
    exposure_opportunity: bool
    exposure_intensity: float = Field(ge=0.0, le=1.0)
    sponsored: bool
    disclosure_clarity: float = Field(ge=0.0, le=1.0)
    usefulness: float = Field(ge=0.0, le=1.0)
    clarity: float = Field(ge=0.0, le=1.0)
    quality: float = Field(ge=0.0, le=1.0)
    entertainment: float = Field(ge=0.0, le=1.0)
    call_to_action: float = Field(ge=0.0, le=1.0)
    promotion_irritation: float = Field(ge=0.0, le=1.0)

    @field_validator("content_id")
    @classmethod
    def content_id_not_blank(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("content_id must not be blank")
        return value

    @field_validator("topic_terms")
    @classmethod
    def topic_terms_not_blank(cls, values: list[str]) -> list[str]:
        if any(not value.strip() for value in values):
            raise ValueError("topic_terms must not contain blank values")
        return values


class Product(BaseModel):
    model_config = {"extra": "forbid", "allow_inf_nan": False}

    product_id: str = Field(min_length=1)
    brand_id: str = Field(min_length=1)
    category: str = Field(min_length=1)
    price_inr: float = Field(ge=0.0)
    discount_inr: float = Field(ge=0.0)
    product_value: float = Field(ge=0.0, le=1.0)

    @field_validator("product_id", "brand_id", "category")
    @classmethod
    def identifiers_not_blank(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("identifiers and category must not be blank")
        return value

    @property
    def net_price_inr(self) -> float:
        return self.price_inr - self.discount_inr

    @property
    def discount_fraction(self) -> float:
        return self.discount_inr / self.price_inr if self.price_inr > 0 else 0.0

    @model_validator(mode="after")
    def validate_discount(self) -> "Product":
        if self.discount_inr > self.price_inr:
            raise ValueError("discount_inr must not exceed price_inr")
        return self
