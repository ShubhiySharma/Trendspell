# Trendspell Phase 4.2: Real-Audience Study Design

**Status:** historical research-design document. Its three-arm/testimonial-style proposal is superseded for the current feasibility instrument by the v0.3 questionnaire and exposure protocol (neutral control, educational, first-person story-form, promotional). No participants or observations are described here. Use the newer protocol for current operations; this document retains broader research questions and calibration limits.

## 1. Executive recommendation

The eventual target remains Indian adults aged 18–25 who consume beauty, skincare, or personal-care creator content on Instagram and/or YouTube. The active v0.3 cognitive/player feasibility instrument is English-only and uses a reduced baseline; Hindi/Tamil versions and geography/financial quotas are not active. This is an exploratory recruited sample, not nationally representative. Add offer-price modules and delayed behavior follow-up only after separate design and review.

Prioritize a few outcomes: QVE as a defined visible-exposure proxy, item-specific perceptions, consideration, and one event-derived study-player action. The current four-arm design estimates differences between the exact script packages and neutral control. It does not isolate general content-style effects or establish testimonial credibility; the first-person fictional script is not a testimonial.

Some restricted stage associations and randomized contrasts may be estimated after outcome/feature definitions are corrected and sample size is planned from pilot rates. The study cannot responsibly estimate all 47 beta terms at once. The current model’s individual exposure-attributed intention has no observable counterfactual label; continuous/ordinal perceptions are currently represented as sigmoid probabilities without target criteria; and certain product/creator features need respondent-by-product or respondent-by-creator measurements. Data collection cannot fix these structural issues by itself.

## 2. Current model facts

The inspected implementation contains 47 logistic coefficients: attention (6), relevance (2), trust (8), affordability (5), consideration (9), exposure-attributed intention (9), engagement (8). There are also four relevance-composite weights and four affordability configuration values (`spend_share`, `budget_reference_inr`, `price_reference_inr`, `budget_floor_inr`). Exact equations and inventory are documented in [`phase_4_behavioural_calibration_research.md`](phase_4_behavioural_calibration_research.md); public dataset feasibility is documented in [`phase_4_1_public_dataset_audit.md`](phase_4_1_public_dataset_audit.md).

```text
q_A = opportunity ? sigmoid(eta_A) : 0
q_R = sigmoid(beta_r0 + beta_rr * R_raw)
q_T = sigmoid(eta_T)
q_F = 1 if net_price == 0 else sigmoid(eta_F)
q_C_given_A = sigmoid(eta_C(q_R, q_T, q_F, viewer/product features))
q_C = q_A * q_C_given_A
q_delta = sigmoid(eta_delta(q_R, q_T, q_F, viewer/product features))
q_attributed = q_A * q_C_given_A * (1-q_0) * q_delta
q_total = q_0 + q_attributed
q_E_given_A = sigmoid(eta_E)
q_E = q_A * q_E_given_A
```

`q_R`, `q_T`, and `q_F` are continuous probabilities in code, not sampled states. Consideration and engagement are structurally gated by attention; engagement is independent of consideration. `q_0` is externally supplied, not a predicted submodel. Every calibration target needs its own observed outcome, denominator, feature timing and missingness rule. A post-view Likert score is not automatically the current binary target.

## 3. Objectives and research questions

### Objectives

1. Check comprehension and measurement equivalence across language versions.
2. Measure pre-exposure characteristics, including named creator familiarity/trust, category involvement, research habit, price traits and ad tolerance.
3. Estimate randomized contrasts for controlled content conditions; later, independently vary offer price/discount, format, language or sponsorship if feasible.
4. Link assignment and delivered exposure to item perceptions, consideration, intention and observable actions without treating intention as purchase.
5. Identify supported, redundant, nonidentified and outcome-incompatible Phase 2 terms.

### Questions and estimands

