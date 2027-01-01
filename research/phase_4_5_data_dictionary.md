# Trendspell Phase 4.5 — Data Dictionary (Draft)

**Status:** planned fields only; no participant values. Active instrument is `research/instruments/instrument_spec.json` v0.3. The field inventory below includes earlier candidate/deferred fields; only the active set listed here is in the current cognitive/player-feasibility instrument. Missing codes must not be converted to zero.

## Active v0.3 field set

Active questionnaire IDs: `SCR01–SCR05`, `BASE01`, `BASE02`, `BASE26`, `BASE27`, `POST12` (event-derived), `POST10`, `POST11`, `POST19`, `POST02–POST09`, `POST13`, `POST01`, `END01`. Use exact prompts, order, required status, branches and codes in `instrument_spec.json`; run `node scripts/check_phase4_instrument_consistency.mjs` after edits. `BASE03–BASE25` except BASE26–27, `BASE28–BASE36`, and `POST14–POST18` are deferred/removed from this version.

`BASE26` is baseline stated purchase likelihood, not Phase 2 `q_0`. Phase 2 `q_0` remains externally supplied in `[0,1]` and is not auto-populated. `POST11` is post-exposure stated purchase intention; `q_delta` is a simulated conditional transition probability, not an individual causal response; actual purchase is not measured. “Not enough information” in POST10 is an observed separate nominal response state, not an ordinal score or blank.

| Active field group | Definition / unit | Timing and missingness | Use |
|---|---|---|---|
| Participant/assignment/provenance | `study_id`, pseudonymous `participant_id`, consent/instrument/language versions, assignment/block/condition | Consent and assignment; required for randomized record; contact/payment data separate | Link flow, assignment and outcomes; do not substitute for a missing response |
| Exact assigned package | `product_id`, `offer_id`, `creator_id` if present, `stimulus_id`/version/hash, `player_version` | Fixed before/at assignment; required for exposure records | Reconstruct exact package and common context |
| Eligibility/language/age | `SCR01–SCR05`, `BASE01–BASE02`, `END01` | Eligibility before assignment; age at end; preserve prefer-not/unknown distinctly | Eligibility/description; not proof of equivalence |
| Baseline intention | `BASE26`, integer 0–100 stated purchase likelihood | Before randomization; “Not enough information”/“Prefer not” separate | Baseline covariate/description; never automatic q0 |
| Consideration response state | `BASE27`, `POST10`: five ordered ratings plus separate “Not enough information” | Baseline/post linked by participant; refusal, blank, not-presented and technical states separate | Primary response-state distribution; no forced binary or ordinal score for “Not enough information” |
| Post secondary responses | `POST11`, `POST19`, `POST02–POST09`, `POST13`, `POST01` | Post in JSON order; POST02–07 and POST01 content-only; control = not presented | Stated intention, affordability, perceptions/checks; no Phase 2 probability is an observed label |
| Player events | Assignment/load/render/visibility/QVE/interruption/action/error event stream | Exact names, fields, timestamps and invalid/duplicate rules in JSON and exposure protocol | QVE proxy and study-player action; never native-platform engagement or cognitive attention |

All other fields in the earlier table are deferred, candidate or future-study fields, not active items in v0.3. Reintroducing a field requires a new reviewed instrument version and parity check.

