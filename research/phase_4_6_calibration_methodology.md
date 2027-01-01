# Trendspell Phase 4.6 — Calibration Methodology (Preparation Draft)

**Status:** methodology plan only. No suitable real-audience dataset has been collected or analyzed here. No coefficient is estimated, calibrated or validated by this document. Implementation of calibration code remains blocked until data suitability and model outcomes are reviewed.

**Current measurement terminology:** BASE26 is baseline stated purchase likelihood, POST11 is post-exposure stated intention, `q_0` remains an externally supplied Phase 2 scenario input, `q_delta` is a simulated conditional transition probability rather than an observed individual causal effect, and actual purchase is a separate outcome. The v0.3 instrument does not collect actual purchase or map BASE26 to `q_0`.

## 1. Entry gate

Before any calibration, require an auditable dataset with actual observations, consent/use basis, variable dictionary, instrument/stimulus versions, assignment/exposure records where causal claims are intended, outcomes with event windows, missingness reasons, enough independent participants and creator/stimulus/product levels, and frozen split/validation plan. Dataset descriptions or completed protocols are not observations.

For each target, verify that the observed outcome and timing match the equation/link and that the features have the defined units, support and variation. If q_R/q_T/q_F are observed as ordinal perceptions, choose a matching model or redefine targets before estimating. Do not convert all scales to binary after seeing results. If individual q_delta lacks a counterfactual label, model randomized population contrasts or leave it uncalibrated. Do not fit all 47 terms by default.

## 2. Analysis sequence

1. Verify provenance, consent/use limits, sample flow, duplicates, schema/version, data integrity and event ordering; preserve raw data and log transformations.
2. Summarize participant/stimulus/product clusters, recruitment, outcome prevalence, missingness, feature ranges, treatment cells and any weights.
3. Assess scale scoring, language equivalence and construct separation before regression. Report unresolved measurement errors.
4. Build a per-target identifiability table: event count, non-event count, independent cluster count, variation/overlap, collinearity, rank/separation, causal design, compatible equation terms. Freeze terms before estimation.
5. Fit a simple stage-specific reference model matching the observed target. Use logistic regression for truly binary outcomes; use ordinal/continuous models where data require. Predeclare contrasts and reference coding.
6. Use regularization only for justified prediction/collinearity aims and state its impact; do not describe regularized unstable terms as independently identified. Use hierarchical/mixed models only with sufficient clusters and design support.
7. Quantify uncertainty using methods respecting participant and crossed stimulus/creator/product clustering. Propagate first-stage uncertainty when predicted probabilities enter later stages or jointly estimate/restructure.
8. Validate using participant-grouped internal resampling and held-out creator/stimulus/product/time where transport is relevant. Keep final test data untouched until model is frozen.
9. Compare a supported empirical model with the original provisional model on exactly the same held-out target and rows. Distinguish prediction performance from causal effect estimates.
10. Publish parameter evidence status and limitations. Do not overwrite provisional parameters.

## 3. Candidate performance and uncertainty outputs

For compatible binary probability targets, report calibration-in-the-large/intercept, calibration slope/plot, Brier score and log loss with uncertainty; report discrimination only as supplementary. For randomized outcomes, report ITT contrasts, absolute percentage-point differences and relative contrasts with denominators and interval estimates. For ordinal/continuous measures, report appropriate score/likelihood and calibration diagnostics for that target. Report subgroup estimates only with counts and uncertainty. Do not equate coefficient standard errors with total uncertainty about sampling, measurement, model form or transport.

## 4. Parameter evidence classifications

Every parameter/version row must be exactly one of: `empirically_calibrated` (compatible data plus validation); `externally_informed` (source and transfer rationale recorded, not locally estimated); `provisional` (assumption/teaching value); `unidentifiable` (state why and evidence support); `removed_or_restructured` (version and reason). Record outcome definition, feature mapping/coding, estimate/interval if supported, method, data provenance, population, events/clusters, validation, approver and effective version. No unsupported value may be filled with zero or a convenient literature number.

## 5. Unresolved model issues

Before any estimates, resolve or explicitly constrain: binary-vs-ordinal targets for relevance/trust/affordability; q_delta individual attribution; respondent-by-product risk/value/affordability; respondent-by-creator trust; overlapping price terms and budget constants; relevance-weight normalization; post-treatment mediator paths; and selection induced by attention conditioning. If an equation is restructured, increment model version and keep prior model/parameter sets available for comparison.