| Question | Type | Observation | Boundary |
|---|---|---|---|
| How often is assigned content rendered and how often does a predeclared viewing proxy occur? | Descriptive/predictive | Assignment, render, viewport/playback, attention event | Viewability is opportunity to see, not cognitive attention. |
| Do educational, testimonial-style and promotional packages change attention proxy or an action? | Randomized causal contrast | ITT arm risk differences/ratios | Only for these stimuli, setting and sample. |
| How do topic/need, language, format and usefulness relate to relevance? | Predictive; causal only for independently randomized components | Raw component features plus item-specific relevance | Composite weights require separate support; style labels do not identify them. |
| How do creator expertise, prior viewer–creator trust, message credibility and disclosure relate to trust? | Predictive and selected randomized contrasts | Pre/post trust, source/message measures, sponsor/disclosure assignment | These are distinct constructs. |
| Does trust relate to consideration? | Predictive/pathway | Consideration, trust, attention and assignment | Conditioning on post-treatment attention can induce selection; ITT is primary. |
| How do randomized price and discount affect affordability, consideration and intention? | Causal offer contrast | Exact offer, affordability judgment, choice/intention | Price consciousness alone is not price elasticity. |
| Does baseline intention predict later search, product exploration, cart or purchase? | Predictive/longitudinal | Baseline intention and dated follow-up | Association is not individual causal attribution. |
| Are effects stable across language, creator, platform and recruitment source? | Transport/measurement | Prespecified subgroup and held-out cluster analyses | Small cells/nonprobability recruitment limit claims. |

## 4. Population and recruitment

Eligibility: age 18–25, India, social-media user of Instagram and/or YouTube, and recent consumption of beauty/skincare/personal-care creator content (define “recent” before recruitment). Record platform use rather than requiring both platforms. Age band is a study choice, not a universal generation definition. Beauty-content consumers do not represent nonconsumers; people reachable online/through colleges differ from others. Define metro/non-metro criteria explicitly. Quotas do not make the sample nationally representative.

Recruit through multiple colleges/community organizations and an opt-in online panel or community channels across several cities and non-metro locations. Record recruitment source, location category, language, platform and eligibility route. Use quotas for variation, not population inference. Avoid one-campus dominance. Compensation must not depend on favorable responses, clicking, buying or supplying transaction proof. Report screened, eligible, randomized, rendered, completed and followed-up counts and source-specific missingness. Weighting cannot repair unobserved coverage by itself.

## 5. Three connected components

### A. Pre-exposure baseline

Measure only necessary demographics; understood/preferred language; platform and usage; format preferences; creator-following; category involvement; brand awareness, prior use and recency; research behavior; ad tolerance; price consciousness; optional broad financial/budget bands; and general creator trust. For each assigned creator, record familiarity and viewer-specific trust before exposure. Measure product-specific baseline intention/consideration with a stated horizon. This baseline observation is not automatically calibrated `q_0`; that input remains external until a separate model is approved.

