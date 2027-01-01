# Trendspell Phase 4.3 — Measurement Instrument Development

**Status:** historical measurement-design document; current active instrument is `instruments/baseline_questionnaire.md` v0.3 and its authoritative `instruments/instrument_spec.json`. No participant data have been collected. Earlier item/order/scoring proposals below are superseded where the v0.3 instrument or remediation report says so. The draft is not approved for recruitment or coefficient calibration. Locally written items are unvalidated.

## 1. Purpose and relationship to prior work

This stage turns the approved study design into a practical, versioned instrument package. It does not redo the Phase 4 coefficient audit or public-dataset audit. It uses the target population, three-component architecture, coefficient mapping, and limitations already recorded in [`phase_4_2_real_audience_study_design.md`](phase_4_2_real_audience_study_design.md).

Included drafts:

- [`instruments/baseline_questionnaire.md`](instruments/baseline_questionnaire.md): screening, baseline audience items, and immediate post-exposure items with exact response options and provisional scoring.
- [`instruments/exposure_protocol_and_stimuli.md`](instruments/exposure_protocol_and_stimuli.md): assignment, event definitions, stimulus controls, and clearly fictional prototype scripts.
- [`instruments/participant_information_and_consent.md`](instruments/participant_information_and_consent.md): participant-facing draft and separate consent choices.
- [`instruments/instrument_spec.json`](instruments/instrument_spec.json): machine-readable identifiers, versions, item keys, types, choices, timing, missing codes, and model mappings.

The machine-readable file is a field specification, not a survey executable. It does not create an approved collection workflow or consent record.

## 2. Scale-source verification and use decision

