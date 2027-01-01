# Phase 5 Behavioural Evidence Strategy

## Existing model and evidence boundary

Phase 2 already defines seven stages: attention, relevance, trust/message credibility, affordability, consideration, exposure-attributed purchase intention and engagement. The source implements probabilities with logistic links and conditional dependencies. Inputs are mostly scenario fields or synthetic Phase 1 attributes. `ScenarioParameters` holds 47 beta coefficients plus relevance weights, spend share and price/budget constants; it requires explicit parameter values marked provisional. No coefficients are empirically calibrated.

The Phase 4 public-data audit already inspected the local Zenodo survey files and two Mendeley records. It found related self-report items for source credibility, informativeness, entertainment, content trust, brand credibility and stated intention, but no direct matches to a Trendspell predictor/outcome pair. It found no usable attention, affordability, consideration, logged action, baseline intention, exposure assignment or purchase outcome. Preserve those findings and do not re-label the Zenodo SEM paths as Trendspell coefficients.

## Evidence-to-construct mapping

| Construct / current features | Evidence that exists | What it can inform | What it cannot establish |
|---|---|---|---|
| Attention (`platform_match`, `format_match`, ad tolerance, sponsor status, exposure intensity) | Literature defines attention measurement; IAB/MRC guidelines and the 2025 viewport-logging validation study cited in Phase 4 are measurement references. CMS:T/IAMAI describe access and broad digital context. | Operational definition and instrumentation choices; access context. | No reviewed Indian row data tie those predictors to a measured attention event. No current `beta_a*` estimable. |
| Relevance (`topic_need_match`, language/format match, usefulness; `q_R`) | Zenodo informativeness/entertainment self-report items and published relevance/advertising studies are adjacent construct evidence. | Item wording/construct review and future measurement design. | Informativeness is not Trendspell’s exact weighted feature composite or conditional relevance probability. No `beta_r0`, `beta_rr` or relevance weights estimable. |
| Trust (`creator_credibility`, prior viewer trust, creator-product fit, disclosure, item clarity; `q_T`) | Ohanian credibility scale and Indian influencer studies cited in Phase 4; Zenodo includes related source/content-trust items. | Candidate dimensions, distinguish source and message constructs, design factors. | Existing files lack exact viewer×creator prior trust, item-level disclosure variation and compatible conditional trust outcome. No current `beta_t*` estimable. |
| Affordability (`price`, discount, monthly personal budget, spend share, sensitivity; `q_F`) | HCES measures household consumption/expenditure; PLFS earnings and price-perception literature provide context. | Household context and scale/construct measurement ideas. | Household MPCE is not individual category budget; no reviewed data jointly include offer price, discount, personal budget, price sensitivity and affordability response. No `beta_f*` estimable. |
| Consideration (attention condition, `q_R`, `q_T`, `q_F`, involvement, familiarity, research, risk, value) | Some cross-sectional surveys use related constructs; Phase 4 instrument defines future measures. | Construct definitions and hypotheses for future study. | No compatible measured consideration outcome under known attention condition with the full predictor set. No `beta_c*` estimable. |
| Attributed intention (`q_0`, conditional post-exposure intention; `q_delta*`) | Zenodo and studies report stated purchase intention; some open records describe repeated intention surveys. | Stated-intention construct review; prospective baseline/post exposure design. | Stated intent is not an exposure-attributed increment. No compatible pre-exposure `q_0`, assigned exposure/control and matching post-exposure endpoint. No `beta_delta*` estimable. |
| Engagement (`format`, usefulness, quality, entertainment, social propensity, CTA, sponsor irritation; `q_E`) | Literature and Zenodo provide perceived entertainment/usefulness proxies; TUS measures broad activity time. | Candidate construct vocabulary and measurement distinction. | No logged/defined action outcome and assigned content features. TUS social/leisure is not platform engagement. No `beta_e*` estimable. |

## Evidence sources and use rules

- **Official surveys:** HCES, PLFS, CMS:T, NFHS and IHDS can describe demographics, household context, labour, access or broad behavior within their actual universes. None is a ready-made content exposure/response dataset. Do not infer platform-specific behavior from internet access.
- **Published academic research:** use it to define constructs, identify plausible moderators and assess measurement instruments. Record exact population, platform, country, outcome, design, sample, item wording and whether estimates are observational or experimental. A significant SEM path is not automatically a causal effect or a Trendspell logit coefficient.
- **Open survey repositories:** check row-level availability, data dictionary, sampling, weights, duplicate/cluster keys, missingness, consent/ethics, license and population before analysis. Title/abstract claims are not inspected variables.
- **Open platform data:** public engagement counts can be descriptive only when collection is lawful and terms permit it. Counts lack impressions/eligible exposures and are affected by algorithm, follower base, timing, creator selection and content. They do not measure individual attention or purchase.

## Estimability status

Based on the actual datasets inspected to date, **none of the 47 current beta coefficients is directly estimable**. The same applies to the four relevance feature weights, `spend_share`, `budget_reference_inr`, `price_reference_inr` and `budget_floor_inr`. Current sources can support construct review, demographic context, survey benchmarks and possible priors/hypothesis constraints only. No numerical replacement coefficients should be created.

Potentially estimable in a future dataset, contingent on exact definitions and design:

- `beta_a*`: only with known eligible exposure, measured attention, platform/format/tolerance/sponsor/dose variation and suitable sample.
- `beta_r*` and relevance weights: only with item/viewer features and a separate, validated relevance target or measurement model.
- `beta_t*`: only with named creators/items, baseline creator trust, measured credibility/fit/disclosure/clarity and compatible trust response; enough creators/items are needed for cluster variation.
- `beta_f*`: only with linked individual budget context, offer price/discount variation and an affordability criterion. Reference amounts and spend share require an explicit scale/estimand and cannot be discovered by regression alone if fixed in all rows.
- `beta_c*`: requires measured attention and post-exposure consideration plus predictors varying independently enough to avoid collinearity.
- `beta_delta*`: requires product-specific baseline intent, predeclared time horizon and outcome, controlled or defensible exposure attribution, consideration and relevant feature variation. Intention and purchase are different targets.
- `beta_e*`: requires a defined engagement event/window, assigned content features and opportunity denominators.

Identification is coefficient-specific. A large row count does not substitute for unique creators, products, content, treatment contrasts or event counts. A coefficient can be weakly identified or confounded even where a similarly named variable exists. The exact parameter-to-field assessment in `research/phase_4_1_public_dataset_audit.md` remains controlling until a new dataset is actually inspected.

## Future evidence map

Each claim should carry: source record; source type; target population; measurement wording/coding; year; design; direct/proxy/incompatible status; relevant Phase 2 term; limitations; permitted use; and decision (exclude, construct-only, prior/constraint candidate, estimation candidate or evaluation-only). Keep source facts separate from an analyst’s interpretation and from the model’s assumptions.

## Future study needs (deferred; not initiated)

Independent review and participant work remain Phase 4 dependencies. If later approved, a focused study should measure one primary outcome at a time, use cross-classified creators/content/products and language versions, preserve randomized assignment and non-attenders, collect baseline measures before exposure, define engagement windows, and record relevant missingness. Cognitive testing and translation equivalence are needed for Hindi, English and Tamil. Ethics/privacy determination, consent, recruitment and data retention must occur through the responsible institution. This document does not initiate those activities.
