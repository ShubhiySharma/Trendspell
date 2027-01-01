# Trendspell Phase 4.5 — Main Audience Study Protocol (Preparation Draft)

**Status:** protocol skeleton only. No main-study approval, recruitment, exposure or data collection has occurred. This is not a final preregistration. Do not recruit under this draft.

## 1. Objective and evidence boundary

Estimate a small set of predeclared real-audience outcomes for Indian adults 18–25 who consume beauty/skincare/personal-care creator content, with randomized content assignment and linked baseline measures. The study is not designed to calibrate all 47 Phase 2 coefficients. It will not claim national representativeness, actual conversion from intention, or an individual causal effect of exposure.

## 2. Decisions required before final protocol

1. Finalize the primary estimand and analysis (recommended: assignment-level contrast in post-exposure ordinal consideration, with baseline consideration adjustment, all randomized participants in ITT; no binary threshold). Define missing-outcome handling and smallest practically important contrast.
2. Use four arms: neutral no-content control plus educational, first-person-story-form and promotional message packages. The fictional prototype is not an authentic testimonial.
3. Real vs fictional creator/product strategy; claims substantiation, sponsorship status/disclosure, creator permission and licensing.
4. Whether the target outcome is a logged study-player action, response rating, offer choice or actual purchase. These are different endpoints.
5. Main-study language versions, population strata, recruitment sources, eligibility period, operational metro definition and inclusion/exclusion.
6. Compatible target/link for Phase 2 q_R, q_T, q_F and q_C; whether q_delta is removed/redefined or retained only as a scenario parameter.
7. Ethics approval, data controller, privacy/security/retention/deletion/withdrawal, contacts, compensation and consent texts.
8. Pilot-derived rates, variance, attrition and creator/stimulus level counts for sample-size simulation.

## 3. Candidate design once gates are resolved

Between-subject random assignment, one primary stimulus per participant, within predeclared blocks (language comprehension × stimulus block where feasible). Cross each participating creator with each style inside a block; otherwise restrict inference to the sampled stimulus. Keep product, offer, format, runtime, claim content, CTA and disclosure fixed in the style trial wherever possible. A different factor requires a separate randomized module or a declared package treatment.

Collect baseline language/platform/format use, involvement, research and price traits. If multiple creators are used, assign the creator block separately before asking familiarity/trust for that named creator; then collect product-specific baseline intention and randomize style. Capture assignment, render, viewport/playback, action opportunity, event logs, and immediate post measures. Follow-up windows (proposed 7/30 days) are not final until piloted and preregistered. Optional receipt evidence requires separate consent and a secure minimization process.

## 4. Population/recruitment

Eligible participants: adults aged 18–25, India residents, recent beauty/skincare/personal-care creator-content consumers, users of Instagram and/or YouTube, and able to understand the approved study language. Include Hindi, English and Tamil versions if translation and cognitive testing pass. Recruit through multiple college/community and online opt-in sources. Quotas create variation, not probability representativeness. Record recruitment source, language, broad geography, platform and attrition. Exclude under-18s. Do not use precise income or social handles unless independently justified and approved.

## 5. Sample-size determination

Do not carry forward 600–900 as a justified N. After feasibility pilot and a frozen primary estimand, calculate the randomized contrast precision/power using outcome prevalence or variance, chosen effect, allocation, alpha/multiplicity, expected attrition, design effect/crossed clustering and number of independent creator/stimulus levels. Use simulation for crossed or mixed designs. Prediction-model development sample needs are separate and depend on prevalence, predictor complexity and anticipated performance. If the intended effect/precision is not attainable, reduce the number of arms/estimands or recruit more; do not lower standards after looking at results.

## 6. Analysis and outcome hierarchy

Primary analysis: intention-to-treat by assigned arm, regardless of attention, with assignment denominator and technical render failures reported separately. Estimate absolute risk/mean/ordinal contrasts with uncertainty. Secondary: defined delivered-exposure and attention-conditioned pathway analyses, explicitly labeled as selected populations. Use models matching outcome scale; consider participant/creator/stimulus clustering only where cluster counts support it. Keep post-treatment perception mediators out of total-effect adjustment. Missing outcome is not a non-event. Predefine one or few primary contrasts and multiplicity approach.

