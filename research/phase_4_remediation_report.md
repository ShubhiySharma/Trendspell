# Trendspell Phase 4 targeted remediation report

**Status:** documentation and consistency remediation complete; no participant recruitment or data collection is authorized by this report. Instrument v0.3 remains an English cognitive-test draft, not approved for recruitment.

## Work completed

### Critical findings

- **Consent/protocol mismatch resolved in the draft.** The participant information now describes all four randomized arms, the fictional story-form (not a testimonial), the common action screen, baseline and post-exposure questions, timestamped player events, QVE, optional separately consented follow-up, withdrawal mechanics, and retention/deletion fields. Institutional identity, contacts, compensation, service location, retention period, deletion mechanics and review status remain explicit placeholders. No legal or ethics approval is claimed.
- **Instrument representation mismatch resolved.** `research/instruments/instrument_spec.json` is authoritative for item IDs, exact prompts, options, order, branches, required status and scoring. The Markdown questionnaire is its readable rendering. The `B_PRICE_3`/`BASE19` mismatch is resolved by retaining the actual BASE19 identity and deferring reverse coding/composite scoring pending review. Item IDs and active item set are unique and ordered consistently.
- **q0 terminology reconciled.** BASE26 is baseline stated purchase likelihood; external Phase 2 `q_0` is a scenario input in `[0,1]` and is not automatically populated from BASE26. POST11 is post-exposure stated purchase intention. `q_delta` remains a simulated conditional transition probability, not an observed individual causal effect. Actual purchase is not measured.
- **QVE logging made operational.** The exposure specification names assignment, load, render, visibility eligibility, QVE qualification, action, interruption, session-end and invalid-record events; required IDs, event sequence and timestamps; monotonic duration; duplicate handling; interruption reset; invalid-session behavior; and control-arm non-applicability. QVE is explicitly an exposure/viewability proxy, never a claim about cognitive attention.

### High-priority findings

- **Pre-exposure priming reduced.** The active baseline retains eligibility/language items plus BASE26 and BASE27. Nonessential creator, product, price-orientation, financial and general trait blocks were deferred or removed. END01 is after outcomes. Reasons are documented in the questionnaire; this reduces priming and burden but also limits subgroup and moderator analyses.
- **POST10 finalized.** The five ratings (1–5) remain ordered. “Not enough information” is a separate nominal response state, making six substantive response states for the primary outcome. “Prefer not to answer,” blank, not presented and technical/invalid are separate missing states. No post-hoc binary threshold is permitted.
- **Primary analysis clarified.** The main-study target is the assignment-based six-state POST10 distribution across neutral control, educational, story-form and promotional arms. The planned primary model is adjusted multinomial logistic regression with BASE27 response state and approved randomization blocks; report marginal category probabilities and absolute probability-point differences for three package-vs-control contrasts, with Holm adjustment. The secondary proportional-odds analysis covers only responses 1–5 and is explicitly conditional on not choosing “Not enough information.”
- **Missing outcomes clarified, pending statistical approval.** The main-study draft specifies multiple imputation under MAR, using arm, BASE27, BASE26, approved blocks/language and prespecified response-availability predictors, plus an MNAR pattern-mixture/tipping-point sensitivity analysis toward lower and higher consideration. The imputation specification and sensitivity shift grid still require statistician approval and preregistration. Complete-case output alone is not called all-randomized ITT.

## Consistency verification

Ran:

```text
node scripts/check_phase4_instrument_consistency.mjs
```

Result:

```text
OK: 24 unique items; item parity, four arms, consent alignment, QVE event names/fields, q0 terminology and primary outcome order agree.
```

The check parses the JSON, rejects duplicate or differently ordered IDs, compares exact item wording/options/response displays/required status, checks canonical arm names, verifies no automatic BASE26-to-q0 mapping, and checks consent/protocol alignment plus every declared QVE event and required field. This is a lightweight document consistency check; it does not verify translations, legal sufficiency, participant comprehension, player behavior, statistical model adequacy or ethics approval. No Python-based test suite was needed or run for this documentation-only task.

