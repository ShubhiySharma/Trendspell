# Phase 6.1 — Recommended evidence strategy

**Decision:** Keep all Phase 2 parameters explicitly provisional. Advance first to a bounded evidence specification and reproducible source ledger; do not begin calibration or training. Status reflects evidence checked on 31 December 2026.

## Order of work

### 1. Use public research for structure and interpretation

Maintain a source ledger with exact population, platform, item wording, sample/design, outcome, date, access and directness. Use Indian studies to define constructs and plausible moderators. Treat SEM paths and survey percentages as study-specific associations. Do not translate them into simulator beta values without matched scales, outcomes and conditioning.

Useful now: credibility/expertise and trust construct distinctions; relevance/informativeness vocabulary; beauty discovery and research context; reported role of discounts and online reviews; and potential differences by city tier and age. The Zenodo items may support exploratory item-distribution/construct checks under the prior audit’s caveats. Aggregate report comparisons are descriptive only where denominators and question definitions match.

### 2. Recheck public datasets only on evidence of actual files

For any newly visible source, verify public file access, license, questionnaire, codebook, collection dates, sample frame, sampling/weights, IDs, missingness, ethics/consent, and linked outcome definitions before analysis. Current known public/locally available survey files are not direct parameter sources. The 391-response Mendeley Instagram record and four-wave Mendeley panel need actual accessible files before their descriptions can be used analytically.

### 3. Define one estimand at a time before estimation

Do not fit all 47 beta terms because a dataset contains many rows. First choose one stage/outcome with compatible observations and predeclare target population, unit, conditioning, time window, predictors, exclusions and evaluation split. Confirm variation, event counts, cluster structure and measurement validity. If no compatible data exist, record “not estimable.”

### 4. Match methods to the evidence type

| Evidence type | Suitable method if assumptions/data fit | Boundary |
|---|---|---|
| Ordinal Likert items | Ordinal logistic/probit or item-response/factor measurement models; reliability and dimensionality checks. | A latent scale is not an event probability or direct beta without explicit mapping. |
| Binary attention, consideration or action | Logistic regression; mixed-effects logistic model when repeated viewer/content/creator/product observations are clustered. | Requires opportunity denominator, compatible outcome, enough events and appropriate design. |
| Repeated intention/attitude | Longitudinal ordinal/continuous models, latent growth or cross-lagged models only where item invariance, wave spacing, IDs and attrition are documented. | Temporal association is not causal exposure effect. Metadata describing a panel is insufficient. |
| Price/discount response | Choice/conditional logit, dose-response or price elasticity model with actual offer variation and well-defined alternatives. | Cannot infer individual budget or causal elasticity from one price per respondent or aggregate claims. |
| Randomized exposure/disclosure/content | Pre-registered treatment-effect analysis; regression adjustment or hierarchical models for repeated stimulus structure. | Identify assignment, interference and attrition; keep intention and transaction endpoints separate. |
| Small compatible studies / partial pooling | Bayesian hierarchical regression may represent uncertainty and pool across creators/items/regions with justified exchangeability. | Bayesian priors do not repair confounding, selection bias, poor measurement or absent variation. |
| Published aggregate percentages/path coefficients | Narrative synthesis or compatible meta-analysis if definitions/designs align. | Not individual-level calibration. A meta-analytic estimate is still study-level evidence. |

Use LLMs only for bounded text organization if helpful; do not fine-tune a model as a substitute for behavioral data or statistical identification.

### 5. Independent evaluation before any calibration claim

Where a genuinely compatible dataset becomes available, reserve holdouts by participant and, where possible, creator/content/product to limit leakage. Report discrimination and probability calibration (e.g., calibration plots/Brier or log loss), uncertainty intervals and subgroup performance only where cell sizes permit. Compare against simple base-rate and transparent baselines. External evaluation should use data independent of parameter fitting and avoid reusing the same study-level result as both prior and validation.

### 6. Human plausibility and empirical validation remain separate

Future human plausibility review can assess whether scenario language, content stimuli and response options make sense. It cannot validate population probabilities. Empirical validation requires compatible outcomes, approved data collection/access and an appropriate design. Existing Phase 4 plans and permission gates remain authoritative; this Phase 6.1 audit neither activates nor replaces them.

## Evidence roles

* **Model structure:** Indian and international theory/construct studies can suggest candidate variables, pathways and moderators. International findings are comparative context, not automatic Indian evidence.
* **Parameter estimation:** none of the sources audited here is presently suitable for current Phase 2 coefficient estimates. A future eligible source must match the exact predictor/outcome and conditional unit.
* **Evaluation:** local Zenodo rows may support exploratory construct checks. Aggregate PwC/Google-Kantar/Quest findings may support carefully aligned descriptive context. None evaluates all seven stages or individual predictions.
* **Qualitative interpretation:** reports and academic findings can explain plausible patterns and highlight heterogeneity without being treated as model truth.

## Recommended next milestone

**Phase 6.2 — Evidence readiness and estimand selection (planning/review only):** maintain the source inventory, inspect complete methods/data-access terms for the strongest candidate studies, then select at most one stage-specific estimand that has actual compatible data. If none does, document the minimum future evidence specification and retain all coefficients as provisional. Do not start participant recruitment, restricted data access, calibration, training or Phase 4 fieldwork under this recommendation.
