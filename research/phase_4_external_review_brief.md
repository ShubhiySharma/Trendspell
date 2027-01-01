# Trendspell Phase 4 — External Review Brief

**Purpose:** invite independent methodological, measurement, statistical and institutional review of a proposed Phase 4 study. This brief is a summary for review, not a protocol authorization, preregistration, ethics submission or claim of approval.

## 1. Study purpose

Trendspell is a synthetic creator-and-audience simulation project. Phases 1–3 provide synthetic populations, an audience-behaviour engine and an experiment/scenario engine. Phase 4 asks what real-audience observations could responsibly inform or challenge the provisional Phase 2 behavioural model. The immediate proposed study is narrower than full model calibration: it examines responses to a small set of fixed fictional content packages and evaluates whether the measurement/player procedures are workable.

No real-world purchase prediction or conversion claim is intended. The four-arm study can estimate assignment contrasts for these specific stimuli and setting, subject to its design and execution. It cannot identify every individual model coefficient or an individual causal effect.

## 2. Target population and scope

The current English cognitive/player-feasibility instrument proposes adults aged 18–25 who live in India, used Instagram or YouTube within the prior 30 days, and recently consumed beauty, skincare or personal-care creator content. It is an opt-in/recruited sample. It is **not nationally representative**. The active instrument is English-only; Hindi/Tamil translations, geographic quotas and financial strata are not yet active.

The present stimulus is a fictional cleanser card and hypothetical price. The “story-form” message is an invented scenario, not a real testimonial or endorsement. The study does not measure actual purchase. A potential later follow-up would need a separate design, consent and review.

## 3. Research questions and hypotheses

**RQ1.** Does assignment to any of the three fixed creator-message packages change the distribution of immediate post-exposure consideration response states relative to the matched neutral control?

**RQ2.** How do assignment arms compare descriptively on stated post-exposure purchase intention and the study-player action endpoint?

**RQ3.** Among assigned content arms with a successful render, how often does the defined qualified-visible-exposure proxy occur, and how do participants rate relevance, usefulness, match, creator expertise/sincerity and message believability?

**Primary hypotheses.** For each content package versus neutral control, the null is equality of the six-category POST10 response-state distribution; the alternative is that at least one category probability differs. The three planned package-versus-control contrasts form one family for Holm adjustment. No directional effect or smallest meaningful effect is established in the current materials; these require expert/statistician review and preregistration. RQ2–RQ3 outcomes are secondary or descriptive; they do not currently have a frozen confirmatory hypothesis family.

## 4. Proposed four-arm randomized design

The participant is randomized once, after baseline measures, to one of four between-participant arms, planned in 1:1:1:1 permuted blocks:

1. Neutral no-creator-message control.
2. Educational text package.
3. First-person story-form text package.
4. Promotional-form text package.

All arms are intended to share the fictional product/offer, research notice, language, player, interval rule and action opportunity. The control receives a neutral interval with the same notice and action screen. Assignment is the primary exposure; render failure, early exit and event failures remain visible in the assignment flow. The contrasts concern assignment to each **whole script package**, not isolated effects of style, usefulness, wording, disclosure or CTA. The three scripts are not word-for-word matched. The notice is a research-prototype notice in every arm, not a sponsorship manipulation.

The active instrument order is consent/eligibility/language, common product card, BASE26 and BASE27, random assignment, assigned interval, common action screen, then post measures with POST10 first. The active questionnaire and instrument JSON identify JSON v0.3 as authoritative for item IDs, exact wording, options, order, branching, required status and scoring.

## 5. Measurements and outcomes

### Primary outcome

**POST10:** “how much would you consider the displayed item for your own use?” The response states 1–5 are ordered categories. “Not enough information” is a separate nominal state, not a point on that ordinal scale. The primary outcome is therefore a six-state response distribution (1–5 plus “Not enough information”). “Prefer not to answer,” blank, not presented and technical/invalid records remain separate missing states.

### Secondary and descriptive outcomes

- **BASE27:** pre-assignment consideration response state, linked to POST10 for adjustment.
- **BASE26 and POST11:** baseline and post-exposure stated purchase likelihood, each 0–100, same hypothetical item/price and 30-day horizon. Neither is actual purchase. BASE26 is not automatically Phase 2 `q_0`.
- **POST12:** event-derived binary of any qualifying open-information or save-to-study-list action, with a functioning action opportunity as its denominator. It is a study-player action, not social-platform engagement or purchase.
- **QVE:** qualified visible exposure proxy for content arms, defined by at least 50% geometric card intersection for at least two continuous seconds while the document is visible and page foreground. Denominator is assigned content-arm sessions with successful valid render. It is **not cognitive attention**; control is not applicable, not zero.
- **POST02–07:** separate ordinal content-arm ratings of relevance, usefulness, match, expertise, sincerity and message believability. They are not currently presented as validated scales or direct observations of Phase 2 probabilities.
- **POST08–09 and POST13:** notice-recognition/clarity and assignment-recall checks; POST01 is a final self-reported attention diagnostic, distinct from QVE.
- **POST19:** post-exposure subjective affordability rating. The active instrument does not include the earlier BASE28 baseline affordability item.

