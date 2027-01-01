# Phase 6.2 — Estimand specification

## Primary question

Within the 202 observed response rows in the Zenodo 16424522 questionnaire file, what is the monotonic ordinal association between the coded response to MIC4 (“The influencer projects great reliability”) and PI1 (“Likely to buy certain products because of his/her posts”)?

## Estimand and components

| Element | Specification |
|---|---|
| Target population | **Finite observed file only:** the 202 response rows in `Questionnaire Result_Amanda Najwa K.csv`. The underlying human population is undocumented, so this is not an Indian, Gen Z, beauty-buyer or 18–25 population estimand. |
| Unit | One response row. Unique-respondent status and independence cannot be verified because no respondent IDs are present. |
| Explanatory variable | MIC4, one five-category coded response item: “The influencer projects great reliability.” This is perceived reliability, a narrow facet of credibility. |
| Outcome | PI1, one five-category coded response item: “Likely to buy certain products because of his/her posts.” It is stated purchase intention. |
| Measurement scale | Recorded integer categories 1–5; response anchors and directional coding are missing. Treat as ordinal only if the 1–5 codes preserve category order. Do not assume which endpoint indicates stronger agreement without a codebook. |
| Primary statistical quantity | Spearman rank correlation (`rho`) between MIC4 and PI1 across the 202 rows, conditional on ordered coding. Report category counts and the correlation; if uncertainty intervals are presented, identify them as conditional on row independence and disclose that independence is unverified. |
| Covariates | None in the primary estimand. The CSV has no age, location, platform, exposure, creator, product, prior trust, price, involvement or other respondent covariates. |
| Missingness | The prior file-level audit found no blank cells in these item columns. This does not cover unknown exclusions before the deposited file or missingness in unrecorded variables. |

## Assumptions and bias

The analysis assumes both coded fields are ordinal and the item-to-column mapping is correct. A monotonic association does not require a linear relationship. Rows must be independent for conventional inferential uncertainty; that cannot be verified. Identical response-pattern rows could be genuine or duplicate submissions. The absence of scale anchors prevents directional interpretation and precludes treating numerical distances as equal intervals. MIC4 is one item rather than a validated latent construct. PI1 refers to stated intention without a time horizon or standardized product; it does not establish actual buying. The records do not document recruitment or population, so self-selection and coverage bias cannot be assessed and generalization is not supported.

## Interpretation boundary

This is an **associational description**, not a causal effect, treatment contrast, prediction of new respondents, or parameter of the current Phase 2 equations. A correlation would say how two coded item responses co-vary in this deposited file. It would not establish that reliability perceptions cause intention, that intention leads to purchase, or that the same relationship applies across Indian audiences, creators, platforms or beauty categories.

## Why no broader estimand is specified

No defensible population estimand for Indian consumers aged 18–25 can be defined from the dataset because age, respondent geography, recruitment frame and weighting are not documented. No conditional association adjusted for plausible confounding can be specified because those covariates are absent. No causal effect can be defined because there is no assigned exposure, comparison condition, timing or baseline. The selected finite-file estimand is intentionally narrower than a Trendspell population claim.