Candidate measures require translation, licensing and cognitive review. Ohanian’s 15 semantic-differential items cover perceived expertise, trustworthiness and attractiveness; they measure source attributes, not prior relational trust between a viewer and named creator ([1990](https://doi.org/10.1080/00913367.1990.10673191)). The revised 10-item Personal Involvement Inventory has evidence for product/ad/purchase involvement, with much validation focused on product categories; it is not a content-relevance outcome ([Zaichkowsky, 1994](https://www.sfu.ca/~zaichkow/JA%2094.pdf)). Lichtenstein et al. distinguish price constructs and report predictive validity for marketplace responses; price consciousness is neither affordability nor individual elasticity ([1993](https://doi.org/10.1177/002224379303000208)). English validation does not establish Hindi/Tamil equivalence.

### B. Randomized content exposure

For the first style experiment, assign one primary stimulus per participant between subjects. This avoids carryover, comparison-demand and fatigue. Block/randomize by language comprehension, platform strata and creator/stimulus block. Each creator should appear in all style conditions within a block; cross creator and style. Use multiple creators/stimuli if the sample can support them. If there are few creator levels, treat them as fixed sampled stimuli and limit claims.

The active exposure protocol supersedes these historical condition descriptions. Current conditions are neutral control plus one fixed educational, first-person story-form or promotional text script. The script package includes wording specificity/perspective and is the treatment; one script per arm means inference is limited to these exact packages. The current feasibility study does not vary sponsorship, platform, language, format or price. Do not adjust for post-treatment mediators in the primary total-effect analysis.

Use a consistent research-player delivery, not a claim about native platform algorithms. Log assignment, render, eligibility, viewport/playback, completion and actions. To estimate platform-match or format-match, vary those factors independently and use an exposure context that actually supports the claim. A neutral player cannot estimate native feed/platform behavior.

All sponsored content must be truthfully disclosed. Only test compliant disclosure placements/prominence after ethics and advertising review. To identify sponsorship separately from disclosure, cross sponsor status with compliant disclosure variants and keep creative fixed. Keep promotion intensity separate. Keep price fixed in core style trial; randomize price in a later, justified module.

### C. Behavioral follow-up

Define one primary binary engagement outcome as at least one qualifying observed action, such as click for more information, save/bookmark, share or follow, with a fixed action list, action opportunity and window. Preserve raw action events as secondary data. Immediate post-view measures can include relevance, creator/message credibility, trust, consideration and stated intention.

A proposed 7-day opt-in follow-up can capture additional searches, exploration and product-page visits. A proposed 30-day follow-up can ask about purchase and optionally accept redacted evidence. These windows are design hypotheses; pilot category cycle and burden, then preregister. Distinguish portal logs, self-report, merchant confirmation and receipt evidence. Nonresponse or missing evidence is unknown, not “no purchase.” Do not collect social handles or require account access.

## 6. Measurement framework

| Construct | Operational measure | Candidate method | Related terms | Limitation |
|---|---|---|---|---|
| Exposure/attention | Assignment, eligible render, viewport/playback, predeclared viewing event | Instrumented player; optional consented eye-tracking validation subset | `beta_a0`, `beta_ap`, `beta_af`, `beta_ae`, `beta_as`, `beta_ax` | Proxy ≠ mental attention. Set threshold before inspecting outcomes. IAB/MRC guidance asks for transparent signal interpretation and distinguishes attention from viewability ([2025 guidelines](https://www.iab.com/wp-content/uploads/2025/11/IAB_MRC_Attention_Measurement_Guidelines_November_2025.pdf)). |
| Relevance | Need/topic, language, format and usefulness inputs retained separately; item-specific response | Do not threshold Likert post hoc | `beta_r0`, `beta_rr`, four weights | Current logistic probability lacks a defined binary criterion. |
| Source credibility | Expertise/trustworthiness, attractiveness kept separate | Ohanian 15-item candidate, subject to review | `beta_tc` | Creator-level and potentially multidimensional; need multiple creators. |
| Relational creator trust | Pre-exposure respondent × named creator trust; post measure separately | Candidate relational items require review | `beta_tv` | “Unfamiliar” is not neutral trust. |
| Message/disclosure trust | Item clarity, message credibility, disclosure status/clarity | Item-specific rating plus recorded randomized disclosure | `beta_td`, `beta_ts`, `beta_tsd`, `beta_tq` | Avoid overlap and empty sponsor × disclosure cells. |
| Affordability | Exact-offer affordability judgment and/or constrained choice | Direct offer response; optional broad category budget band | `beta_f*`, affordability constants | No single validated scale assumed. Not purchase. |
| Price consciousness | Baseline low-price orientation plus response to randomized price levels | Candidate price-consciousness items; randomized offers needed for slope | `beta_fs`, `beta_delta_s` | Related trait is not elasticity. |
| Consideration/intention | Product-specific response at baseline and post exposure, fixed horizon | Ordinal/continuous scale unless a binary event is justified in advance | `beta_c*`, `beta_delta*`, external `q_0` | Intention is not conversion. Conditional-on-attention is a selected population. |
| Engagement | At least one defined observed action with opportunity | Event log | `beta_e*` | Intention to act ≠ observed action. |
| Involvement | Product/category relevance/motivation | 10-item PII candidate after validation | `beta_ci`, `beta_delta_i` | Not content relevance; current normalized coding is assumed. |
| Familiarity/research | Recognition, use, recency; bounded search/comparison behavior | Baseline objective/behavior items | `beta_cb`, `beta_delta_b`, `beta_ch` | Familiarity ≠ brand credibility; current habit bins need evidence. |
| Risk/value | Respondent × product perceived risk/value | Item-specific measures; PERVAL is 19-item and developed for retail durable products, so transport to skincare needs validation ([Sweeney & Soutar, 2001](https://doi.org/10.1016/S0022-4359(01)00041-0)) | `beta_ck`, `beta_cv`, `beta_delta_k`, `beta_delta_v` | Current product-only value feature may not represent personal perception. |
| Follow-up/purchase | Dated search/page/cart/purchase, source/evidence level | Logs, optional self-report/receipt | Validation target, not automatically a current beta | Sparse and selectively verified; separate from intention. |

Spears and Singh assess purchase-intention measures and psychometric validity, but their items still require adaptation and validation in this population/stimulus ([2004](https://doi.org/10.1080/10641734.2004.10505164)). This framework is not a final questionnaire. Check item rights, translation, scoring, burden and factor structure before use.

## 7. Factors, controls and stimulus source

The core style contrast estimates package effects. It does not separately estimate usefulness, quality, entertainment, CTA, creator expertise or disclosure terms. For those, independently manipulate/measure the component with support and avoid post-treatment mediator adjustment in total-effect models.

Language should be randomized only among participants who understand both versions; use reviewed parallel translations and test measurement equivalence. Comparing monolingual groups does not isolate language causally. Format should vary within creator/content blocks while platform is held fixed. Platform needs real compatible delivery or a clearly defined mock-up, with narrow claims. Sponsorship/disclosure variation must remain truthful and compliant. A later price module should vary net price and discount framing independently enough to identify their contrasts; reference prices must be genuine. Do not ask precise income unless necessary.

Several consenting real creators provide ecological source variation but bring familiarity/fame, niche and creator clustering. Fictional standardized profiles reduce prior familiarity but may not produce natural trust. A later main experiment can use several consenting, lower-familiarity creators with scripted content per block, measure baseline familiarity and pretest source traits. If using fiction in a pilot, label it fictional. Never fabricate an endorsement/testimonial or alter appearance to remove a confound.

## 8. Sampling and sample size

| Stage | Planning range | Supports | Does not establish |
|---|---:|---|---|
| Cognitive interviews | 5–8 per language (15–24) | Comprehension, translation, response process | Prevalence, factor validation, coefficients |
| Instrument/player pilot | 60–90 total | Completion, missingness, logging, item distributions, floor/ceiling signals | Stable measurement invariance or main-study power |
| Randomized feasibility pilot | 120–180 total | Render/action rates, separation, randomization, variance and attrition | Many language × style × price interactions |
| Exploratory main study | 600–900 budgeting range only | Selected preregistered contrasts if events/levels support them | Guaranteed power, all 47 slopes, population estimates |

With three style arms, 600–900 means 200–300 assigned per arm before loss; language/platform/creator subdivisions reduce information. A 120–180 pilot has only 40–60 per style arm before attrition. Treat ranges as planning scenarios, not proof of sufficiency.

Before fixing N, specify primary estimand, smallest practically important effect, event prevalence/scale variance, allocation, number of arms, attrition, multiplicity and cluster structure. Use simple power/precision methods for a simple randomized contrast and simulation for crossed/mixed designs. Prediction-model sample needs depend on prevalence, predictor complexity and anticipated performance; “10 events per variable” is not a universal rule ([Riley et al., 2020](https://www.bmj.com/content/368/bmj.m441)). The pilot should inform event-rate and design simulations. More viewers do not compensate for too few independent creators/products. Repeated rows are not independent participants.

## 9. Statistical plan

Preregister the primary outcome, denominator, assignment contrast, features, exclusions, non-render treatment, missingness and subgroup hypotheses. Keep all randomized participants in ITT; report non-render separately. Distinguish assignment-level, delivered-exposure and attentive-subset estimands. Report absolute probability differences in percentage points and relative contrasts separately with denominators. Do not claim causality for observational trait coefficients. Report intervals, counts and cluster counts, not only p-values.

| Outcome | Candidate analysis | Safeguard |
|---|---|---|
| Attention proxy | Logistic/binomial model among eligible opportunities; mixed effects only with adequate repeated/cluster levels | ITT risk contrast primary; render failure separate. |
| Relevance/trust/credibility | Ordinal or suitable continuous/latent model after measurement checks | Do not fit current binary-logit q_R/q_T without compatible binary criteria. |
| Affordability | Ordinal/binary offer response or choice model with randomized price/discount | Price response only on observed randomized support; distinct from purchase. |
| Consideration/intention | Ordinal if ordinal; logistic only for justified prespecified binary target; baseline-adjusted ITT | Report unconditional ITT and conditional-attention pathway separately. |
| Engagement | Logistic model for at least one action, with opportunity defined | Distinguish no action from no opportunity. |
| Follow-up/purchase | Longitudinal binary/ordinal; time-to-event only with dates/events sufficient | Nonresponse, no proof and no event differ. |
| Prediction calibration | Frozen compatible target; held-out participants and preferably creators/items/products/time; calibration intercept/slope, plots, Brier/log loss | No random row split across repeated entities; in-sample fit is not validation. |

Use participant-clustered uncertainty for repeated observations. Crossed creator/stimulus effects require enough levels; otherwise restrict inference to sampled stimuli. Group validation folds by participant and hold out creators/items where transfer is the target. Predefine missingness analysis; never encode missing post-exposure responses as zero/no purchase. Label mediation and subgroup tests exploratory unless specifically powered. Sampling uncertainty is distinct from uncertainty about provisional coefficients and model form.

## 10. Observation-to-coefficient mapping

This maps observations, not guarantees of estimation. `D` means directly measurable after target definition; `P` proxy/association only; `N` not identified by the core study. Every item additionally needs adequate variation, events and independent clusters. Beta names follow current Phase 2 source.

### Attention

| Coefficient | Required observation/variation | Core-study status |
|---|---|---|
| `beta_a0` | Eligible opportunity and predeclared binary attention proxy at reference features | P: intercept depends on reference coding and player exposure. |
| `beta_ap` | Platform-match variation and proxy under compatible platform delivery | N in neutral player. |
| `beta_af` | Baseline format preference × independently assigned format and proxy | P; avoid collinearity with platform/style/quality. |
| `beta_ae` | Pre-exposure ad tolerance and proxy over trait range | P; observational association. |
| `beta_as` | Randomized sponsorship × ad-tolerance interaction, same creative and truthful disclosure | N absent sponsor contrast. |
| `beta_ax` | Assigned exposure intensity/dose and proxy | N absent randomized/defined dose; dwell time is partly outcome. |

### Relevance and composite weights

| Parameter | Required observation/variation | Core-study status |
|---|---|---|
| `beta_r0` | Defined relevance event at reference feature values | N until binary criterion defined; ordinal ratings imply other link. |
| `beta_rr` | Compatible target and computed `R_raw` over independent feature range | P; composite/weights may be nonidentified. |
| `relevance_weight_topic` | Need/topic profile × independently varying topic and relevance response | P; multiple combinations needed. |
| `relevance_weight_language` | Bilingual participant, randomized language, relevance response | N from cross-group comparison alone; translation equivalence needed. |
| `relevance_weight_format` | Preference × randomized format and relevance response | P; format repeats in other stages and may double-count. |
| `relevance_weight_usefulness` | Separately assigned/measured usefulness, distinct from quality/entertainment, plus response | P; style label alone insufficient. |

Weights sum to one. If only the composite is observed, its weights and `beta_rr` may not be separable; either independent component variation or a defensible fixed weighting rule is required.

### Trust

| Coefficient | Required observation/variation | Core-study status |
|---|---|---|
| `beta_t0` | Defined trust target at reference conditions | N until target/link fixed. |
| `beta_tc` | Multiple creators, source expertise/trustworthiness, trust target | P; creator-level confounding/few levels. |
| `beta_tv` | Pre-exposure viewer × named creator trust and post trust outcome | P; unfamiliar ≠ neutral. |
| `beta_tf` | Crossed creators/products and independently measured creator-product fit | N in one-product design. |
| `beta_td` | Disclosure clarity variation and trust response | P; keep truthful/compliant. |
| `beta_ts` | Randomized sponsor status with creative/disclosure held fixed | N absent sponsor treatment. |
| `beta_tsd` | Sponsor × compliant disclosure factorial and trust response | N absent crossed cells. |
| `beta_tq` | Independent item clarity measure/manipulation and trust response | P; post-view clarity rating may be mediator. |

### Affordability and constants

| Parameter | Required observation/variation | Core-study status |
|---|---|---|
| `beta_f0` | Offer-specific compatible affordability target at reference values | N until outcome defined. |
| `beta_fb` | Category budget/spend-share and varied budget support | N in style study; broad self-report may be noisy. |
| `beta_fp` | Randomized net price and affordability target | N absent offer module. |
| `beta_fs` | Price trait × budget-relative randomized price and target | N absent adequate price/budget range. |
| `beta_fd` | Discount fraction varied apart from net price, genuine reference price | N absent offer module. |
| `spend_share` | Category-specific spend/allocation and defined period, or external justified fixed assumption | Not recovered from one affordability rating. |
| `budget_reference_inr` | Explicit normalization/reference anchor | Must be fixed/justified or constrained; not silently learned. |
| `price_reference_inr` | Explicit price normalization anchor | Same. |
| `budget_floor_inr` | Principled stability/reference floor | Configuration assumption; sensitivity only, not behavioral coefficient. |

### Consideration

| Coefficient | Required observation/variation | Core-study status |
|---|---|---|
| `beta_c0` | Defined consideration target and explicit attention/assignment denominator | N until target/link fixed. |
| `beta_cr` | Compatible measured/predicted relevance plus consideration | P; current q_R lacks observed target. |
| `beta_ct` | Compatible trust measure plus consideration | P; source/relational/message trust differ. |
| `beta_cf` | Offer affordability varying across randomized offers plus consideration | N in core style trial. |
| `beta_ci` | Baseline category/product involvement and consideration | P; validate scale/coding. |
| `beta_cb` | Baseline awareness/familiarity/use separate from credibility | P; variation and outcome required. |
| `beta_ch` | Pre-exposure category research behavior and consideration | P; current low/medium/high coding unvalidated. |
| `beta_ck` | Respondent × offer perceived risk distinct from trust/value | P; needs multiple offers/products. |
| `beta_cv` | Respondent × product value plus consideration | N if kept as product-only scalar. |

### Exposure-attributed intention

| Coefficient | Required observation/variation | Core-study status |
|---|---|---|
| `beta_delta0` | Baseline/post intention, randomized control/assignment, fixed horizon | N as individual caused outcome; group ITT contrast is possible. |
| `beta_delta_r` | Compatible relevance plus assignment and intention change | N for current individual q_delta. |
| `beta_delta_t` | Compatible trust plus assignment and intention change | N for individual attribution; pathway association only. |
| `beta_delta_f` | Offer-specific affordability and randomized offer plus intention | N absent offer module and target change. |
| `beta_delta_v` | Respondent × product value and baseline-adjusted randomized intention contrast | N if value is product-only. |
| `beta_delta_b` | Baseline familiarity and randomized exposure/intention endpoint | P as moderator association; no individual counterfactual. |
| `beta_delta_i` | Baseline involvement and randomized exposure/intention endpoint | P as moderator; q_delta target issue remains. |
| `beta_delta_k` | Baseline product-specific risk and randomized exposure/intention endpoint | P as moderator; requires distinct measure. |
| `beta_delta_s` | Random price × baseline price trait × intention | N absent price module; overlaps affordability price terms. |

### Engagement

| Coefficient | Required observation/variation | Core-study status |
|---|---|---|
| `beta_e0` | Defined any-action outcome and same action opportunity/attention gate | P; report unconditional and conditional estimands. |
| `beta_ef` | Preference × independent format variation and action | N in one-format design; possible overlap with attention/relevance. |
| `beta_eu` | Usefulness distinct from quality/entertainment and action | P; post-treatment rating is not randomized cause. |
| `beta_eq` | Quality feature varied/measured apart from style/usefulness and action | P. |
| `beta_eh` | Entertainment separated from style package and action | P. |
| `beta_es` | Pre-exposure social engagement propensity and action | P; define scale/window. |
| `beta_ec` | Independently varied CTA and action opportunity | N if CTA bundled with promotion. |
| `beta_ep` | Sponsor × promotion-irritation feature and action | N in core; irritation is post-treatment and likely mediator. |

The same perception can feed multiple stages only if its measurement actually matches the Phase 2 probability feature. Plugging same-sample estimated stage scores into later logits as error-free inputs understates uncertainty. A style contrast does not identify all slopes in these tables.

## 11. Privacy, ethics and data quality

Obtain institutional ethics, privacy/legal, advertising and creator-permission reviews before recruitment. Obtain separate consent for participation, follow-up, receipt evidence and sensor-based attention. Explain study-player logs. Use pseudonymous IDs; separate contacts/compensation; encrypt storage and transfer; limit access; define withdrawal, retention and deletion; avoid releasing re-identifiable row-level data. Ask broad financial bands only when necessary, offer “prefer not to answer,” and avoid exact income, credentials, handles, precise location and unnecessary health/skin diagnosis data. If proof is volunteered, give redaction instructions and delete source images on schedule. No proof is not evidence of no purchase.

Exclude under-18s. Review the then-effective [Digital Personal Data Protection Act, 2023](https://www.meity.gov.in/static/uploads/2024/02/Digital-Personal-Data-Protection-Act-2023.pdf) provisions/rules, notices, lawful basis, rights, safeguards and retention at launch; provisions can have notified commencement dates. This is not legal advice. Predefine duplicate/eligibility checks, failed renders, event ordering, missingness, invalid-response flags and whether each leads to exclusion or sensitivity analysis. Do not drop randomized participants because their behavior disagrees with hypotheses.

## 12. Expected evidence gaps

1. Recruited convenience/opt-in participants do not support all-India representativeness.
2. Research player stimuli do not reproduce platform feed algorithms or real creator-audience history.
3. Stated intention/clicks do not validate actual purchase or repeat behavior.
4. Even 600–900 people may not support 47 slopes, interactions, language effects and sparse events with few creator/product clusters.
5. Source credibility scales do not directly measure relational trust, message credibility or disclosure understanding.
6. Translated scale equivalence is unknown until tested.
7. Self-reported budgets, habits and familiarity have recall/reporting error and nonrandom missingness.
8. A few offers cannot establish general price response or affordability constants.
9. Individual exposure-attributed intention is unobserved; randomization identifies average assignment contrasts, not each person’s counterfactual.
10. Generalization to other creators, products, languages, platforms and periods needs independent levels and later validation.

## 13. Model decisions before calibration

Do not alter the model in this task. Before calibration:

1. Define compatible targets/links for relevance, trust and affordability. Use ordinal/continuous outcomes if that is what is observed; do not post hoc dichotomize.
2. Redefine individual exposure-attributed intention as a population-level randomized contrast, or retain it explicitly as a scenario assumption. Keep `q_0` externally supplied unless a separate baseline model is approved.
3. Align perceived value/risk/affordability with respondent × product × offer; align trust with respondent × creator.
4. Separate creator source credibility, prior relational trust, message credibility and disclosure. Review overlapping relevance components and repeated format/language/usefulness paths.
5. Resolve price-term overlap and identify or justify spend-share/reference constants; one offer cannot identify them.
6. Separate causal assignment effects from predictive associations involving post-treatment perceptions.
7. Propagate uncertainty through q_R/q_T/q_F into downstream stages rather than treating estimated probabilities as known.
8. Report assignment-level total effects separately from attention-conditioned pathways; attention is post-treatment selection.

## 14. Execution sequence

1. Choose one primary estimand and resolve outcome/feature mismatches.
2. Freeze a data dictionary with field, unit, source, timing, denominator, missingness and coefficient map.
3. Obtain ethics/privacy/advertising/creator review.
4. Conduct 5–8 cognitive interviews per language.
5. Run 60–90 person instrument/player pilot; assess feasibility, not definitive validation.
6. Run 120–180 randomized feasibility pilot; estimate event/render rates, treatment separation, variance, attrition and cluster burden.
7. Simulate main-study precision using pilot results and planned clusters; narrow scope if feasible N is inadequate.
8. Run preregistered main experiment, preserving assignment/nonrender records and reproducibility metadata.
9. Analyze ITT and stage outcomes; label trait associations as such.
10. Propose a small versioned empirical parameter set only where target/feature/validation match; preserve provisional set.
11. Validate on later participants and held-out creators/products before broadening claims.

## 15. Final assessment

**1. Can the study estimate any of the 47 betas?** Potentially a limited subset, after outcome and feature clarification, adequate variation and design-specific sample planning. Strongest first evidence is for randomized style-package contrasts and selected stage-specific terms, not all component slopes. Do not promise a count before pilot rates, event counts and independent creator/stimulus levels are known.

**2. Which remain unidentifiable?** In the core study: `beta_ap` (native platform), `beta_as`/`beta_tsd` (sponsor-disclosure factorial unless added), `beta_ax` (dose), `beta_tf` (crossed creator-product), most `beta_f*` and budget constants (dedicated offer module), all `beta_delta*` as individual causal intention, and product-value/risk terms if retained as product-only values. Separate engagement terms need independent variation. Intercepts also need a fixed outcome/reference/denominator. Section 10 lists every beta and condition.

**3. Minimum viable first study?** Multilingual cognitive/instrument pilot plus randomized one-exposure between-subject style experiment, pre-exposure baseline, defined attention proxy, item-specific relevance/trust/consideration, one logged engagement event, controlled creator/product/price/disclosure blocks, and more than one creator/stimulus if inference requires it. Choose one primary estimand. Defer dedicated price and purchase follow-up modules.

**4. What first?** Resolve estimands and measurement mismatches; freeze data dictionary, outcomes, translation and stimulus blocks; obtain ethics/privacy/ad review; then start cognitive interviews. Do not recruit the main sample or fit coefficients first.

**5. What model changes before calibration?** Match links to outcomes; reformulate/limit individual q_delta; make value/risk/affordability and creator trust features match their respondent-item units; separate trust constructs; resolve price overlap and relevance-weight identification; define uncertainty propagation. Do not force mismatched data into the current equations.

## 16. References

- IAB & Media Rating Council. (2025). *Attention Measurement Guidelines, Version 1.0*. [Guidelines](https://www.iab.com/wp-content/uploads/2025/11/IAB_MRC_Attention_Measurement_Guidelines_November_2025.pdf). Industry guidance, not proof any one signal measures mental attention.
- Lichtenstein, D. R., Ridgway, N. M., & Netemeyer, R. G. (1993). “Price Perceptions and Consumer Shopping Behavior: A Field Study.” *Journal of Marketing Research*, 30(2), 234–245. [DOI](https://doi.org/10.1177/002224379303000208).
- Ohanian, R. (1990). “Construction and Validation of a Scale to Measure Celebrity Endorsers’ Perceived Expertise, Trustworthiness, and Attractiveness.” *Journal of Advertising*, 19(3), 39–52. [DOI](https://doi.org/10.1080/00913367.1990.10673191).
- Riley, R. D., Snell, K. I. E., Ensor, J., et al. (2020). “Calculating the sample size required for developing a clinical prediction model.” *BMJ*, 368:m441. [Article](https://www.bmj.com/content/368/bmj.m441).
- Spears, N., & Singh, S. N. (2004). “Measuring Attitude Toward the Brand and Purchase Intentions.” *Journal of Current Issues & Research in Advertising*, 26(2). [DOI](https://doi.org/10.1080/10641734.2004.10505164).
- Sweeney, J. C., & Soutar, G. N. (2001). “Consumer perceived value: The development of a multiple item scale.” *Journal of Retailing*, 77(2), 203–220. [DOI](https://doi.org/10.1016/S0022-4359(01)00041-0).
- Government of India. *Digital Personal Data Protection Act, 2023*. [MeitY official PDF](https://www.meity.gov.in/static/uploads/2024/02/Digital-Personal-Data-Protection-Act-2023.pdf).
- Zaichkowsky, J. L. (1994). “The Personal Involvement Inventory: Reduction, Revision, and Application to Advertising.” *Journal of Advertising*, 23(4), 59–70. [Paper](https://www.sfu.ca/~zaichkow/JA%2094.pdf).
- Trendspell repository: [`phase_4_behavioural_calibration_research.md`](phase_4_behavioural_calibration_research.md), [`phase_4_1_public_dataset_audit.md`](phase_4_1_public_dataset_audit.md), `src/trendspell/behavioural/parameters.py`, `features.py`, `probabilities.py`.