| Field | Type / allowed values | Source / timing | Missing behavior | Model mapping / use |
|---|---|---|---|---|
| `participant_id` | Pseudonymous string | Created after consent | Never blank in analytic row | Join key; no direct feature |
| `consent_version`, `consent_at`, `consent_scope` | Version, timestamp, scope booleans | Consent | No analytic row without core consent | Provenance/eligibility |
| `instrument_version`, `language_version` | Version IDs | Survey system | Required | Measurement provenance |
| `recruitment_source` | Categorical approved list | Recruitment log | Unknown category preserved | Selection/strata |
| `age_band` | `18_20`, `21_23`, `24_25` | Screen/baseline | Prefer not is missing | Population description |
| `country_eligible` | Boolean | Screen | No/unknown excluded before assignment | Eligibility |
| `platform_use_ig_days`, `platform_use_yt_days` | Integer 0–7 | Baseline past week | Separate not sure/prefer not | Context only; does not itself identify `beta_ap` |
| `preferred_language`, `understood_languages[]` | Categorical/array | Baseline | Other/no preference distinct | `language_match`, relevance language weight |
| `format_preferences[]` | Enum array | Baseline | No preference distinct | `format_match`; `beta_af`, `beta_ef`, relevance format weight |
| `viewer_topic_interest[]` | Controlled topics + separately held “other” | Baseline | No interest/not asked/prefer not distinct | Candidate `topic_need_match`, relevance topic weight; current Jaccard not validated |
| `content_consumption_frequency` | Ordered category | Baseline past month | Not sure/prefer not | Eligibility/description |
| `creator_id`, `creator_version` | Approved stimulus ID/version | Assignment | Required for assigned content | Cluster, source credibility |
| `creator_seen`, `creator_followed` | Categorical/boolean | Before reveal/assignment where possible | Not sure distinct | Familiarity; `beta_tv` context |
| `creator_trust_item_1..3` | Integer 1–5; `not_enough_experience` separate | Baseline | No imputation | New unvalidated viewer×creator input; `beta_tv` candidate |
| `category_involvement_item_1..3` | Integer 1–5 | Baseline | No imputation | New unvalidated; `beta_ci`, `beta_delta_i` candidate |
| `research_frequency_compare`, `research_frequency_search` | Ordered frequency | Baseline, prior 3 months | Did not consider purchase distinct | `purchase_research_habit`, `beta_ch` candidate |
| `price_orientation_item_1..4` | Integer 1–5 | Baseline | No imputation | New unvalidated; `beta_fs`, `beta_delta_s` candidate, not elasticity |
| `ad_tolerance_item_1..3` | Integer 1–5 | Baseline | Not applicable/prefer not distinct | New unvalidated candidate for ad tolerance; `beta_ae`, `beta_as` only with sponsorship variation |
| `social_action_frequency_like/comment/save/share` | Ordered frequency categories | Baseline, prior 30 days | No opportunity/not sure/prefer not distinct | New unvalidated self-report candidate for `social_engagement_propensity`, `beta_es` |
| `brand_awareness`, `brand_prior_use`, `brand_recency` | Categorical | Baseline | Fictional item = not applicable | `brand_familiarity`, `beta_cb`, `beta_delta_b` |
| `spending_band_optional` | Broad ordered band | Baseline optional | Prefer not distinct | Context only; not category budget/spend share |
| `product_id`, `sku`, `product_card_version` | Approved ID/version | Before baseline intention | Required | Product/cluster/provenance |
| `listed_price_inr`, `discount_inr`, `net_price_inr` | Decimal INR; validated offer | Product card | Missing invalid for price module | Affordability; price terms only in varied offer design |
| `category_budget_inr` | Decimal INR only if separately defined/consented | Baseline/approved source | Missing, never zero substitute | Not in initial pilot unless justified; affordability model |
| `baseline_stated_purchase_likelihood_0_100` | Integer 0–100 stated likelihood | Baseline after product card, before assignment | Not enough info/prefer not separate | Descriptive stated intention only; `q_0` remains externally supplied and is not automatically response/100 |
| `baseline_consideration_1_5` | Ordinal 1–5 | Pre-exposure | Not enough info/prefer not | Baseline endpoint, not binary unless later defined |
| `baseline_offer_affordability_1_5` | Ordinal 1–5 | Product card, pre-exposure | Not enough info/prefer not distinct | Candidate perceived affordability outcome; does not identify q_F or category budget |
| `baseline_risk_item_1..2` | Integer 1–5 | Product card, pre-exposure | Not enough info/prefer not distinct | New unvalidated respondent × offer risk candidate; `beta_ck`, `beta_delta_k` after feature redesign |
| `baseline_value_item_1..2` | Integer 1–5 | Product card, pre-exposure | Not enough info/prefer not distinct | New unvalidated respondent × offer value candidate; current product-only feature mismatch |
| `assignment_id`, `condition`, `block_id` | Randomization record | After baseline | Required post-randomization | Treatment/ITT |
| `randomization_list_version`, `seed_custody_id` | IDs/access metadata | Study ops | Required for reproducibility | Assignment provenance; protect access as protocol requires |
| `stimulus_id`, `stimulus_hash`, `disclosure_version` | IDs/hash | Exposure | Required | Treatment provenance; `beta_ts`, `beta_td`, `beta_tsd` only when varied |
| `render_attempt`, `render_success`, `visible_start/end` | Boolean/timestamp | Player events | Technical failure distinct | Exposure opportunity; attention proxy denominator |
| `foreground_state`, `playback_state`, `completion`, `attention_proxy` | Event/state + frozen derivation | During exposure | Missing if no valid opportunity | Attention candidate; `beta_a*` only with matching design variation |
| `cta_available`, `information_click`, `save_action`, `any_qualifying_action` | Boolean plus event timestamps | Player events | No opportunity/failure = missing | Study-player engagement; `beta_e0`, selected `beta_e*` |
| `self_report_attention_1_5` | Ordinal | Post exposure | Distinct missing codes | Diagnostic, not event proxy |
| `relevance_item_1..3` | Integer 1–5 | Post | No imputation | New unvalidated; q_R criterion unresolved; `beta_r*` candidate |
| `creator_source_item_1..2`, `message_believability_item` | Integer 1–5 | Post | No imputation | New unvalidated; trust inputs; `beta_tc`, `beta_tq` candidate |
| `disclosure_seen`, `disclosure_clarity_1_5` | Categorical/ordinal | Post | Not seen/not applicable distinct | Manipulation check; q_T target unresolved |
| `post_content_clarity_1_5`, `post_quality_1_5`, `post_entertainment_1_5`, `post_promotion_irritation_1_5`, `post_usefulness_1_5` | Integer 1–5 | Post-treatment perception | Not enough information/prefer not distinct | New unvalidated perceptions; post-treatment associations, not randomized component inputs |
| `post_consideration_response_state` | Five ordered categories plus separate nominal “Not enough information”; refusal/blank/technical states separate | Post, all randomized arms | Primary response-state distribution; no forced binary/ordinal score for “Not enough information” |
| `post_intention_0_100` | Integer 0–100 | Post | Not enough info/prefer not | Stated intention endpoint; not individual `q_delta` label |
| `post_offer_affordability_1_5` | Ordinal 1–5 | Post | Not enough info/prefer not distinct | Perceived affordability response; not current q_F without model/target decision |
| `followup_contact_optin` | Boolean | Consent | No remains no | Contact store separate |
| `followup_day`, `search/page/cart/purchase_report` | Day/categorical | Optional follow-up | Nonresponse unknown | Predictive validation; purchase source required |
| `data_quality_flags[]`, `missing_reason`, `technical_error` | Enum arrays/text code | Derived/logged | Preserve raw | Audit/sensitivity, not automatic exclusion |

