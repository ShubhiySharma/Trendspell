from pydantic import BaseModel, Field


class BehaviouralFeatures(BaseModel):
    model_config = {"extra": "forbid", "allow_inf_nan": False}

    topic_need_match: float = Field(ge=0.0, le=1.0)
    language_match: float = Field(ge=0.0, le=1.0)
    format_match: float = Field(ge=0.0, le=1.0)
    relevance_raw: float = Field(ge=0.0, le=1.0)
    platform_match: float = Field(ge=0.0, le=1.0)
    exposure_intensity: float = Field(ge=0.0, le=1.0)
    creator_product_fit: float = Field(ge=0.0, le=1.0)
    disclosure_clarity: float = Field(ge=0.0, le=1.0)
    item_clarity: float = Field(ge=0.0, le=1.0)
    usefulness: float = Field(ge=0.0, le=1.0)
    quality: float = Field(ge=0.0, le=1.0)
    entertainment: float = Field(ge=0.0, le=1.0)
    involvement: float = Field(ge=0.0, le=1.0)
    brand_familiarity: float = Field(ge=0.0, le=1.0)
    purchase_research_habit: float = Field(ge=0.0, le=1.0)
    perceived_risk: float = Field(ge=0.0, le=1.0)
    product_value: float = Field(ge=0.0, le=1.0)
    social_engagement_propensity: float = Field(ge=0.0, le=1.0)
    call_to_action: float = Field(ge=0.0, le=1.0)
    promotion_irritation: float = Field(ge=0.0, le=1.0)
    category_budget_inr: float = Field(ge=0.0)
    net_price_inr: float = Field(ge=0.0)
    discount_fraction: float = Field(ge=0.0, le=1.0)
    price_budget_ratio: float = Field(ge=0.0)


class BehaviouralProbabilities(BaseModel):
    model_config = {"extra": "forbid", "allow_inf_nan": False}

    attention: float = Field(ge=0.0, le=1.0)
    relevance: float = Field(ge=0.0, le=1.0)
    trust: float = Field(ge=0.0, le=1.0)
    affordability: float = Field(ge=0.0, le=1.0)
    consideration_given_attention: float = Field(ge=0.0, le=1.0)
    consideration: float = Field(ge=0.0, le=1.0)
    attributed_intention_given_consideration: float = Field(ge=0.0, le=1.0)
    exposure_attributed_intention: float = Field(ge=0.0, le=1.0)
    total_intention: float = Field(ge=0.0, le=1.0)
    engagement_given_attention: float = Field(ge=0.0, le=1.0)
    engagement: float = Field(ge=0.0, le=1.0)


class IndividualBehaviouralResponse(BaseModel):
    model_config = {"extra": "forbid", "allow_inf_nan": False}

    scenario_id: str
    viewer_id: str
    creator_id: str
    content_id: str
    product_id: str
    parameter_set_id: str
    model_version: str
    seed: int
    features: BehaviouralFeatures
    probabilities: BehaviouralProbabilities
    baseline_intention_probability: float = Field(ge=0.0, le=1.0)
    attention: bool
    consideration: bool
    engagement: bool
    baseline_intention: bool
    exposure_attributed_intention: bool
    total_intention: bool