## Remaining open items

- Exact maximum exposure interval and final time estimate need player/usability testing.
- Event capture, timing, duplicate/conflict behavior and failure paths need an implemented player and QA tests before a randomized exposure pilot.
- An expert must review the constructs, response categories, scripts, model/estimand, missingness assumptions and proposed imputation/sensitivity details. POST05–07 and other custom items are not validated scales.
- English wording needs cognitive interviews. Hindi/Tamil or other translations need professional review and their own cognitive testing; comprehension self-report does not establish measurement equivalence.
- The institution must determine required ethics review and approve consent, compensation, privacy/security, data minimization, retention/deletion, withdrawal cutoff, contacts and service jurisdiction. No participant contact should occur before those decisions and required approvals.
- The main-study sample size, precision target, allocation/block plan, imputation model and tipping-point grid must be finalized with a statistician and preregistered. A small feasibility pilot is not an efficacy or calibration study.
- The fixed fictional scripts identify assignment effects for those exact packages only. They do not establish generic style effects, real-world purchase behavior, testimonial credibility or actual conversion.

## Readiness

- **Expert instrument review:** appropriate now as a draft package, with this report and the v0.3 instrument/protocol. Reviewers should explicitly assess construct validity, POST10 states/model, missing-data plan, scripts, event schema, and consent/privacy wording.
- **Cognitive interviews:** **not yet appropriate with participants** until the responsible institution determines and satisfies review/consent requirements and the consent placeholders are resolved. Once that gate is met, English cognitive interviews are the next suitable participant-facing activity. Translated versions need separate preparation and testing.
- **Questionnaire or randomized exposure pilot:** not ready. These require expert and cognitive revisions, final player and event QA, frozen translations/conditions, operational consent and institutional approval.
- **Main-study recruitment:** not ready; requires pilot evidence, statistical planning/preregistration and all institutional gates above.

The document revisions are recommendations and draft changes only. They do not constitute expert feedback, legal advice, institutional approval, scale validation or permission to recruit.

## Files changed in this remediation

- `research/instruments/baseline_questionnaire.md`
- `research/instruments/instrument_spec.json`
- `research/instruments/participant_information_and_consent.md`
- `research/instruments/exposure_protocol_and_stimuli.md`
- `research/phase_4_1_public_dataset_audit.md`
- `research/phase_4_2_real_audience_study_design.md`
- `research/phase_4_3_measurement_instruments.md`
- `research/phase_4_4_pilot_protocol.md`
- `research/phase_4_4_pilot_validation_plan.md`
- `research/phase_4_5_data_dictionary.md`
- `research/phase_4_5_main_study_protocol.md`
- `research/phase_4_6_calibration_methodology.md`
- `research/phase_4_behavioural_calibration_research.md`
- `research/phase_4_behavioural_model_measurement_alignment.md`
- `research/phase_4_external_review_readiness.md`
- `research/phase_4_measurement_decision_register.md`
- `research/phase_4_remediation_report.md`
- `scripts/check_phase4_instrument_consistency.mjs`

No Phase 1–3 implementation, coefficients, generated population, participant data or experiment result was changed for this remediation. No commit or push was made.

## Follow-up documentation correction — 2026-12-31

A later final-readiness audit resolved one remaining source-document mismatch: exposure protocol v0.2 had instructed the operator to administer pre-style creator familiarity/trust items, while authoritative instrument JSON v0.3 marks BASE08–10 deferred and does not contain them. Exposure protocol was versioned to v0.2.1 and now explicitly omits those items. The active questionnaire, JSON, scoring, stimuli and behavioral model were not changed. This corrects an inconsistent administration instruction only; whether a later design should measure participant×creator familiarity/trust remains open for expert review and would require a separately reviewed instrument version.

The audit result, current blockers and stage-by-stage readiness are recorded in `phase_4_final_readiness_report.md`. It does not represent external scientific review, an institutional determination, participant testing, player QA or empirical calibration. Expert outreach remains unperformed and all tracker statuses remain NOT CONTACTED.