Purchase intention remains stated intention. A purchase endpoint requires a separate operational definition, follow-up window, cancel/return handling and data source. No result is called real-world conversion merely because a participant selected a study-player action.

## 7. Data/privacy and provenance

Assign pseudonymous participant IDs and separate contact/compensation data. Log instrument, translation, stimulus, player, product card, assignment list, random seed custody, data dictionary, dates, eligibility, event times and missing reasons. Obtain specific consent for follow-up, receipt evidence and eye tracking. Secure storage, restricted access, retention/deletion, withdrawal process and publication/controlled sharing must be approved before collection.

## 8. Measurement decision update

Participant is the randomization unit; assign once after baseline, one arm per participant. Treatment is assignment to the whole script package. Keep creator identity, product, offer, language, format, duration, CTA/action opportunity, player and notice fixed across arms wherever applicable; matched neutral control has the same duration and action opportunity. If creator/stimulus blocks are crossed, record them and ensure enough independent levels before generalizing beyond those stimuli.

Primary outcome is the POST10 response state: five ordered consideration ratings plus the separate nominal state “Not enough information.” The primary estimand is the vector of marginal response-state probability differences for each content package versus neutral control. Use an adjusted multinomial logistic model with BASE27 response state and approved randomization blocks; report marginal probabilities and absolute differences. Plan three package-vs-control contrasts with Holm family-wise adjustment. “Prefer not to answer,” blank response, not presented and technical-invalid outcomes are separate missingness states and are not folded into the six substantive response states. The target population remains all randomized participants; report response and reason-specific missingness by arm. For the primary estimate, use multiple imputation under a prespecified missing-at-random assumption, including assigned arm, BASE27 response state, BASE26, approved randomization blocks/language, and prespecified predictors of response availability; missing baseline covariate values must be handled within the prespecified imputation procedure, while BASE27 “Not enough information” remains a distinct observed response state. Add a pattern-mixture/tipping-point sensitivity analysis shifting imputed missing POST10 states toward lower and higher consideration; the shift grid and analysis details require statistician approval and preregistration before recruitment. Complete-case estimates are sensitivity/descriptive only and must not be labeled all-randomized ITT without assumptions.

A secondary cumulative-link/proportional-odds analysis may use only POST10 ratings 1–5 and is explicitly conditional on not selecting “Not enough information.” Assess the proportional-odds assumption and prespecify a partial-proportional-odds or marginal category-probability alternative. This conditional analysis is not the primary all-assignment estimand. BASE27 is the baseline response-state covariate; do not select between baseline-adjusted post-outcome and change-score/repeated-time models after seeing results.

QVE is a text-card operational proxy (≥50% visible for ≥2 continuous seconds, document visible and page focused) among successful content renders, not mental attention. POST02 relevance, POST03 usefulness, POST04 match, POST05 expertise, POST06 sincerity and POST07 message believability are separate ordinal content-arm outcomes. BASE28 has been removed; POST19 is a post-exposure subjective affordability rating. POST12 is event-derived from the common study-player action opportunity, not social-platform engagement. BASE26 is baseline stated likelihood; POST11 is post-exposure stated intention for the same offer and horizon. Neither automatically supplies `q_0`; `q_delta` is a simulated conditional transition probability, not an individual causal effect. Actual purchase is not measured in this protocol draft.

Record `study_id`, pseudonymous `participant_id`, `assignment_id`, condition, randomization block/list version, `creator_id`/version, `product_id`, `offer_id`, exact `stimulus_id`/version/hash, `occasion_id`, player version, and event IDs/timestamps. Creator credibility is creator-level; prior trust/familiarity participant×creator; offer price/discount offer-level; perceived value/risk/affordability/consideration/intention participant×product×offer×occasion; message characteristics stimulus-level. Keep baseline and post occasions linked to one participant.

## 9. Completion criteria

Stage 4.5 is not complete until an approved protocol/preregistration exists, sample size is justified, translations/stimuli/data systems are finalized, ethics/privacy and creator permissions are in place, and actual recruitment/data collection is documented. Calibration is a later stage and requires suitable actual observations.
