from pydantic import BaseModel, Field


class BehaviouralPopulationSummary(BaseModel):
    model_config = {"extra": "forbid"}

    viewer_count: int = Field(ge=0)
    attention_rate_sampled: float = Field(ge=0.0, le=1.0)
    attention_probability_expected: float = Field(ge=0.0, le=1.0)
    average_relevance_probability: float = Field(ge=0.0, le=1.0)
    average_trust_probability: float = Field(ge=0.0, le=1.0)
    average_affordability_probability: float = Field(ge=0.0, le=1.0)
    consideration_rate_sampled: float = Field(ge=0.0, le=1.0)
    consideration_probability_expected: float = Field(ge=0.0, le=1.0)
    engagement_rate_sampled: float = Field(ge=0.0, le=1.0)
    engagement_probability_expected: float = Field(ge=0.0, le=1.0)
    baseline_intention_rate_sampled: float = Field(ge=0.0, le=1.0)
    baseline_intention_probability_expected: float = Field(ge=0.0, le=1.0)
    exposure_attributed_intention_rate_sampled: float = Field(ge=0.0, le=1.0)
    exposure_attributed_intention_probability_expected: float = Field(ge=0.0, le=1.0)
    total_intention_rate_sampled: float = Field(ge=0.0, le=1.0)
    total_intention_probability_expected: float = Field(ge=0.0, le=1.0)
