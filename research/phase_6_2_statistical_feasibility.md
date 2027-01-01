# Phase 6.2 — Statistical feasibility

## Primary method

For MIC4 and PI1, use category-frequency tables and a **Spearman rank correlation** as the primary descriptive association summary, provided the 1–5 values are confirmed to preserve ordinal order. Spearman correlation handles ordinal ordering and tied categories without assuming equal spacing or a linear response. A cross-tabulation is an essential companion so a single coefficient does not conceal sparse or non-monotonic patterns.

No statistic has been estimated in this assessment. It defines a feasible, narrow analysis; the dataset’s source code lacks the response anchors, and uniqueness/independence are unresolved. A numerical point estimate could be calculated from the coded rows, but its favorable direction could not be interpreted until coding order is verified.

## Feasibility by method

| Method | Suitability here | Reason / limitation |
|---|---|---|
| Descriptive category counts and cross-tabulation | **Suitable first step.** | Directly summarizes the two observed item distributions and their joint pattern; does not require population claims. |
| Spearman rank correlation | **Suitable primary association summary, conditionally.** | Both fields are coded 1–5 and can be treated as ordinal if code ordering is valid. Interpretation is limited by absent anchors and row-independence uncertainty. |
| Kendall tau-b | Reasonable sensitivity summary for tied ordinal categories. | May be reported as a robustness comparison if there is a reason to check ties; it does not fix sample or measurement problems. Do not add complexity without need. |
| Pearson correlation | Not preferred. | Assumes meaningful equal intervals for item codes and can obscure ordinal structure. |
| Ordinal logistic regression | Not the primary analysis. | Could model PI1 as an ordinal outcome and MIC4 as predictor only if outcome categories and proportional-odds behavior are inspectable. No covariates exist, sample composition and dependence are unknown, and item anchors are missing. It still estimates an in-sample association, not a causal or population effect. |
| Multivariable regression | Not supported. | No measured covariates, sampling metadata or identifiers; adding variables from other sources would not create respondent-level linkage. |
| Bayesian analysis | Not warranted for the current file. | A Bayesian ordinal model would add prior and model assumptions without resolving absent anchors, sample provenance, confounding fields or possible duplicate rows. It would not produce a Phase 2 parameter. |

## Sample adequacy

The file has 202 rows, which is enough to plan a simple bivariate descriptive association. It does not establish 202 independent people. Exact category frequencies for MIC4/PI1 should be reported before inference; sparse categories may make uncertainty estimates unstable. No power statement for a population effect is warranted because the target population, sampling design, outcome prevalence and independence are unknown. The sample is far too poorly characterized for fitting or validating the 47-parameter, multistage Phase 2 model. A one-pair association is not a substitute for coefficient identification.

## Reporting requirements for a later narrow analysis

1. State the exact record/version, files, retrieval/access date and item codes.
2. Show 1–5 category counts for each item, preserving raw codes and noting absent anchors.
3. Report the cross-tabulation and Spearman rho; distinguish exploratory point estimate from uncertainty.
4. If an interval or p-value is included, state its row-independence assumptions and the unverified possibility of repeated/duplicate records. Avoid claims of representative sampling.
5. Do not adjust for nonexistent covariates, reverse-code without documentation, impute an anchor, or compute a nine-item “credibility” score as if validated.

## Phase 2 parameter restriction

No statistical method here should estimate `beta_tc` (creator-credibility effect on `q_T`) or any `beta_delta_*` (conditional exposure-attributed intention). MIC4 is a perception response, while the model input is a creator-level credibility score and the Phase 2 outcome is a probability/conditional transition. The file has neither the full predictor set nor exposure/control and baseline structure. No Phase 2 parameter was estimated.
