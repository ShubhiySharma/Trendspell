# Phase 5 Model Training and Evaluation Strategy

## Five different activities

| Activity | What is learned | Data needed | What it does not mean |
|---|---|---|---|
| Train a tabular synthetic-data generator | A model of joint feature distributions in source records | Lawfully usable respondent/household rows with compatible target population, adequate fields and data-use basis | Does not estimate Phase 2 response probabilities or validate simulated decisions. Synthetic output is not automatically representative or private. |
| Estimate behavioural parameters | Coefficients/feature weights for a specified equation and outcome | Linked, compatible predictors and outcomes; variation, design and enough events/clusters; known measurement | Not equivalent to fitting a general classifier, nor to copying published SEM paths. |
| Train a predictive model | A mapping from measured input features to a defined outcome | Labeled development observations and deployment-like target population | Does not establish causal effects or identify the current equation coefficients unless the model and estimand match. |
| Use research for priors/constraints | Plausible signs, ranges, scale choices or construct restrictions | Relevant, transparent studies with compatible constructs and populations | A prior is not an empirical estimate from Trendspell’s target sample; must be labeled and sensitivity-tested. |
| Evaluate against held-out observations | Generalization/calibration or predictive error on unused real observations | A suitable independent or pre-reserved sample with compatible outcome definitions | Reusing training data or comparing to aggregate unrelated measures is not independent validation. |

## Current status

The Phase 1–3 system is an implemented prototype with deterministic/reproducible experiment capability. Phase 2 parameter values remain provisional. The open files audited in Phase 4 do not provide compatible observations for direct estimation of any of the 47 betas. Public population surveys can support separate population margins and contextual constraints but not behavioural calibration. No model training or evaluation has taken place in this Phase 5 planning work.

## Recommended sequence

1. **Freeze an estimand before choosing an estimator.** Pick one stage/outcome, target population, unit, time window and feature set. Do not attempt all 47 betas in one initial fit.
2. **Lock a source and provenance manifest.** Record dataset version, collection dates, extraction/filter logic, exact variable names/codings, weights/design, missingness, allowed use, file checksums and derivation code. Never check restricted/raw observations into the repository.
3. **Separate development from evaluation at the correct level.** If multiple rows per participant, creator, content or product exist, split by the relevant entity or time so the same cluster does not leak across train and test. Prefer held-out creators/items or a later time/cohort where transport is the claim. Keep a predeclared independent source or cohort untouched when feasible.
4. **Use survey design correctly.** Apply supplied weights for population-targeted estimates and account for strata, clusters and repeated observations. Report unweighted sample counts alongside weighted results. Do not treat weights as extra independent observations.
5. **Fit a simple, stage-specific baseline first.** Consider regularized logistic/ordinal models only when the outcome scale and event definition match. Compare only pre-specified alternatives. Do not add hierarchical complexity unless there are enough independently sampled clusters and evidence it is needed.
6. **Check identification and measurement before coefficients.** Inspect predictor overlap, sparse cells, missingness, separation, event counts, cluster counts and measurement reliability. If identification fails, simplify the target or collect compatible data; do not fill gaps with invented coefficients.
7. **Report uncertainty and calibration separately.** Include intervals, calibration plots/scores, discrimination where relevant, subgroup performance and limits. For survey-based validation use design-aware uncertainty. A good fit to training data is not validation.
8. **Version evidence and parameter sets.** Every future fitted set records outcome definition, population, source/version, fitting code, features/codings, training/evaluation split, uncertainty, calibration and review status. Keep provisional and empirical sets distinct; do not silently overwrite scenario values.

## Leakage controls

- Reserve evaluation records before feature engineering that uses outcomes; keep the split manifest frozen and auditable.
- Group split repeated respondent, creator, item and product records when the goal is performance on new entities. If the goal is new time periods, make the split temporal.
- Fit imputers, encoders, feature selection, scaling, hyperparameters and thresholds on development data only.
- Do not use study outcomes to define a feature or subgroup and then evaluate on the same rows without nested/resampled design.
- Keep aggregate statistics from an evaluation source out of population constraints and priors if that source is intended for independent population evaluation.
- Distinguish internally held-out evaluation from independent external validation. Publish both the split logic and what remained unused.

## Parameter status and target data

No current coefficient is estimable from the reviewed evidence. See the exact groups and requirements in `research/phase_5_behavioural_evidence_strategy.md`. At minimum, attention/engagement require measured opportunity and event outcomes; trust/relevance require compatible viewer-item/creator measurements; affordability requires person-level offer/budget outcomes; consideration and attributed intention require linked conditional outcomes and baseline status. Parameters embedded as fixed scenario constants (spend share and reference/floor amounts) need their own operational definition or sensitivity analysis rather than an unsupported “fit.”

Before any empirical estimate, reserve a compatible held-out portion at participant and creator/content/product level as appropriate. If data volume cannot support both development and independent evaluation, report descriptive/exploratory estimates only and plan a later external validation cohort. The current Zenodo file is not a substitute holdout because its constructs and sampling frame do not match the model target.

## Claims ladder

1. **Research plan:** sources and method proposed; no data-derived model claim.
2. **Working implementation:** code executes reproducibly with explicit assumptions; no empirical validity implied.
3. **Exploratory evidence:** observed data summarized or related constructs examined; no validated prediction claim.
4. **Estimated model:** compatible development data fitted with uncertainty and provenance; no independent performance claim yet.
5. **Validated model:** prespecified evaluation on held-out appropriate real-world outcomes, with target and transport limits stated.

Trendspell is currently at level 2 for the engines, with Phase 5 at level 1. It has not reached levels 4 or 5 for Phase 2. Phase 4 remains in preparation and incomplete.
