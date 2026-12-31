import random

from ..models.viewer import Viewer
from .distributions import (
    AGE_DISTRIBUTION,
    CITY_DISTRIBUTION,
    INTERESTS,
    LANGUAGE_DISTRIBUTION,
    LANGUAGES,
    PRODUCT_PREFERENCES,
    REGIONS,
)
from .sampling import stratified_sample, weighted_choice


CONTENT_FORMATS = ("Reels", "Short videos", "Long-form video", "Stories", "Posts")
SHOPPING_FREQUENCY = ("Rare", "Monthly", "Weekly", "Frequent")
RESEARCH_HABIT = ("Low", "Medium", "High")


def generate_viewers(count: int, seed: int = 42) -> list[Viewer]:
    if count < 0:
        raise ValueError("count must be non-negative")
    rng = random.Random(seed)

    city_types = stratified_sample(
        list(CITY_DISTRIBUTION),
        count,
        CITY_DISTRIBUTION,
        rng,
    )
    ages = stratified_sample(
        list(AGE_DISTRIBUTION),
        count,
        AGE_DISTRIBUTION,
        rng,
    )
    ages = [int(age) for age in ages]

    viewers: list[Viewer] = []
    for index, (city_type, age) in enumerate(zip(city_types, ages), start=1):
        city, state = rng.choice(REGIONS[city_type])

        preferred_language = weighted_choice(
            list(LANGUAGE_DISTRIBUTION),
            list(LANGUAGE_DISTRIBUTION.values()),
            rng,
        )
        understood = [preferred_language]
        if preferred_language != "English" and rng.random() < 0.70:
            understood.append("English")
        if preferred_language not in ("Hindi", "Hinglish") and rng.random() < 0.25:
            understood.append("Hindi")
        if preferred_language not in ("Hindi", "English", "Hinglish"):
            understood.append(rng.choice(("Hindi", "English", "Hinglish")))
        understood = list(dict.fromkeys(understood))

        interest_count = rng.randint(2, 5)
        interests = rng.sample(INTERESTS, k=interest_count)
        product_count = rng.randint(1, 3)
        product_preferences = rng.sample(PRODUCT_PREFERENCES, k=product_count)
        format_count = rng.randint(1, 3)
        content_formats = rng.sample(CONTENT_FORMATS, k=format_count)

        # This is an explicitly provisional, individual discretionary budget
        # distribution (INR/month), not a household-expenditure statistic.
        monthly_budget = round(rng.triangular(500, 15000, 2500), 2)
        price_sensitivity = round(rng.uniform(0.25, 0.95), 3)
        creator_trust = round(rng.uniform(0.15, 0.90), 3)
        ad_tolerance = round(rng.uniform(0.10, 0.85), 3)
        discount_responsiveness = round(rng.uniform(0.20, 0.95), 3)

        viewers.append(Viewer(
            viewer_id=f"V{index:03d}",
            age=age,
            state_or_region=f"{city}, {state}",
            city_type=city_type,
            preferred_language=preferred_language,
            understood_languages=understood,
            interests=interests,
            monthly_discretionary_budget=monthly_budget,
            price_sensitivity=price_sensitivity,
            creator_trust=creator_trust,
            ad_tolerance=ad_tolerance,
            shopping_frequency=rng.choice(SHOPPING_FREQUENCY),
            product_preferences=product_preferences,
            purchase_research_habit=rng.choice(RESEARCH_HABIT),
            discount_responsiveness=discount_responsiveness,
            content_format_preferences=content_formats,
        ))
    return viewers