## 6. Statistical approach currently proposed

The primary target is the assignment-based POST10 response distribution across all randomized participants. The current measurement update proposes an adjusted multinomial logistic model with assigned arm, BASE27 response state and approved randomization blocks; report marginal category probabilities and absolute probability-point contrasts for each package versus control. Apply Holm adjustment across the three planned contrasts. Render success or QVE should not determine inclusion in the primary assignment analysis.

The active main-study draft proposes multiple imputation under a missing-at-random assumption, with arm, BASE27, BASE26, approved blocks/language and prespecified predictors of response availability, plus pattern-mixture/tipping-point sensitivity analyses for departures toward lower and higher consideration. Missing-response summaries by arm and reason remain necessary. The imputation specification and sensitivity shifts are not yet finalized or statistically approved. A secondary proportional-odds model may use ratings 1–5 only, explicitly conditional on not selecting “Not enough information,” with diagnostics and a prespecified fallback.

The study documents do **not** establish a statistically sufficient sample size. The older 120–180 figure is a feasibility-pilot planning range only; it is not powered evidence for efficacy. Older 600–900 figures are budgeting scenarios, not a justified main-study N. Main-study precision/power planning must follow a frozen estimand and use defensible outcome/attrition/cluster assumptions.

## 7. Model and calibration boundary

Phase 2 contains 47 logistic coefficients plus relevance weights and affordability configuration values. The repository’s concrete example values are provisional teaching-fixture inputs, not empirical estimates. Some Phase 2 quantities—especially latent probability targets and individual `q_delta`—do not directly match the current ordinal questionnaire outcomes. `q_0` remains an externally supplied scenario input. A randomized group contrast does not identify an individual causal effect. The current four-arm study should not be represented as full behavioural-model calibration.

## 8. Limitations and assumptions for review

- One fictional product, one hypothetical offer, one fixed creator/script set and one English instrument sharply limit generalization.
- Package contrasts cannot isolate individual content attributes; unequal script wording/length/specificity and notice salience may affect responses.
- QVE measures browser-visible opportunity, not reading, comprehension or mental attention.
- Several active items are custom and unvalidated. Expert judgment and cognitive testing are needed; published scale candidates in older research documents are not all administered in v0.3.
- The six-state multinomial estimand, missingness assumptions, imputation model, tipping-point shifts, smallest meaningful effect and sample-size plan need statistical review and preregistration.
- No actual purchase, delayed behavior or transaction evidence is collected by the active instrument.
- Language comprehension screening does not establish translation equivalence or population coverage.

## 9. What exists and what does not

Existing repository work includes the earlier synthetic population/behaviour/experiment software, Phase 4 research and calibration-planning documents, an English v0.3 questionnaire and authoritative JSON specification, fictional exposure scripts and a detailed proposed QVE event schema. A lightweight Node checker verifies instrument-document consistency and selected protocol wording. That check is **internal consistency verification only**, not scientific validity, cognitive pretesting, player QA or ethical review.

No Phase 4 study-player implementation, participant recruitment, exposure study, participant dataset, coefficient estimation or empirical calibration is represented as complete. **No participant data have been collected, and no coefficients have been empirically calibrated.** No expert or institutional approval is claimed.

## 10. Document status conflicts and corrections

Reviewers should use the v0.3 instrument JSON for current item content and the later Phase 4.5 Section 8 measurement update for the current POST10/missingness proposal. The known creator-baseline mismatch has been corrected as a documentation issue; the following source-document issues remain:

1. `phase_4_2_real_audience_study_design.md` is marked historical at its top, but retains older three-style/testimonial framing, earlier pilot/sample planning and older hypotheses in later sections.
2. `phase_4_5_main_study_protocol.md` begins as a preparation skeleton with primary-estimand/missingness decisions listed as open in Sections 1–2, while Section 8 later specifies the six-state POST10 model and proposed MAR/MNAR plan. The statistical details remain partly open, so Section 8 is a current proposal, not a frozen analysis plan.
3. Exposure protocol v0.2 had requested a pre-style creator familiarity/trust baseline that is absent from instrument v0.3. Version 0.2.1 removes that stale instruction and records why; the active instrument is unchanged. BASE08–10 remain deferred, and whether later designs should measure relational familiarity/trust remains an expert-review question.
4. Participant information/consent still has institution-specific placeholders and says it is not approved for recruitment. It is not ready for participant enrollment.

Historical discrepancies are preserved in the contradiction register. The protocol wording correction is versioned and documented; it does not alter the active questionnaire or resolve the remaining statistical, institutional or measurement decisions.

