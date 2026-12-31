# Phase 1 Assumptions

## Classification status

- **Observed:** No claim is made that these values describe real people. The language
  names and broad Indian city categories are fixed schema choices.
- **Inferred:** Relationships among creator niches, interests, languages, and formats
  are transparent modelling hypotheses.
- **Assumed:** Every numerical distribution, behavioural score, budget distribution,
  and affinity weight is provisional.

## Creator and viewer distributions

| Attribute | Status | Provisional configuration | Missing evidence |
|---|---|---|---|
| Creator niche | Assumed | 30% Skincare, 28% Beauty, 20% Personal care, 22% Lifestyle | Representative creator census |
| Creator platform | Assumed | 60% Instagram, 40% YouTube | Platform-active creator distribution |
| Creator follower range | Assumed | Nano 15%, Micro 45%, Mid-tier 30%, Macro 10% | Account-level population data |
| Viewer city type | Assumed | 30% Tier 1, 30% Tier 2, 25% Tier 3, 15% Rural | Individual-level city/region distribution |
| Viewer age | Assumed | Uniform 18–25 | Youth platform audience survey |
| Viewer language | Assumed | Explicit provisional percentages in `distributions.py` | Language-use and multilingual survey |
| Monthly discretionary budget | Assumed | INR triangular distribution from 500 to 15,000 with mode 2,500 | Individual spending survey, privacy-preserving |

The budget is monthly discretionary money available to an individual for
non-essential purchases. It is not household monthly expenditure or income.

## Behavioural attributes

Credibility, authenticity, creator trust, ad tolerance, price sensitivity,
discount responsiveness, and purchase research habits are synthetic controls.
They have no empirical estimates. Future replacement may use panel survey results,
market research, or externally validated behavioural datasets.

## Affinity weights

The assumed formula weights are:

- Niche relevance: 0.35
- Language compatibility: 0.25
- Shared interests: 0.25
- Format compatibility: 0.15

These weights are transparent modelling assumptions, not estimated coefficients.

## Future evidence

Replace these distributions with:

- Representative Indian creator and audience survey data.
- Source, collection date, and confidence level for every distribution.
- Regional and age-stratified statistics.
- Language comprehension and product-category purchase panel data.
- Validated empirical creator-viewer preference studies.
