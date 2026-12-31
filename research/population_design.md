# Population Design

## Scope

Phase 1 generates creator and viewer records plus their pairwise affinity values.
The generated population is synthetic and is not nationally representative.

## Creator schema

Creators have niche, sub-niche, platform, follower range, languages, style, formats,
sponsorship behaviour, age/location reach, interests, credibility/authenticity
scores, and brand-category fit.

Popularity is represented by follower range; credibility and authenticity are separate
0–1 attributes. Follower range is not used as a proxy for quality.

## Viewer schema

Viewers are aged 18–25 and have geographic, language, interest, budget,
shopping, trust, advertising, research, and content-format attributes.
Discretionary budget is an individual monthly value and is not household expenditure.

## Stratification

The generator uses largest-remainder allocation across configured category
distributions. This preserves target percentages when counts do not divide evenly,
while seeded shuffling makes repeated runs reproducible.

Distributions are configuration dictionaries in
`trendspell.population.distributions`, not fixed real-world estimates.

## Affinity formula

For creator `c` and viewer `v`:

`Affinity = 0.35*N + 0.25*L + 0.25*I + 0.15*F`

- `N`: niche-to-interest compatibility using Jaccard overlap with niche mappings.
- `L`: 1.0 for a primary/preferred match; 0.85 for overlap with a preferred
  secondary language; 0.75 for another understood overlap; otherwise 0.0.
- `I`: Jaccard similarity of creator audience interests and viewer interests.
- `F`: Jaccard similarity of creator and viewer content formats.

All components are normalised to the [0,1] interval. Weights must sum to one.

## Known limitations

- No national representativeness claim.
- Provisional budgets and demographics are engineering assumptions.
- Jaccard similarity ignores semantic hierarchy beyond explicit mappings.
- Creator-viewer affinity is a transparent synthetic heuristic.
- No real personal data is collected or generated.
