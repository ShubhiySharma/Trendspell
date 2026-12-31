from pydantic import BaseModel, Field, model_validator

from .creator import Creator
from .viewer import Viewer


class AffinityRelationship(BaseModel):
    model_config = {"extra": "forbid"}

    creator_id: str = Field(pattern=r"^C\d{3,}$")
    viewer_id: str = Field(pattern=r"^V\d{3,}$")
    niche_relevance: float = Field(ge=0.0, le=1.0)
    language_compatibility: float = Field(ge=0.0, le=1.0)
    shared_interest_similarity: float = Field(ge=0.0, le=1.0)
    format_compatibility: float = Field(ge=0.0, le=1.0)
    affinity_score: float = Field(ge=0.0, le=1.0)


class Population(BaseModel):
    model_config = {"extra": "forbid"}

    creators: list[Creator]
    viewers: list[Viewer]
    relationships: list[AffinityRelationship]

    @model_validator(mode="after")
    def validate_population(self) -> "Population":
        creator_ids = {c.creator_id for c in self.creators}
        viewer_ids = {v.viewer_id for v in self.viewers}
        if len(creator_ids) != len(self.creators):
            raise ValueError("creator identifiers must be unique")
        if len(viewer_ids) != len(self.viewers):
            raise ValueError("viewer identifiers must be unique")
        for relationship in self.relationships:
            if relationship.creator_id not in creator_ids:
                raise ValueError("relationship references unknown creator")
            if relationship.viewer_id not in viewer_ids:
                raise ValueError("relationship references unknown viewer")
        return self