## 11. Reviewer reading order and document authority

Please use the current status and contradiction registers alongside this brief. There is **no single final or approved Phase 4 protocol**; the order below separates the active item specification, current proposals and background evidence.

### Read first — required

1. **This brief** for the review scope and concise study summary.
2. [`phase_4_document_status_register.md`](phase_4_document_status_register.md) for document roles and precedence.
3. [`phase_4_document_contradiction_register.md`](phase_4_document_contradiction_register.md) for known conflicts and unresolved decisions.
4. [`phase_4_measurement_decision_register.md`](phase_4_measurement_decision_register.md) for reconciled measurement decisions and outstanding review gates.
5. [`instruments/instrument_spec.json`](instruments/instrument_spec.json) v0.3-draft for exact active questionnaire items and structured definitions; then [`instruments/baseline_questionnaire.md`](instruments/baseline_questionnaire.md) as the readable rendering.
6. [`instruments/exposure_protocol_and_stimuli.md`](instruments/exposure_protocol_and_stimuli.md) v0.2.1 for the current four packages and QVE/event proposal. It follows JSON v0.3 by omitting deferred BASE08–10; this does not settle whether a later design should measure creator familiarity/trust.
7. [`phase_4_5_main_study_protocol.md`](phase_4_5_main_study_protocol.md), especially Section 8 as the latest analysis proposal; Sections 1–2 preserve earlier open-decision language and must be read with the contradiction register.
8. [`instruments/participant_information_and_consent.md`](instruments/participant_information_and_consent.md) for the current consent draft and placeholders. It is not approved for recruitment.
9. [`phase_4_reviewer_questions.md`](phase_4_reviewer_questions.md) and [`phase_4_review_feedback_template.md`](phase_4_review_feedback_template.md) to structure comments and document scope.

### Consult for context and supporting evidence

- [`phase_4_remediation_report.md`](phase_4_remediation_report.md) for remediation history, verification scope and readiness gates.
- [`phase_4_5_data_dictionary.md`](phase_4_5_data_dictionary.md) for planned fields/identifiers; distinguish active v0.3 fields from legacy/deferred candidates.
- [`phase_4_4_pilot_protocol.md`](phase_4_4_pilot_protocol.md), [`phase_4_4_pilot_validation_plan.md`](phase_4_4_pilot_validation_plan.md), and [`phase_4_5_data_collection_plan.md`](phase_4_5_data_collection_plan.md) for proposed feasibility/operational planning only; no pilot or collection has occurred.
- [`phase_4_behavioural_calibration_research.md`](phase_4_behavioural_calibration_research.md), [`phase_4_behavioural_model_measurement_alignment.md`](phase_4_behavioural_model_measurement_alignment.md), and [`phase_4_6_calibration_methodology.md`](phase_4_6_calibration_methodology.md) for model inventory, measurement mismatch and future calibration methods. They do not provide fitted estimates.
- [`phase_4_1_public_dataset_audit.md`](phase_4_1_public_dataset_audit.md) for audited public-data feasibility; it does not supply a suitable current calibration dataset.
- [`phase_4_6_model_validation_report.md`](phase_4_6_model_validation_report.md) and [`phase_4_6_statistical_calibration_report.md`](phase_4_6_statistical_calibration_report.md) are uncompleted report shells, not evidence of validation/calibration.

### Historical or superseded passages

- Treat the three-arm/testimonial-style and earlier sample-planning passages in [`phase_4_2_real_audience_study_design.md`](phase_4_2_real_audience_study_design.md) as historical; the active proposal is four fixed packages including neutral control, with first-person story-form explicitly not a testimonial.
- Treat earlier item/order/readiness passages in [`phase_4_3_measurement_instruments.md`](phase_4_3_measurement_instruments.md) and pre-remediation findings in [`phase_4_external_review_readiness.md`](phase_4_external_review_readiness.md) as historical context. The latter is a desk-review snapshot, not current readiness approval.
- Within the main-study protocol, Section 8 is the later analysis proposal; earlier “decisions required” text remains evidence of unresolved status, not a competing finalized analysis.
- Exposure protocol v0.2.1 corrected the stale Step 2 creator familiarity/trust instruction to match JSON v0.3. Do not assume BASE08–10 are administered; they remain deferred. Reviewers may advise whether a later study should add a relational measure through a new instrument version.

### Active version and institutional boundary

The active instrument is **`instrument_spec.json` v0.3-draft, English only**, with `baseline_questionnaire.md` as its rendering. It is not a validated instrument or recruitment-ready package. Before any participant contact, the responsible institution must determine applicable review requirements and complete/approve consent, contacts, compensation, privacy/security and service-jurisdiction details, retention/deletion and withdrawal arrangements, and any required translations. No expert or institutional approval is claimed here.
