# Trendspell Phase 4.4 — Pilot Validation and Analysis Plan (Draft)

**Status:** analysis plan only; no pilot executed, no responses inspected, and no psychometric or behavioral result exists. This plan must be finalized against ethics approval and the frozen instrument version before data collection.

The active v0.3 instrument distinguishes BASE26 baseline stated purchase likelihood from external Phase 2 `q_0`, POST11 post-exposure stated purchase intention, simulated conditional `q_delta`, and actual purchase (not measured here). No questionnaire response is automatically mapped to `q_0`; `q_delta` has no individual observed causal label.

## 1. Decision framework

Separate five questions: (1) item comprehension, (2) operational completeness, (3) measurement quality, (4) randomized implementation, and (5) whether the intended outcomes/features vary enough to support a later estimand. Passing one does not imply the others. Do not use pilot data to label the instrument “validated” or Phase 2 “calibrated.”

## 2. Data and flow checks

Report counts at each stage: invited/contacted (if available), screened, eligible, consented, randomized, rendered, completed, and followed up. Show counts by language, platform stratum, recruitment source and arm. Summarize missingness by item/reason and by assignment; distinguish not presented, “prefer not,” “not enough information,” dropout, render failure and event-log failure. Verify IDs, timestamp order, assignment integrity, duplicate rules and schema version. Keep a participant flow diagram and a version/change log.

## 3. Instrument checks

- **Cognitive:** categorize comprehension/recall/judgment/response-option problems from interviews; preserve quotations only under consent and privacy review. Record decision and item version.
- **Feasibility:** distribution of completion time and abandonment; item missingness; mobile/accessibility usability; event logging completeness; response option use and floor/ceiling. Treat thresholds as preregistered operational criteria, not discovered after looking at results.
- **Reliability:** for a multi-item construct only after confirming it is intended to be unidimensional, report item distributions, inter-item relationships and an appropriate reliability estimate with uncertainty. Alpha alone is not validity; with 60–90 people, reliability estimates may be imprecise. Do not delete items solely to maximize alpha.
- **Construct validity:** pilot may reveal grossly incoherent items and inform a larger study. Do not claim confirmatory factor validity, cross-language invariance, discriminant validity, or scale validation from small language cells. Plan the required factor/ordinal measurement design and sample size separately.
- **Scale candidates:** report the published measure’s exact source/version, adaptation, language process, permission status, scoring and deviations. Do not combine Ohanian source credibility with pre-existing named creator trust; do not call price consciousness affordability; do not call stated intention purchase.

## 4. Randomization and stimulus checks

Reconstruct assignment from the saved list/seed metadata and verify exactly one arm per participant, no reassignment, and intended allocation within blocks. Summarize baseline covariates by arm; do not use significance tests as a pass/fail test of randomization. Check render/action opportunity equivalence, creator/stimulus version and technical failure by arm. Report perceived-style responses and content differences descriptively. If one script differs in runtime, clarity or claims, document the treatment package; do not conclude only “style” changed.

## 5. Outcomes and variation

Report observed ranges and counts for attention proxy components, any-action event and each raw action, ordinal consideration, stated-intention response, relevance/trust ratings and every planned predictor. For binary outcomes, give event and non-event counts by arm and overall. Mark zero/rare events, separation, empty cells and near-constant features. For price/affordability coefficients, the fictional single price has no identifying variation and yields no coefficient estimate.

Primary randomized pilot contrasts are descriptive feasibility results. If shown, present risk/mean differences and uncertainty without effectiveness claims. No inferential result can turn an unvalidated outcome or convenience sample into evidence of population-level behavior.

## 6. Missingness and sensitivity

Describe missingness and technical reasons first. Compare completion/missingness by arm and baseline strata. No post-exposure missing answer is coded as “no.” Predefine any sensitivity analyses (e.g., complete-case versus justified imputation for baseline covariates, best/worst bounds for outcome nonresponse); do not select one based on favorable results. Optional follow-up and receipt provision are self-selected and not representative of all participants.

## 7. Collinearity and identifiability review

Before modeling, inspect ranges, cross-tabs/correlations, design matrix rank/condition, sparse cells, creator/product level counts, and overlap of assigned conditions with measured features. Map each candidate coefficient to an observed outcome and correct feature unit/timing. Do not fit a 47-term model to the pilot. Where style assignment co-varies with usefulness, quality, entertainment, CTA, creator or disclosure, only the bundled treatment contrast is supported. Where a feature has no variation (platform, price, discount, creator-product fit), mark its term unidentifiable in this pilot.

`q_R`, `q_T`, `q_F` require compatible observed criteria before using them as first-stage outcomes. `q_delta` is not an individual label; an average randomized intention contrast is a different estimand. Model restructuring is a design-review deliverable, not an unreported pilot workaround.

## 8. Pilot outputs and gates

Produce a dated report with instrument versions, recruitment flow, data-quality findings, item-level missingness/ranges, randomization and technical checks, event prevalence, measurement evidence limits, feature support matrix, and protocol changes. Use status labels: `not assessed`, `feasible with caveat`, `revise`, `blocked`, `requires larger study`; do not use “validated” for a feasibility pilot alone.

Advance to main-study sample-size planning only if consent, assignment, data provenance, event logging, treatment integrity and primary outcome definition work. Revise or stop if the outcome is not observable, opportunity differs, critical items are misunderstood, there are no events/variation, or design cannot separate the intended factors. No numerical pass thresholds are fixed here because they depend on technical setup and primary estimand.

## 9. No-results declaration

This plan was prepared without participant data. It contains no reliability coefficients, factor results, treatment effects, event rates, sample-size justification for a main study, or claims that any instrument has passed validation.

## 10. Decision update for outcome and arm analyses

The randomized exposure feasibility pilot has four participant-level arms (matched neutral control, educational, first-person-story-form, promotional); assignment occurs after baseline and is not repeated within participant. POST10 consists of five ordered rating categories plus a separate nominal “Not enough information” state. Report the six response-state distribution, refusal and missingness rates by assigned arm; do not dichotomize. BASE27/POST10 are linked baseline/post responses. Pilot contrasts are descriptive feasibility summaries, not confirmatory effects. For the later main study, the predeclared primary model/contrast and missing-data assumptions in the current Phase 4.5 protocol govern; do not infer them from pilot significance tests.

QVE is a binary text-card proxy among successful content renders, not cognitive attention. POST02–07 are separate ordinal content-arm responses; POST06 is sincerity, not a validated comprehensive trustworthiness score. POST19 is the only current subjective affordability response; BASE28 is deferred. POST12 is event-derived from the common action screen. BASE26/POST11 are stated likelihood, not actual purchase, not automatically `q_0`, and not an individual `q_delta`. Preserve assignment and response-status flow; QVE-conditioned/action analyses are secondary and selected.

Report randomized assignment contrasts as arm-level average differences. Do not attribute an individual participant’s intention change to exposure. Any test of stimulus variation is a bundled-package comparison unless creator, product, offer, language, format, duration, action opportunity and notice are held constant and only a defined component is varied. Keep source credibility (creator), participant×creator relational trust, and message response as separate records.