| Scale/source | What the source supports | Decision in this package |
|---|---|---|
| Ohanian (1990), source credibility | The 15-item semantic-differential instrument has three dimensions—expertise, trustworthiness and attractiveness—with five items per dimension, using 7-point response scales; the original paper reports exploratory and confirmatory samples ([original article](https://doi.org/10.1080/00913367.1990.10673191)). It is source credibility, not prior viewer–creator relational trust. | Candidate for creator/source attributes. Full item text is not reproduced here. Obtain the exact authorized version and assess creator/beauty context and translations. The custom creator/message items in the draft are new and unvalidated. |
| Zaichkowsky (1994), revised Personal Involvement Inventory | The revision reports a 10-item form, a 10–70 summed-score range, and application to products, advertisements and purchase situations; the source notes most validation work was product-category based ([author-hosted paper](https://www.sfu.ca/~zaichkow/JA%2094.pdf)). | Candidate for product/category involvement, not content relevance. The exact scale is not copied into this package. Confirm permitted wording/scoring and translate/pilot before use. |
| Lichtenstein, Ridgway & Netemeyer (1993), price perceptions | Original field study distinguishes multiple price constructs and tests marketplace response relationships ([article/DOI](https://doi.org/10.1177/002224379303000208)). The five-item price-consciousness measure is a 7-point measure contextualized around willingness to shop for low prices; it is not affordability or personal price elasticity. | Candidate baseline trait only, subject to context/rights review. No claim that its score estimates a Phase 2 price slope. Custom draft items are separately labeled unvalidated. |
| Spears & Singh (2004), purchase intention | The paper develops and psychometrically assesses brand-attitude and purchase-intention measures in its advertising context ([DOI](https://doi.org/10.1080/10641734.2004.10505164)). The authors note that intention and brand attitude may not be empirically distinct in every setting. Intention is not purchase. | Candidate for product-specific stated intention after source/version and rights review. Do not use its scale as a real purchase outcome or as individual exposure attribution. The study-player outcome uses a custom 0–100 intention item for a consistent probability-like response; that item is unvalidated. |
| IAB/MRC attention guidance (2025) | Separates exposure/viewability and attention measurement methods and calls for transparent signal interpretation ([guidelines](https://www.iab.com/wp-content/uploads/2025/11/IAB_MRC_Attention_Measurement_Guidelines_November_2025.pdf)). | Use event logs as an operational viewing proxy; do not claim they directly observe cognition. Self-reported attention is separate and diagnostic. |

**Validation status:** published scales are evidence-backed candidates in their published settings, not automatically validated for Indian 18–25-year-old beauty-content consumers, translated versions, fictional stimuli, or this model. Locally drafted questions have no established reliability or validity. Cognitive interviews assess comprehension and response process; they do not validate a scale. Factor/measurement validation needs an appropriately sized design and independent evidence.

## 3. Instrument architecture

1. Consent and eligibility before assignment.
2. Show the same neutral creator profile to all participants before asking creator familiarity/trust. For a later multiple-creator study, assign the creator block before style assignment and record it; ask named-creator items after identity is shown but before content randomization. Keep creator assignment and style assignment distinct.
3. Current v0.3 instrument shows the fixed fictional product card and collects BASE26 baseline stated purchase likelihood plus BASE27 baseline consideration. Neither is `q_0`; Phase 2 `q_0` remains externally supplied. The shortened instrument omits baseline affordability and other unnecessary traits.
4. Randomize the participant once to one of four arms (neutral control, educational, story-form, promotional) after baseline. Log assignment, load, render, visibility/QVE, interruption and action events separately from participant answers.
5. Immediate post-exposure items. Present to all assigned participants, including those without the attention proxy; preserve ITT. Keep non-attention from logs distinct from perceived interest.
6. Optional follow-up only after separate opt-in and finalized privacy/retention workflow.

## 4. Scoring and mapping rules

- Preserve raw item responses. Do not treat a sum/mean of custom items as a validated latent score before examining item behavior and construct evidence.
- Custom 1–5 agreement items: 1 = strongly disagree through 5 = strongly agree. `BASE19` is written in the reverse direction relative to the other price-orientation items. Preserve raw responses; do not reverse-code or form a composite until expert/cognitive review and an analysis rule are approved. The earlier `B_PRICE_3` alias was incorrect.
- 0–100 BASE26/POST11 responses are stated purchase likelihood. Preserve raw integers; do not divide by 100 or populate `q_0` automatically. `q_0` is an external Phase 2 scenario input in `[0,1]`; `q_delta` is a simulated conditional transition probability, not a measured individual causal effect; actual purchase is not measured by v0.3.
- Purchase consideration response is ordinal. Do not dichotomize after seeing pilot data. If a binary model target is later required, predefine and justify a threshold before confirmatory collection.
- Attention proxy: derive from events under a separately frozen technical definition and report the component logs. No self-report item substitutes for the event.
- Behavior events: one primary indicator is `any_qualifying_action`; denominator is randomized participants with the same action opportunity. A technical failure/no opportunity is not a non-action.
- Model variables `q_R`, `q_T`, `q_F`, `q_C|A`, and `q_delta` cannot be considered measured labels merely by mapping a survey score to [0,1]. Section 8 states unresolved target-definition gates.

## 5. Randomized conditions and stimulus readiness

The attached three scripts are prototype message structures for an **instrument/player pilot only**, paired with a fourth neutral no-content control arm. The mock product, brand, creator, specification, price and story are fictional; the first-person story-form script is not a real testimonial or endorsement. It cannot support claims about authentic testimony or real product effects. Before a main study, select the stimulus strategy with review, use substantiated claims and rights-cleared assets, and use real offer data if affordability/purchase is an outcome. Keep creator/product/offer/runtime/format/CTA opportunity/notice fixed within blocks when comparing script packages; script wording remains a bundle.

Randomization is 1:1:1:1 within predeclared blocks (language-comprehension stratum × creator/stimulus block, as feasible), with one assigned arm per participant after baseline: neutral control, educational, story-form, promotional. Use a reproducible randomization list generated and stored by a designated analyst; the collector must not choose conditions. Do not start until exact seed/list custody and allocation concealment are approved. Keep arms on the same player and action opportunities.

## 6. Participant materials and readiness

The information/consent draft is deliberately not a release-ready legal document. Bracketed items (sponsor/research organization, contact, compensation, data controller, storage, withdrawal deadline, retention/deletion and ethics approval) must be completed and approved before any participant sees it. Separate opt-in choices cover follow-up, optional receipt evidence, and any eye-tracking. Do not collect data until those approvals and translated versions are complete.

## 7. Data fields and provenance

`instrument_spec.json` records stable item IDs and stages. Every collected row should also include instrument version, language version, study/stimulus version, participant pseudonymous ID, assignment block/arm, creator/stimulus ID, product/SKU/price-card version, event timestamps, consent version, recruitment source, and missingness/technical-failure status. Do not place contact details in the response table. Use a separate keyed contact store only if approved follow-up needs it.

## 8. Earlier audit gates (superseded by the v0.3 instrument and remediation report)

1. **Relevance/trust/affordability:** Phase 2 currently uses sigmoid probabilities. This package collects ratings/ordinal reports and no validated binary target for each. Select the observed target and appropriate link before calibration; do not force ratings into existing outputs.
2. **Attention:** log-based view/playback rules are observable proxies, not direct cognitive attention. Define eligibility, render success, viewport/playback thresholds and treatment of background/technical states before data collection.
3. **Consideration:** keep an ordinal response and assignment-level outcome. Conditional-on-attention is a selected analysis population; ITT remains primary.
4. **`q_0`:** record pre-exposure intention separately. A 0–100 answer is not an empirically validated purchase probability. The current model takes `q_0` externally; changing that requires an approved model decision.
5. **`q_delta`:** cannot be an individual observed “caused by exposure” answer. Randomized arm-level intention contrasts may be estimated; individual equation requires restructuring or remain provisional.
6. **Affordability and price:** custom affordability judgment, price-consciousness and actual price response are distinct. Do not fit affordability constants from this instrument or from a single SKU/offer.
7. **Creator trust/value:** keep viewer × creator trust and viewer × product value/risk rows. A generic viewer or product field does not substitute.

## 9. Earlier readiness note (superseded by the current remediation report)

The current draft is ready for expert review. Cognitive interviews may begin after expert revisions and ethics/privacy/consent preparation. It is not ready for recruitment; translations, final stimulus/offer strategy, technical QA, data controller/contact/retention/compensation and required approvals remain open. Cognitive testing is not a behavioral pilot.

## References

- IAB & Media Rating Council (2025), *Attention Measurement Guidelines, Version 1.0*. [PDF](https://www.iab.com/wp-content/uploads/2025/11/IAB_MRC_Attention_Measurement_Guidelines_November_2025.pdf).
- Lichtenstein, D. R., Ridgway, N. M., & Netemeyer, R. G. (1993), “Price Perceptions and Consumer Shopping Behavior: A Field Study,” *Journal of Marketing Research*, 30(2), 234–245. [DOI](https://doi.org/10.1177/002224379303000208).
- Ohanian, R. (1990), “Construction and Validation of a Scale to Measure Celebrity Endorsers’ Perceived Expertise, Trustworthiness, and Attractiveness,” *Journal of Advertising*, 19(3), 39–52. [DOI](https://doi.org/10.1080/00913367.1990.10673191).
- Spears, N., & Singh, S. N. (2004), “Measuring Attitude Toward the Brand and Purchase Intentions,” *Journal of Current Issues & Research in Advertising*, 26(2). [DOI](https://doi.org/10.1080/10641734.2004.10505164).
- Zaichkowsky, J. L. (1994), “The Personal Involvement Inventory: Reduction, Revision, and Application to Advertising,” *Journal of Advertising*, 23(4), 59–70. [Paper](https://www.sfu.ca/~zaichkow/JA%2094.pdf).

## 10. Decision update: outcomes, conditioning and records

The following table supersedes any earlier unresolved wording in this draft. It specifies observed outcomes; it does not assert equivalence to Phase 2 probabilities.

| Construct | Defined observed outcome and scale | Denominator / conditioning | Model relationship |
|---|---|---|---|
| Attention | Qualified visible exposure (QVE), binary operational event: text card ≥50% in viewport for ≥2 continuous seconds while tab is foreground. This is an opportunity/viewability proxy, not cognitive attention. | Successfully rendered content assignments; failed/no render is missing opportunity. | Candidate binary proxy for `q_A`; self-report POST01 is diagnostic only. |
| Relevance | POST02, ordinal 1–5 perceived relevance. POST03 usefulness and POST04 match remain separate. | Content arms after successful presentation; not applicable in control. | Does not equal `q_R`; preserve ordinal scale, no post hoc dichotomy. |
| Trust-related perceptions | POST05 expertise, POST06 sincerity, POST07 message believability are separate exploratory ordinal items. POST06 is not comprehensive creator trustworthiness. | Content arms after successful presentation; not applicable in control. | Does not equal `q_T`. BASE08–10 participant×creator relational trust items are deferred in v0.3. |
| Consideration | POST10 response state: ordinal 1–5 plus separate “Not enough information” state. | All assigned arms after matched interval; primary assigned-arm contrast; BASE27 baseline state for adjustment. | Primary response distribution is analyzed as six states (five ordered ratings plus “Not enough information”); ordinal 1–5 analysis is secondary and conditional on selecting a rating. “Prefer not,” blank and technical missing remain distinct. |
| Affordability | POST19 is the active ordinal 1–5 subjective affordability item; BASE28 is deferred in v0.3. | All arms after identical offer card; post exposure. | Not current `q_F`; a fixed fictional offer cannot identify price response. |
| Engagement | POST12 binary: at least one logged open-information or save-to-study-list action. | Randomized participants offered the same functioning action opportunity; technical failure/no opportunity missing. QVE-positive analysis is secondary. | Study-player action, not real-platform engagement; not directly the attention-conditional `q_E|A`. |
| Intention | BASE26 and POST11, 0–100 stated likelihood for the same item, offer and 30-day horizon. | Baseline pre-assignment, post after matched interval; paired by participant. | Not actual purchase, calibrated `q_0`, or individual `q_delta`. Arm-level contrasts estimate average assignment effects. |

Four arms are specified: neutral no-content control, educational, first-person-story-form, promotional. Participant is randomized once after baseline. Creator identity, product, offer, language, format, duration, CTA opportunity and notice remain fixed where applicable. Control receives matched duration and the same action opportunity. The scripts vary as message packages, so no component-level causal claim follows from their contrast. The fictional story is not a testimonial.

Use stable keys `study_id`, pseudonymous `participant_id`, `creator_id`/version, `product_id`, `offer_id`, `stimulus_id`/version/hash, `assignment_id`, `block_id`, `condition`, `occasion_id` (baseline/post/follow-up), and event ID/timestamp. Creator source attributes are creator-level; relational trust/familiarity is participant×creator; price/discount/net price are offer-level; value, risk, affordability, consideration and intention are participant×product×offer×occasion; content attributes are stimulus-level. Keep baseline/post records linked and never analyze them as independent people.

`q_0` stays an externally supplied Phase 2 scenario value; BASE26 is baseline stated purchase likelihood and is not converted to `q_0`. POST11 is post-exposure stated intention, `q_delta` is only a simulated conditional transition probability, and actual purchase is not measured. POST10’s five rating values are ordered; its “Not enough information” option is a separate state and not assigned an ordinal score. The active primary analysis is the response-state distribution, not a binary threshold.

## Change log — Version 0.2 decision update

- Corrected reverse-direction price item reference from `B_PRICE_3` to `BASE19`; deferred reverse coding/compositing pending review.
- Defined outcome scales, denominators, conditions and relationship to Phase 2 for attention proxy, relevance, trust, consideration, affordability, engagement and intention.
- Replaced three-arm description with four-arm participant-randomized design including matched neutral control.
- Distinguished q0, stated intention, q_delta, randomized average assignment contrasts and actual purchase.
- Added stable record identifiers and their feature levels.

## Appendix A. Complete observation-to-model crosswalk

`Collected` means an item or log exists in this draft. It does not mean the current coefficient is identified. `Fixed/unavailable` means no intended independent variation or compatible outcome in the pilot. Custom items and rating-derived inputs are unvalidated. For all terms, a model target/link mismatch remains a gate.

| Coefficient(s) | Proposed observation / feature source | Pilot support and limitation |
|---|---|---|
| `beta_a0` | Eligible assignment/render + frozen logged attention-proxy event | Event can be described; current mental-attention target is not validated. |
| `beta_ap` | Platform-match feature would need platform-compatible randomized/observed context | Fixed/unavailable in neutral research player; platform-use BASE03 is not platform_match. |
| `beta_af` | BASE05 format preference × assigned format × attention event | BASE05 collected; pilot format fixed, so slope not identified. |
| `beta_ae` | BASE29–31 ad-tolerance candidate × attention event | New unvalidated items; association only if range; scale direction unresolved. |
| `beta_as` | Assigned sponsored status × (1−ad tolerance) × attention event | Sponsorship fixed absent in fictional research content; not identified. |
| `beta_ax` | Assigned exposure-intensity/dose field × attention event | One fixed exposure; dose slope not identified. |
| `beta_r0`, `beta_rr` | POST02–04 relevance/usefulness ratings and BASE05B topic candidates | Collected ratings are ordinal proxies, not a defined binary q_R target; no direct current logit fit. |
| `relevance_weight_topic` | BASE05B viewer topic interest + versioned content topics/product category | Candidate raw components; no validation of current Jaccard construct. |
| `relevance_weight_language` | BASE01–02 + assigned content language | Language recorded; randomized language only among bilingual respondents and translation equivalence needed. |
| `relevance_weight_format` | BASE05 + assigned format | Preference collected; format fixed in prototype, not identified. |
| `relevance_weight_usefulness` | POST18 perceived usefulness; content-level assigned usefulness would need independent coding/manipulation | POST18 is post-treatment perception, not causal assigned feature. |
| `beta_t0` | POST05–07 source/message rating candidates | Ordinal custom ratings, no compatible binary q_T criterion. |
| `beta_tc` | Authorized Ohanian source measure or creator-level source-rating data | Candidate only; Ohanian wording pending; pilot fictional identity/single creator cannot estimate creator variation. |
| `beta_tv` | BASE08–10 named-creator prior trust | New unvalidated relational items; neutral fictional profile has limited ecological validity. |
| `beta_tf` | Creator-category/product fit metadata across crossed creators and products | Not collected/varied in pilot; no identification. |
| `beta_td` | Exact assigned disclosure metadata + post recognition/clarity POST08–09 | Research disclaimer only, not ad-disclosure treatment; not a sponsored disclosure effect. |
| `beta_ts` | Assigned sponsorship status | Fixed `sponsored=false`; unavailable. |
| `beta_tsd` | Crossed sponsorship × disclosure conditions | No factorial; unavailable. |
| `beta_tq` | POST14 content clarity rating | New post-treatment ordinal perception; not independent assigned clarity or compatible q_T target. |
| `beta_f0` | BASE28/POST19 offer affordability ratings | Ordinal subjective response, not a defined binary q_F target. |
| `beta_fb` | Category budget and spend-share input | Not collected; personal-spending BASE24 is not category budget. |
| `beta_fp` | Randomized net price | Fixed hypothetical ₹299; unavailable. |
| `beta_fs` | BASE16–19 price-orientation candidates × randomized net price/category budget | Price trait is new/unvalidated; no price variation/budget, no slope. |
| `beta_fd` | Independently varied, truthful discount fraction | No discount condition; unavailable. |
| `beta_c0` | POST10 ordinal consideration, with attention/event logs | Outcome is ordinal; current conditional binary target not established. |
| `beta_cr`, `beta_ct`, `beta_cf` | Relevance, trust and affordability stage values | Survey proxies do not equal q_R/q_T/q_F; upstream target/link must be resolved. |
| `beta_ci`, `beta_delta_i` | BASE11–13 involvement candidate | New unvalidated; no defined mapping into current normalized feature. |
| `beta_cb`, `beta_delta_b` | BASE20–22 brand awareness/use/recency | Collect only for real approved brand; fictional pilot is not applicable. |
| `beta_ch` | BASE14–15 research frequency | New unvalidated; current Low/Medium/High coding needs evidence. |
| `beta_ck`, `beta_delta_k` | BASE33–34 perceived risk candidates | New unvalidated, product-specific; feature scaling and timing unresolved. |
| `beta_cv`, `beta_delta_v` | BASE35–36 respondent × offer value candidates | Observed candidate is respondent × offer; current Phase 2 `product_value` is product-level. Restructure before fitting. |
| `beta_delta0`, `beta_delta_r`, `beta_delta_t`, `beta_delta_f`, `beta_delta_v`, `beta_delta_b`, `beta_delta_i`, `beta_delta_k`, `beta_delta_s` | BASE26/POST11 stated intention plus randomized arm; candidate moderators/inputs as listed above | Arm-level intention contrast may be estimable. No participant has an observed individual “caused by exposure” label; q_delta remains unidentified as currently interpreted. Price term has no randomized price. |
| `beta_e0` | POST12 logged `any_qualifying_action` with equal functioning opportunity | Study-player action only; not real-platform engagement. Attention-gate estimand needs separate definition. |
| `beta_ef` | BASE05 format preference × assigned format × action | Format fixed; not identified. |
| `beta_eu`, `beta_eq`, `beta_eh`, `beta_ep` | POST18 usefulness, POST15 quality, POST16 entertainment, POST17 promotion irritation | New post-treatment perceptions; associations only, bundled styles; sponsorship is fixed absent, so `beta_ep` unavailable. |
| `beta_es` | BASE32 past-30-day self-reported social actions | New self-report propensity, unvalidated; not logged baseline behavior. |
| `beta_ec` | Assigned CTA presence/strength + action opportunity | Same CTA in all conditions; no CTA contrast. |

**Non-model/provenance fields:** consent/version, participant ID, eligibility, age band, recruitment source, platform use, city category, instrument/language version, timestamps, randomization IDs, stimulus hashes, device/player errors, optional follow-up consent and missing reasons are used for eligibility, stratification, audit, clustering, privacy and reproducibility. They are not silently converted into Phase 2 features. `BASE24` personal spending band is context only. The four affordability constants and any coding/normalization from survey scales remain unestimated.
