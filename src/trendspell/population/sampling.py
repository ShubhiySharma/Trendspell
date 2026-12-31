import math
import random
from collections import defaultdict
from collections.abc import Callable, Iterable, Sequence
from typing import TypeVar


T = TypeVar("T")


def weighted_choice(
    options: Sequence[T],
    weights: Sequence[float],
    rng: random.Random,
) -> T:
    if len(options) != len(weights):
        raise ValueError("options and weights must have equal lengths")
    if not options:
        raise ValueError("cannot sample from empty options")
    if any(weight < 0 for weight in weights):
        raise ValueError("weights must be non-negative")
    total = sum(weights)
    if not math.isclose(total, 1.0, rel_tol=0.0, abs_tol=1e-9):
        raise ValueError("weights must sum to 1")
    threshold = rng.random() * total
    cumulative = 0.0
    for option, weight in zip(options, weights):
        cumulative += weight
        if threshold < cumulative:
            return option
    return options[-1]


def stratified_sample(
    categories: Sequence[str],
    target_count: int,
    distribution: dict[str, float],
    rng: random.Random,
) -> list[str]:
    """Choose values while proportionally covering configured categories."""
    if target_count < 0:
        raise ValueError("target_count must be non-negative")
    missing = set(distribution) - set(categories)
    if missing:
        raise ValueError(f"distribution contains unknown categories: {sorted(missing)}")
    if set(distribution) != set(categories):
        raise ValueError("distribution keys must match all categories")

    weights = [distribution[c] for c in categories]
    if any(weight < 0 for weight in weights):
        raise ValueError("distribution weights must be non-negative")
    total = sum(weights)
    if not math.isclose(total, 1.0, rel_tol=0.0, abs_tol=1e-9):
        raise ValueError("distribution weights must sum to 1")

    raw = [target_count * weight for weight in weights]
    counts = [math.floor(value) for value in raw]
    remaining = target_count - sum(counts)
    ranked = sorted(
        range(len(categories)),
        key=lambda index: (-(raw[index] - counts[index]), rng.random()),
    )
    for index in ranked[:remaining]:
        counts[index] += 1

    result: list[str] = []
    for category, count in zip(categories, counts):
        result.extend([category] * count)
    rng.shuffle(result)
    return result
