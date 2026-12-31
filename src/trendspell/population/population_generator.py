from ..models.population import Population
from .affinity import generate_affinity_relationships
from .creator_generator import generate_creators
from .distributions import AFFINITY_WEIGHTS
from .viewer_generator import generate_viewers


def generate_population(
    creator_count: int = 15,
    viewer_count: int = 150,
    seed: int = 42,
    affinity_weights: dict[str, float] | None = None,
) -> Population:
    creators = generate_creators(creator_count, seed)
    viewers = generate_viewers(viewer_count, seed)
    relationships = generate_affinity_relationships(
        creators,
        viewers,
        AFFINITY_WEIGHTS if affinity_weights is None else affinity_weights,
    )
    return Population(
        creators=creators,
        viewers=viewers,
        relationships=relationships,
    )
