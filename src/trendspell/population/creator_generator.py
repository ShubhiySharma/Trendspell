import random

from ..models.creator import Creator
from .distributions import (
    LANGUAGES,
    LANGUAGE_DISTRIBUTION,
    NICHE_DISTRIBUTION,
    PLATFORM_DISTRIBUTION,
    SUB_NICHES,
)
from .sampling import stratified_sample, weighted_choice


FOLLOWER_RANGES = ("Nano", "Micro", "Mid-tier", "Macro")
FOLLOWER_DISTRIBUTION = {
    "Nano": 0.15,
    "Micro": 0.45,
    "Mid-tier": 0.30,
    "Macro": 0.10,
}
SPONSORSHIP_DISTRIBUTION = {
    "Rare": 0.35,
    "Occasional": 0.45,
    "Regular": 0.20,
}
CONTENT_STYLES = ("Educational", "Entertainment", "Review", "Routine", "Vlog")
CONTENT_FORMATS = ("Reels", "Short videos", "Long-form video", "Stories", "Posts")
AUDIENCE_LOCATIONS = ("Tier 1", "Tier 2", "Tier 3", "Rural", "Mixed")


def generate_creators(count: int, seed: int = 42) -> list[Creator]:
    if count < 0:
        raise ValueError("count must be non-negative")
    rng = random.Random(seed)

    niches = stratified_sample(
        list(NICHE_DISTRIBUTION),
        count,
        NICHE_DISTRIBUTION,
        rng,
    )
    platforms = stratified_sample(
        list(PLATFORM_DISTRIBUTION),
        count,
        PLATFORM_DISTRIBUTION,
        rng,
    )
    followers = [
        weighted_choice(
            tuple(FOLLOWER_RANGES),
            tuple(FOLLOWER_DISTRIBUTION[name] for name in FOLLOWER_RANGES),
            rng,
        )
        for _ in range(count)
    ]

    creators: list[Creator] = []
    for index, (niche, platform) in enumerate(zip(niches, platforms), start=1):
        sub_niches = SUB_NICHES[niche]
        sub_niche = rng.choice(sub_niches)

        primary_language = weighted_choice(
            tuple(LANGUAGES),
            tuple(LANGUAGE_DISTRIBUTION[language] for language in LANGUAGES),
            rng,
        )
        language_choices = [primary_language]
        for language in rng.sample(list(LANGUAGES), k=rng.randint(0, 2)):
            if language not in language_choices:
                language_choices.append(language)

        format_count = rng.randint(1, min(3, len(CONTENT_FORMATS)))
        formats = rng.sample(CONTENT_FORMATS, k=format_count)
        sponsorship = weighted_choice(
            tuple(SPONSORSHIP_DISTRIBUTION),
            tuple(SPONSORSHIP_DISTRIBUTION[name] for name in SPONSORSHIP_DISTRIBUTION),
            rng,
        )
        content_style = rng.choice(CONTENT_STYLES)

        base_age_low = rng.randint(18, 20)
        base_age_high = rng.randint(23, 25)
        if base_age_low > base_age_high:
            base_age_low, base_age_high = base_age_high, base_age_low

        niche_interests = {
            "Skincare": ["Skincare", "Beauty", "Wellness", "Personal care"],
            "Beauty": ["Beauty", "Makeup", "Fashion", "Skincare"],
            "Personal care": ["Personal care", "Haircare", "Wellness", "Budget deals"],
            "Lifestyle": ["Fashion", "Travel", "Shopping", "Entertainment", "Wellness"],
        }
        audience_interests = rng.sample(
            niche_interests[niche],
            k=rng.randint(2, len(niche_interests[niche]))
        )
        audience_location = rng.choice(AUDIENCE_LOCATIONS)

        credibility = round(rng.uniform(0.45, 0.95), 3)
        authenticity = round(rng.uniform(0.50, 0.98), 3)
        brand_category_fit = {
            niche: round(rng.uniform(0.65, 1.0), 3),
            "General lifestyle": round(rng.uniform(0.20, 0.75), 3),
        }

        creators.append(Creator(
            creator_id=f"C{index:03d}",
            niche=niche,
            sub_niche=sub_niche,
            platform=platform,
            follower_range=followers[index - 1],
            content_languages=language_choices,
            primary_language=primary_language,
            content_style=content_style,
            content_formats=formats,
            sponsorship_frequency=sponsorship,
            audience_age_range=(base_age_low, base_age_high),
            audience_location_type=audience_location,
            audience_interests=audience_interests,
            credibility_score=credibility,
            authenticity_score=authenticity,
            brand_category_fit=brand_category_fit,
        ))
    return creators
