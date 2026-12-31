"""Provisional distributions for Phase 1.

These values are assumptions for generating an engineering test population.
They are not estimates of, or claims about, the Indian population.
"""

LANGUAGES = (
    "Hindi", "English", "Hinglish", "Tamil", "Telugu", "Bengali",
    "Marathi", "Kannada", "Malayalam", "Gujarati", "Bhojpuri",
)

NICHE_DISTRIBUTION = {
    "Skincare": 0.30,
    "Beauty": 0.28,
    "Personal care": 0.20,
    "Lifestyle": 0.22,
}

PLATFORM_DISTRIBUTION = {
    "Instagram": 0.60,
    "YouTube": 0.40,
}

CITY_DISTRIBUTION = {
    "Tier 1": 0.30,
    "Tier 2": 0.30,
    "Tier 3": 0.25,
    "Rural": 0.15,
}

AGE_DISTRIBUTION = {
    str(age): 1.0 / 8 for age in range(18, 26)
}

LANGUAGE_DISTRIBUTION = {
    "Hindi": 0.18,
    "English": 0.16,
    "Hinglish": 0.22,
    "Tamil": 0.08,
    "Telugu": 0.07,
    "Bengali": 0.07,
    "Marathi": 0.07,
    "Kannada": 0.05,
    "Malayalam": 0.04,
    "Gujarati": 0.04,
    "Bhojpuri": 0.02,
}

REGIONS = {
    "Tier 1": (
        ("Delhi", "Delhi"), ("Mumbai", "Maharashtra"),
        ("Bengaluru", "Karnataka"), ("Chennai", "Tamil Nadu"),
        ("Hyderabad", "Telangana"), ("Kolkata", "West Bengal"),
    ),
    "Tier 2": (
        ("Lucknow", "Uttar Pradesh"), ("Jaipur", "Rajasthan"),
        ("Ahmedabad", "Gujarat"), ("Pune", "Maharashtra"),
        ("Coimbatore", "Tamil Nadu"), ("Patna", "Bihar"),
        ("Indore", "Madhya Pradesh"), ("Bhopal", "Madhya Pradesh"),
    ),
    "Tier 3": (
        ("Mysuru", "Karnataka"), ("Kota", "Rajasthan"),
        ("Surat", "Gujarat"), ("Varanasi", "Uttar Pradesh"),
        ("Visakhapatnam", "Andhra Pradesh"), ("Guwahati", "Assam"),
    ),
    "Rural": (
        ("Northern region", "Uttar Pradesh"),
        ("Western region", "Maharashtra"),
        ("Central region", "Madhya Pradesh"),
        ("Eastern region", "West Bengal"),
        ("Southern region", "Tamil Nadu"),
    ),
}

SUB_NICHES = {
    "Skincare": ("Acne care", "Sensitive skin", "Sun care", "K-beauty inspired", "Natural skincare"),
    "Beauty": ("Makeup", "Minimal makeup", "Bridal beauty", "Colour cosmetics", "Hair beauty"),
    "Personal care": ("Haircare", "Oral care", "Body care", "Men's grooming", "Hygiene"),
    "Lifestyle": ("Fashion", "Daily routines", "Budget shopping", "Wellness", "Student lifestyle"),
}

INTERESTS = (
    "Skincare", "Beauty", "Personal care", "Haircare", "Makeup",
    "Fashion", "Fitness", "Wellness", "Nutrition", "Shopping",
    "Budget deals", "Travel", "Cooking", "Technology", "Entertainment",
)

PRODUCT_PREFERENCES = (
    "Skincare", "Beauty", "Personal care", "Haircare", "Fashion",
    "Wellness", "Nutrition", "Technology",
)

AFFINITY_WEIGHTS = {
    "niche_relevance": 0.35,
    "language_compatibility": 0.25,
    "shared_interest_similarity": 0.25,
    "format_compatibility": 0.15,
}