## Prohibited interpretations

Personal spending band is not discretionary/category budget. Price consciousness is not individual elasticity. Viewport/playback is not mental attention. A fictional prototype response is not product demand or a real purchase. A post-intention score is not `q_delta`. An unvalidated custom composite is not a validated scale. Missing evidence is not a zero outcome.

## Decision update: outcome denominators and stable record levels

The following definitions supersede earlier `target unresolved` notes in the field table; they do not imply Phase 2 coefficient compatibility.

| Outcome | Scale and exact meaning | Denominator / timing | Missing and model handling |
|---|---|---|---|
| QVE (qualified visible exposure) | Binary proxy for text card ≥50% in viewport for ≥2 continuous seconds while tab foreground; not mental attention | Successful content-arm render opportunities, during exposure | No render/technical failure = missing opportunity. Candidate `q_A` proxy only. |
| POST02 relevance | Ordinal 1–5 perceived relevance; POST03 usefulness and POST04 match separate | Successfully presented content-arm respondents, post exposure | Not applicable in control. Not the Phase 2 binary `q_R`; ordinal target only. |
| POST06 sincerity | Ordinal 1–5 exploratory perceived creator sincerity; POST05 expertise and POST07 message believability separate | Successfully presented content-arm respondents, post exposure | Not applicable in control. Not a comprehensive trustworthiness measure. BASE08–10 participant×creator prior trust are deferred in v0.3. |
| POST10 consideration response state | Five ordered own-use consideration ratings (1–5) plus a separate nominal “Not enough information” state | All randomized arms, immediate post; primary assignment-based outcome target is all randomized participants | Refusal, blank, not presented, and technical/invalid are distinct missing states. Primary main-study plan uses prespecified MAR multiple imputation and MNAR pattern-mixture/tipping-point sensitivity. No post-hoc binary target. BASE27 is the linked baseline response-state covariate. |
| POST19 affordability | Ordinal 1–5 subjective affordability at the specified offer | All participants after common offer card; post only in active v0.3 | BASE28 is deferred; does not identify q_F, budget share or price slope; fixed offer has no price contrast. |
| POST12 engagement | Binary any logged open-information/save-to-study-list action | Randomized arm with equal functioning opportunity; post | Technical failure/no opportunity missing; QVE-positive denominator is secondary. It is study-player action, not platform engagement. |
| BASE26/POST11 intention | 0–100 stated likelihood for same item, offer and 30-day horizon | Baseline pre-assignment and immediate post; repeated within participant | Descriptive intention only. BASE26/100 is not a calibrated purchase probability or automatic `q_0`; POST11 is not individual `q_delta`. Actual purchase is a separate follow-up outcome. |

Primary estimand is the assignment-based contrast in the six-state POST10 response distribution across four arms (neutral matched control, educational, story-form, promotional): adjusted multinomial logistic model with BASE27 and approved randomization blocks, marginal category-probability differences, and three planned package-vs-control contrasts with Holm adjustment. Participant is randomized once after baseline. The target includes all assigned participants; report response and reason-specific missingness separately. The main-study missing-data plan is MAR multiple imputation plus MNAR pattern-mixture/tipping-point sensitivity, with details requiring statistician approval and preregistration. Conditioning on QVE or successful render is secondary and may select post-assignment groups. No individual causal effect is identified.

Add/retain explicit keys: `study_id`, `assignment_id`, `occasion_id`, `offer_id`, `stimulus_hash`, `player_version`, `event_id`, and event timestamp. `creator_id` and `product_id` alone do not identify offer or exact stimulus. The record relationships are: source credibility = creator-level; prior trust/familiarity = participant×creator; price/discount/net price = offer-level; subjective value/risk/affordability/consideration/intention = participant×product×offer×occasion; content properties = stimulus-level; outcomes/events = participant×assignment×occasion (and event ID for logs). A creator/product crossed design is needed to separate their effects from style; with one identity the inference is stimulus-specific.
