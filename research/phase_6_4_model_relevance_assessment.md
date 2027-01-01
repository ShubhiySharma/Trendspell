# Phase 6.4 — Model relevance assessment

## Permitted evidential use

The Phase 6.3 result provides **exploratory construct-level evidence in a limited sense**: two same-row items are labeled as influencer credibility and purchase intention, and their numeric codes show positive ordinal association. Because scale direction is unverified, even the favorable construct relationship is not established. The result may guide future documentation and measurement review, but it is not enough to claim evidence of an association between higher perceived reliability and stronger purchase intention.

## Phase 2 mapping

| Evidence field | Nearest Phase 2 concept | Mismatch | Integration decision |
|---|---|---|---|
| MIC4 reliability-worded perception | `creator_credibility` input to conditional message-trust probability `q_T`; broadly related to trust. | MIC4 is an ordinal respondent rating; Phase 2 takes a creator-level synthetic score. No creator key, respondent×creator pairing, baseline trust, attention condition, disclosure, product fit or message-trust outcome is present. | Qualitative measurement distinction only; no parameter or feature calibration. |
| PI1 stated purchase-intention item | General intention concept; related to Phase 2 baseline/attributed intention. | One Likert-coded response, not `q_0`, conditional post-exposure intention probability, consideration event, transaction or causal exposure increment. No product key, time horizon, baseline, exposure/control or model predictors. | Cannot validate or estimate the purchase-intention branch. |
| Association between MIC4/PI1 codes | Possible relationship between credibility perception and stated intention. | Anchors/direction unresolved; sampling and row independence unresolved; no confounder fields; no design for causal effect. | Retain as a numeric-code association only. |

Even if future documentation establishes scale direction, a cross-sectional association from this file cannot be used as a Phase 2 beta coefficient. The current `beta_tc` has a specific conditional probability outcome and creator-level input; the current intention betas govern an exposure-attributed conditional transition. Neither matches this pair of survey items.

## Remaining evidence requirements by purpose

| Purpose | Still required |
|---|---|
| Measurement documentation | Original response anchors, value labels, polarity/reverse-coding/scoring syntax, administered questionnaire version/language and translation/adaptation information. |
| Sampling documentation | Defined target population, geography/age, recruitment and sampling method, fieldwork dates, inclusion/exclusion and response-quality/deduplication procedure, plus respondent identifiers or an adequate independence statement. |
| Independent validation | A separate compatible sample or study, pre-specified construct measures, and reproducible validation of the item/scale relationship. The same rows used for exploration cannot independently validate a model. |
| Population representativeness | A defensible probability sample or documented weighting/coverage strategy for the exact intended population. None is available in this deposit. |
| Parameter estimation | Exact Phase 2 predictor/outcome definitions, compatible unit and conditioning, all necessary covariates, exposure/baseline/consideration where applicable, design sufficient for identification, and independent evaluation. This dataset does not contain them. |

## Decision and next milestone

No defensible Phase 2 integration is available. Preserve the Phase 6.3 result as an exploratory numeric-code association and keep all parameters provisional. A documentation-only revisit is warranted only if authoritative measurement/sampling materials become accessible through the public record. No recruitment, outreach, restricted-data access, or calibration is recommended or initiated here.
