from pydantic import BaseModel, Field

from .content import ContentItem, Product
from .creator import Creator
from .viewer import Viewer


class BehaviouralSimulationInputs(BaseModel):
    model_config = {"extra": "forbid", "allow_inf_nan": False}

    scenario_id: str = Field(min_length=1)
    viewer: Viewer
    creator: Creator
    content: ContentItem
    product: Product
    platform_match: float = Field(ge=0.0, le=1.0)
    category_involvement: float = Field(ge=0.0, le=1.0)
    perceived_risk: float = Field(ge=0.0, le=1.0)
    brand_familiarity: float = Field(ge=0.0, le=1.0)
    social_engagement_propensity: float = Field(ge=0.0, le=1.0)
    q_0: float = Field(ge=0.0, le=1.0)
