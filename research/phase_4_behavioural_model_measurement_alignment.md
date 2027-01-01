# Trendspell Phase 4 — Behavioural Model and Measurement Alignment

**Status:** research and architecture analysis only. No equations, coefficients, implementation code, questionnaires, or participant data were changed. The analysis compares current Phase 2 code with the Phase 4.2 study design, Phase 4.3 instruments, Phase 4.4 pilot plans, Phase 4.5 data dictionary, and Phase 4.6 calibration methodology.

**Decision status update (Phase 4 measurement alignment):** The outcome, q0/q_delta, feature-level and randomized-exposure recommendations in `phase_4_measurement_decision_register.md` supersede the “unresolved” proposals below for instrument/protocol planning. They do not modify Phase 2 equations or establish coefficient compatibility. The current code remains a provisional simulation model; ordinal field outcomes are not direct labels for its Bernoulli probabilities.

**v0.3 remediation status:** The active questionnaire, JSON, consent and QVE event contract are summarized in `phase_4_remediation_report.md`. This alignment audit contains historical pre-remediation “changes required” sections; use the remediation report for whether those documentation findings were addressed. Phase 2 semantics remain unchanged: `q_0` is external, BASE26 is stated baseline likelihood, POST11 is post-exposure stated intention, `q_delta` is a simulated conditional transition, and actual purchase is distinct and not collected by v0.3.

## 1. Executive summary

The current engine is a useful provisional **synthetic scenario model**, but its probability labels do not yet correspond to observed outcomes in the proposed instruments. The main blockers are structural, not just small-sample issues:

1. **Relevance, trust and affordability are sigmoid probabilities, but the instrument collects ordinal ratings and does not define binary events for these probabilities.** Relevance and trust are also computed for every simulation even if there was no exposure/attention. An audience cannot report its experienced response to unseen content. The model must define whether they are conditional on delivered exposure, attention, or are abstract potential-response scores.
2. **Consideration and engagement have binary logistic equations conditional on attention, while the questionnaire’s consideration is a five-category rating and the engagement button is a study-player action.** The latter can be a valid pilot behavior, but it is not ordinary social-platform engagement. The structural equations are plausible only after outcome/denominator definitions are frozen.
3. **The `q_delta` equation is not an individually observable causal effect.** In code it is sampled only after attention, consideration and a negative baseline-intention draw. Thus its defensible probability interpretation is a conditional probability of a simulated transition under the model. Randomized data can estimate a population average effect of assignment on intention, not which individual’s intention was caused by content. The present `q_total` is a valid union probability only under strong transition assumptions; it is not an empirically identified causal conversion probability.
4. **Several feature units do not match the constructs.** `product_value` is stored on a Product although perceived value varies by viewer × product × offer; viewer `creator_trust` is not tied to a named creator; monthly discretionary budget is not skincare-category budget; `platform_match` is an input with no current instrument measure; brand familiarity, risk and involvement live in scenario inputs without standardized measurement.
5. **Most terms are not ready for coefficient estimation.** Some can be measured in a pilot; many require randomized variation or repeated/crossed observations; others require a different outcome model or feature definition. The design must not turn all 47 coefficients into targets just because they exist in code.

The smallest defensible redesign is a stage-specific model with: (a) a binary, explicitly operationalized attention proxy among eligible exposure opportunities; (b) ordinal models for relevance, trust and offer affordability if ordinal items remain; (c) a clearly defined consideration endpoint and separate study-player action outcome; (d) participant, creator, stimulus and product effects only when the design supplies enough levels/repeats; and (e) randomized arm-level intention contrasts instead of individual `q_delta` attribution. Actual purchases must be a separate outcome, not an interpretation of stated intention.

**Current status:** no coefficient is ready for calibration from the existing questionnaire as written. Several are ready to be refined and measured in cognitive/instrument pilots. No human participant research should begin until the gates in Sections 9–10 are resolved and approved.

## 2. Sources inspected and scope

Inspected the nine requested research documents, current Phase 2 feature preparation, probability calculation, parameter schema, input/output models, individual decision sampler, and Phase 1 Creator/Viewer models. Source-level claims below refer to those files; they do not assume a research document overrides executable behavior.

Relevant methodological evidence:

- McCullagh’s ordinal regression work models ordered categories without treating them as equally spaced numerical scores, supporting an ordinal link when outcomes are ordered ratings rather than prespecified binary events ([McCullagh, 1980](https://doi.org/10.1111/j.2517-6161.1980.tb01109.x)).
- In a potential-outcomes framework, only the outcome under the treatment actually received is observed for each individual; a randomized comparison supports average effects, not ordinary individual counterfactual attribution ([Hernán & Robins, *Causal Inference: What If*](https://www.hsph.harvard.edu/miguel-hernan/wp-content/uploads/sites/1268/2024/01/hernanrobins_WhatIf_2jan24.pdf)).
- IAB/MRC distinguishes viewability (opportunity to see) from attention (whether/extent an ad is seen or heard) and calls for transparent measurement signals ([2025 guidelines](https://www.iab.com/wp-content/uploads/2025/11/IAB_MRC_Attention_Measurement_Guidelines_November_2025.pdf)). A study-player viewport/playback event should therefore be labeled an operational proxy unless direct attention validation is conducted.

## 3. Existing model interpretation

### 3.1 Implemented equations and their implied outcomes

For one viewer, creator, content item, product and scenario, current Phase 2 computes:

```text
q_A = opportunity ? sigmoid(eta_A) : 0
q_R = sigmoid(beta_r0 + beta_rr * R_raw)
q_T = sigmoid(eta_T)
q_F = 1 if net_price == 0 else sigmoid(eta_F)
q_C_given_A = sigmoid(eta_C(q_R, q_T, q_F, viewer/product inputs))
q_C = q_A * q_C_given_A
q_delta = sigmoid(eta_delta(q_R, q_T, q_F, viewer/product inputs))
q_attributed = q_A * q_C_given_A * (1-q_0) * q_delta
q_total = q_0 + q_attributed
q_E_given_A = sigmoid(eta_E)
q_E = q_A * q_E_given_A
```

`sigmoid(η)` is a probability only when the modeled target is a Bernoulli event with a defined population, time and denominator. A sigmoid applied to a composite score does not establish that score as an empirical probability.

### 3.2 Conditional dependency and sampled outcomes

| Output | Implemented probability interpretation | Sampling branch in `decisions.py` | Current measurement match |
|---|---|---|---|
| `attention` / `q_A` | Binary attention event conditional on an exposure opportunity; structural zero without opportunity | Draw attention | Instrument specifies logs but exact attention rule/threshold remains open. A logged viewability event is not automatically attention. |
| `relevance` / `q_R` | Continuous sigmoid output, not conditional on attention or even an observed exposure in code | Not sampled as a binary state | POST02–04 are ordinal perceptions after exposure; no binary criterion or no-exposure behavior defined. |
| `trust` / `q_T` | Continuous sigmoid output, not conditional on exposure/attention in code | Not sampled as a binary state | POST05–07 are custom ordinal ratings; no binary trust event. Named-creator baseline and message credibility are different measures. |
| `affordability` / `q_F` | Sigmoid of price/budget/sensitivity, except hard-coded 1 when net price is zero; no attention condition | Not sampled as an affordability state | BASE28/POST19 are ordinal subjective affordability ratings; category budget is not measured. |
| `consideration_given_attention` | Bernoulli probability of sampled consideration conditional on sampled attention | Draw only if attention is true | Questionnaire uses ordinal BASE27/POST10, not the binary outcome in the equation. |
| `engagement_given_attention` | Bernoulli probability of engagement conditional on sampled attention; independent of consideration | Draw only if attention is true | POST12 can create a binary study-player action, but not real platform engagement. Attention proxy and action opportunity still need frozen rules. |
| `attributed_intention_given_consideration` | Despite field name, the sampler draws q_delta only after attention, consideration and baseline intention=false | Draw only if all three gates pass | No participant-level observed “attributed” label; post intention is 0–100 stated intention. |
| `q_0` / baseline intention | Externally supplied `[0,1]` scenario value | Bernoulli baseline-intention draw | BASE26 is a subjective 0–100 stated likelihood, not a calibrated chance of actual purchase. |
| `q_total` | Union probability under baseline-intention plus a mutually exclusive incremental intention branch | Boolean OR of sampled baseline and incremental events | No observed total binary outcome corresponding to the union and no evidence that baseline intent cannot decline. |

Engagement and consideration are correctly independent branches **in the current sampler**: both require attention but neither gates the other. This is structurally plausible if each is a distinct binary action/response and both have equal observation opportunity. The model should not use consideration as a prerequisite for engagement without evidence.

## 4. Outcome and probability-link audit

### 4.1 Attention

**What is predicted:** probability of a binary event called attention, given a content exposure opportunity and predictors. It is zero if opportunity is false. **Questionnaire outcome:** study-player logs can observe assignment, render, visible/playback, focus and action events. The current Phase 4.3 protocol has not frozen the event definition, viewport threshold, playback rule, foreground/presence rule or technical-failure denominator. Its self-reported POST01 is diagnostic, not the same event.

**Link fit:** logistic regression fits an observed binary proxy event. It does not prove the proxy measures cognitive attention. For participant-level experimental effects, assignment-level ITT should be primary; a model conditional on observed attention is a selected post-assignment analysis. `beta_a0` depends on a fixed reference and the delivery/player context. `beta_ap`, `beta_af`, `beta_as`, and `beta_ax` need real variation; the current prototype holds platform, format, sponsor status and exposure dose fixed. `beta_ae` needs a coherent pre-exposure ad-tolerance construct; the draft items are new and unvalidated.

### 4.2 Relevance

**What is predicted:** the code returns `q_R = sigmoid(β_R0 + β_Rr R_raw)` for every simulation. It does not say “conditional on attention.” Yet perceived relevance is an experience of a particular content item; the proposed POST02–04 items are asked after exposure and may be unanswerable or not applicable when a viewer did not see/process content. The study’s primary outcome is ordinal (five response categories), and there is no predeclared binary relevance event.

**Link fit:** current logistic form is not matched to those ordinal responses. Options are to (a) define a substantively defensible binary relevance event before collection and keep logistic form, with information loss; or (b) restructure q_R as an ordinal response distribution / latent perception score and fit an ordinal model. The latter better matches current questions but means q_R is no longer the same kind of probability and its use in the consideration equation must be redesigned. Do not threshold Likert responses after looking at data.

**Conditionality:** if relevance is an input to `q_C|A`, the cleanest sequential definition is relevance response conditional on a successfully delivered/attended exposure under an explicitly operational rule. However, conditioning on a treatment-affected attention proxy changes the estimand and is not an ITT causal effect. A model may still estimate a conditional predictive distribution; report it separately and standardize/marginalize when estimating assignment-level population outcomes.

**Independent inputs:** `R_raw` is a weighted combination of topic match, language match, format match and assigned usefulness. BASE05B gives topic-interest candidates, BASE01–02 give language, BASE05 gives format preference, and POST14 usefulness is a post-treatment perception, not an independently assigned usefulness input. The prototype keeps format/language fixed. If `β_Rr` and weights are jointly estimated, normalization `Σw=1` helps define the parameterization, but full-rank independent variation and a compatible relevance target are still required; correlated/bundled items make component effects unstable or not separately supported.

### 4.3 Trust

**What is predicted:** `q_T` is a continuous sigmoid value from creator credibility, viewer-creator trust, creator-product fit, disclosure clarity, sponsorship, their interaction and item clarity. It is computed whether content was seen or not. The likely observed construct is a response to a source/message after exposure, not an unconditional probability that a person “trusts” in the abstract.

**Link fit:** current logistic form needs a binary trust criterion, which the instrument does not provide. POST05–07 are new ordinal perception items; use ordinal/continuous models as appropriate, or define a binary event before fielding. Baseline creator trust items are a different construct from post-message trust. Ohanian source credibility has three dimensions (expertise, trustworthiness, attractiveness) in its setting; it is not prior relational trust between a viewer and a named creator. The current scalar `creator.credibility_score` cannot automatically be calibrated from a mix of these items.

**Conditionality:** current `q_T` is not attention-gated. For a content-specific post-exposure perception, either define q_T conditional on delivered exposure (or attendance, if that construct is required) or redefine it as a pre-exposure source-trust propensity. Do not blend these into one outcome. Disclosure clarity of a fictional research notice is not ad-disclosure clarity; the prototype fixes `sponsored=false`, so β_Ts and β_Tsd have no treatment variation.

**Independent inputs:** creator-level credibility needs several creator identities/ratings; viewer-specific trust needs participant × named creator baseline records; fit needs creator × product/category crossings; sponsorship and disclosure need separately varied compliant assignments; message clarity needs independent variation if a causal coefficient is desired. Current proposed prototype has no such crossed design.

### 4.4 Affordability

**What is predicted:** code computes a continuous probability from category budget, net price, price sensitivity and discount fraction, with q_F forced to 1 when net price is zero. This is not gated on attention. It could be interpreted as probability that a viewer reports an offer affordable under a specified criterion, but no criterion exists yet. The instrument uses ordinal offer-affordability ratings, not a binary outcome.

**Link fit:** an ordinal model is the natural match to BASE28/POST19; a binary logit is possible only if an exact yes/no “affordable for me at this offer” outcome is predeclared and justified. The present zero-price rule hard-codes all zero-price offers as affordable; that is a model assumption, not an observed relationship. It is mathematically safe, but the outcome must be limited to monetary affordability if retained; no-price offers can still have access or non-monetary costs.

**Inputs:** product price/discount are item/offer attributes; budget and price sensitivity are participant or participant × category attributes; affordability judgment is participant × product × offer. BASE24 is broad personal spending only and must not be used as category budget. `spend_share` and budget/reference constants are not measured. A single fixed hypothetical ₹299 offer cannot identify price/discount slopes. `β_Fp`, `β_Fs`, and `β_Fd` require independent offer variation; the price and discount transformations are mathematically related and need careful design/parameterization. q_F being estimated from the same price/budget inputs then included as a predictor of consideration also creates generated-predictor uncertainty and possible redundancy.

## 5. Purchase intention and q_delta

### 5.1 Exact current interpretation

Code first samples a Bernoulli `baseline_intention ~ Bernoulli(q_0)`. It samples consideration only if attention is true. It samples “attributed intention” only if attention is true, consideration is true, baseline intention is false, and a draw is below q_delta. Thus the sample branch corresponds to:

```text
q_delta ≈ P(new simulated intention = 1
             | attention = 1, consideration = 1,
               sampled baseline intention = 0, current model inputs)
q_attributed = P(A=1) * P(C=1 | A=1) * P(B0=0)
               * P(new simulated intention=1 | A=1,C=1,B0=0,...)
q_total = P(B0=1 OR new simulated intention=1)
```

If each factor is a correctly specified conditional probability in that order and the two intention branches are mutually exclusive, `q_total` is a mathematically bounded union probability. `q_total ≤ 1` follows from construction. `q_attributed` is not a causal estimand just because it is named “attributed”; q_delta is not trained on an observed causal label. The `IndividualBehaviouralResponse` name `attributed_intention_given_consideration` is incomplete because the actual gate also requires attention and no baseline intention.

### 5.2 Why the causal reading fails

Observed post-exposure intention cannot reveal what that same person would have intended at the same time without the assigned content. Randomized control/treatment can estimate a population average assignment effect. It cannot label a given individual’s post-exposure intention as “caused by this content.” Moreover, simply observing new intentions among exposed baseline non-intenders does not subtract spontaneous change, repeated-survey effects, or change that would have happened under control. The proposed 0–100 BASE26/POST11 is stated likelihood, not a Bernoulli event or actual purchase; the 5-category consideration response is also not the sampled binary state.

Even the noncausal transition interpretation needs more data: baseline and follow-up target must be the same product, price, intention wording and time horizon; an observed transition/no-transition outcome must exist; attention and consideration must be measured compatibly; and a control condition is needed to separate background transition from exposure-associated transition. Conditioning on post-assignment attention/consideration further changes the population and can introduce selection.

### 5.3 Recommended replacement

Do not preserve individual `q_delta` as an empirical causal probability. Use two distinct objects:

1. **Baseline stated intention:** retain the pre-exposure response (preferably its raw ordinal/0–100 form). If `q_0` remains an externally supplied probability, label it a scenario input and do not claim the survey calibrated it without calibration against a well-defined binary event.
2. **Exposure effect:** estimate a population-level randomized contrast for post-exposure intention, with baseline intention used as a pre-treatment covariate/precision adjustment. For a binary endpoint: `τ_z = E[Y_post | assigned z] − E[Y_post | assigned control]` (the ITT risk difference). For an ordinal endpoint, report a prespecified distributional/ordinal contrast or marginal category probabilities. A baseline-nonintender transition contrast may be secondary, comparing randomized arms, but it is still a group effect.

For prediction rather than causal attribution, a revised model could estimate `P(Y_post=1 | assigned content z, baseline Y0, X, item/creator effects)` for a truly binary post endpoint. It must not be called q_delta or “incremental conversion” unless the target and causal meaning are separately established. If a total post-intention probability is needed, predict the post endpoint directly; do not add q_0 plus an attribution term under an unsupported no-decline assumption. Actual purchase requires a separate binary/time-to-event endpoint and follow-up source.

## 6. Feature granularity audit

| Level | Current fields/definitions | Alignment issue and recommendation |
|---|---|---|
| Viewer `i` | `monthly_discretionary_budget`, global `price_sensitivity`, global `creator_trust`, `ad_tolerance`, `purchase_research_habit`, content format preferences, interests, product preferences; also `shopping_frequency`, `discount_responsiveness` | Price tendency and trust can vary by category/offer/creator. `shopping_frequency` and `discount_responsiveness` are currently unused. Keep stable traits in X_i only if instrumented, but do not assume they fully explain pair-specific response. |
| Creator `c` | `credibility_score`, `authenticity_score`, category fit map, platform, format/language/audience traits | `authenticity_score` is unused; credibility scalar hides source dimensions. Keep source attributes at creator level and have multiple creators if estimating creator-level effects. |
| Viewer × creator `i,c` | Current viewer `creator_trust` is a scalar on Viewer | It is not keyed to creator. Use a relational record `{participant_id, creator_id, pre_exposure_trust, familiarity, timestamp, measure_version}`. Do not reuse one general trust score for every creator. |
| Content/stimulus `s` | Format, languages, topic terms, exposure opportunity/intensity, sponsored/disclosure, usefulness, clarity, quality, entertainment, CTA, irritation | These are mostly assigned content characteristics. Preserve as stimulus-versioned metadata. Perceived usefulness/quality/clarity after exposure are responses, not the same assigned field. `sponsored=false` for current fictional prototypes. |
| Product `p` | Product/brand/category, price, discount, `product_value` | Price/discount and product descriptors are product/offer-level. `product_value` is ambiguous: if it means consumer perceived value, it is not product-level. Rename/restructure or define an objective attribute; do not silently use viewer response as one shared Product scalar. Product claims and exact characteristics are not represented in current Product model. |
| Viewer × product × offer `i,p,o` | Currently not a first-class record; scenario has one viewer+product plus free scalar inputs | Perceived value, perceived risk, brand familiarity, affordability, budget-relative price and consideration should be keyed to viewer, brand/product, offer, time and condition as applicable. Keep pre-exposure value/risk separate from post-exposure mediators. |
| Scenario/case `i,c,s,p` | `platform_match`, `category_involvement`, `perceived_risk`, `brand_familiarity`, `social_engagement_propensity`, `q_0` | These fields are passed per simulation but lack provenance/time/relationship keys. Define a typed measurement row with construct, source, timing, instrument version and missingness. Platform match is computed/provided, not collected by BASE03 alone. `q_0` needs an exact item/offer/horizon. |

Recommended conceptual data unit for one response is a long-format **participant × assignment × stimulus × product/offer × occasion** record with keys to separate participant traits, creator identity, stimulus version, product and offer. Store measured outcomes and assigned fields in separate columns/tables. Do not put post-treatment perceptions into pre-treatment viewer state. Preserve raw values and store derived features with mapping version.

### Existing code fields that are not empirically represented by this instrument

`platform_match` (BASE03 is platform usage only), category-specific budget, monthly discretionary budget, `spend_share`, budget/price references, product category budget share, `creator_product_fit` across creators/products, `item_clarity` as an assigned feature, `exposure_intensity` variation, discount fraction variation, `call_to_action` variation, and native platform delivery. The instrument does collect candidates for viewer topic interests, language, formats, involvement, research behavior, price orientation, ad tolerance, creator relational trust, optional brand experience, self-reported social actions, offer affordability, risk/value perceptions, post relevance/trust/usefulness/quality/entertainment/irritation and a study-player action. Several are new/unvalidated, ordinal, post-treatment, or different in unit from the code field.

### Input dependence and double-use

`format_match` enters attention, relevance composite and engagement; usefulness enters relevance composite and engagement; relevance and trust outputs then feed consideration and q_delta; price/budget/sensitivity feed both affordability and q_delta while q_F also feeds consideration. This repeated use is not automatically invalid in a structural model, but terms are highly dependent and need correct joint/sequential modeling and uncertainty propagation. The single style-package manipulation cannot disentangle usefulness, quality, entertainment, CTA or format effects. Same-survey post-treatment ratings used as features and outcomes can also create common-method association and mediator/endogeneity problems. Do not interpret those slopes as independently causal.

## 7. Proposed revised behavioural architecture

Keep the smallest defensible stages and match each outcome type. This proposal changes model definitions conceptually; it does not implement them.

### 7.1 Inputs and effects

- Stable participant traits: `X_i` (language/platform use, baseline involvement, research habit, price orientation, ad tolerance).
- Pair-level baseline: `T_i,c` (pre-exposure trust/familiarity for named creator), `F_i,b` (brand familiarity), and baseline intention/consideration `Y0_i,p,o`.
- Product/offer attributes: `P_p`, `O_p` (category, product/claim version, list price, discount, net price, verified offer date).
- Assigned content/stimulus: `S_s` (creator, style, language, format, CTA, sponsor/disclosure, dose, objective content coding) with exact version.
- Repeated/cluster structure: participant, creator, stimulus and product IDs. Add participant random intercepts only for repeated responses; creator/stimulus/product effects need enough independent levels. If only one item/product/creator, treat it as fixed and limit inference.

### 7.2 Outcome stages

**Attention:** define a binary event `A_ijs` for a successful exposure opportunity `O_ijs=1`. Fit a Bernoulli/logit model to the operational proxy, not to “true mental attention.” Record delivery failures separately. Randomized assignment ITT is primary; conditional attention analyses are secondary.

**Relevance and trust:** measure after successful content delivery, and if using an attention-gated pathway, explicitly define the responding population (e.g., measured attention proxy positive). Keep ordinal item/scale outcomes as ordinal response distributions, for example a cumulative-link model with thresholds; do not call its latent score q_R/q_T probability without defining an event. If the product requires scalar inputs downstream, derive and label expected normalized scores from the fitted model and propagate uncertainty; this is a revised architecture. Published ordinal regression models use ordered categories without pretending intervals are equal ([McCullagh, 1980](https://doi.org/10.1111/j.2517-6161.1980.tb01109.x)).

**Affordability:** model the response to a specific offer `O_p` at participant × offer level. Keep an ordinal affordability judgment, or preregister a binary affordability criterion and use logistic regression. Include randomized price/discount offers and a properly measured budget/price trait if estimating price response. Affordability is separate from consideration and purchase; do not hard-code q_F as real consumer accessibility without validation.

**Consideration and engagement:** if retaining binary equations, define direct binary outcomes and the same opportunity/denominator in every arm. Then the sequential factorization may be `P(A=1|X,Z)`, `P(C=1|A=1,X,Z,...)` and `P(E=1|A=1,X,Z,...)`, with `P(C=1)=P(A=1)P(C=1|A=1)` and `P(E=1)=P(A=1)P(E=1|A=1)`. If five-category consideration remains, use an ordinal model and remove the current binary q_C interpretation. Engagement remains a separate branch, not conditional on consideration. Distinguish study-player action from real platform behavior.

**Intention and purchase:** model baseline intention and post intention as the same specified target/horizon, with assignment randomized. Report average ITT contrasts and possibly baseline-nonintender transition contrasts. Do not use individual q_delta. Actual purchase is a separate endpoint with time window, item identity, return/cancel rule and evidence type; only use it when data and consent support it.

### 7.3 Repeated and clustered observations

For future repeated exposure/offer tasks, include participant-level correlation and item/creator/product clustering. A simple mixed model may use random intercepts where the number of clusters supports estimation; treatment slopes by creator/person require more levels and data. A 120–180 feasibility pilot should estimate operational/event ranges, not identify a high-dimensional random-effects model. If main-study N cannot support crossed effects, restrict claims to fixed sampled stimuli rather than assume general creator/product effects.

## 8. Coefficient-level readiness matrix

Categories: **Ready for measurement** means an observable outcome and field are already defined; **Requires revised measurement** means a construct/outcome or scale needs definition/validation; **Requires experimental identification** means the predictor needs randomized independent variation; **Requires additional behavioral observations** means needed rows, levels, prices or follow-up do not exist; **Not independently identifiable** means model terms are aliased/redundant under current parameterization/design; **Requires model restructuring** means the coefficient’s outcome/feature or causal interpretation does not match the current equation. Each row has one primary status; a secondary limitation may also apply. No coefficient is classified as ready for calibration from current instruments.

| Parameter | Current model target/feature | Instrument status | Readiness | Reason / decisive next evidence |
|---|---|---|---|---|
| `beta_a0` | Attention event intercept | Attention proxy rule not frozen | Requires revised measurement | Freeze binary event, eligibility and denominator; an intercept is context/reference-specific. |
| `beta_ap` | `platform_match` | Platform-use days only | Requires experimental identification | Native compatibility or clearly defined platform treatment must vary; usage is not match. |
| `beta_af` | `format_match` | Preference measured; prototype format fixed | Requires experimental identification | Cross preference with assigned formats and attention outcomes. |
| `beta_ae` | `ad_tolerance` | Three custom items, unvalidated/direction check | Requires revised measurement | Establish coherent baseline measure and mapping to `[0,1]`; then observe attention. |
| `beta_as` | sponsor × (1−tolerance) | Sponsor status fixed false | Requires experimental identification | Truthful sponsor contrast with same creative and baseline tolerance range. |
| `beta_ax` | `exposure_intensity` | One fixed exposure | Requires experimental identification | Randomize/define dose before outcome; do not use dwell time as assigned intensity. |
| `beta_r0` | Logistic intercept for relevance event | Ordinal relevance items only | Requires model restructuring | Define a defensible binary relevance event or replace Bernoulli logit with ordinal/continuous model. |
| `beta_rr` | `R_raw` slope | Composite components partly measured, no compatible target | Not independently identifiable | Target mismatch and correlated components; joint estimation with four weights needs full-rank support and a fixed normalization interpretation. |
| `beta_t0` | Logistic intercept for trust event | Ordinal custom items | Requires model restructuring | Define binary trust criterion or use ordinal/continuous response model. |
| `beta_tc` | Creator credibility | Custom post-source items; published source scale not inserted | Requires additional behavioral observations | Need several creators and source measures distinct from relational trust, plus trust outcome. |
| `beta_tv` | Viewer–creator prior trust | New BASE08–10 items, one neutral pilot profile | Requires revised measurement | Validate named-creator relational trust and keep one record per participant × creator. |
| `beta_tf` | Creator–product fit | No crossed creator/product measure | Requires experimental identification | Cross creators and product categories/offers; fit cannot be a constant. |
| `beta_td` | Disclosure clarity | Research disclaimer check only | Requires experimental identification | Use valid sponsor disclosure variants and assigned clarity metadata; recognition is not assignment. |
| `beta_ts` | Sponsorship main effect | `sponsored=false` in prototype | Requires experimental identification | Randomize/observe truthful sponsor status with same content/creator. |
| `beta_tsd` | Sponsorship × disclosure clarity | No crossed sponsor/disclosure cells | Requires experimental identification | Factorial compliant design with independent variation and sufficient cells. |
| `beta_tq` | Item clarity | POST14 perception, post-treatment | Requires revised measurement | Independently code/manipulate clarity or treat post rating as descriptive mediator; define compatible trust outcome. |
| `beta_f0` | Logistic affordability intercept | Ordinal affordability judgment | Requires model restructuring | Choose direct binary affordability criterion or ordinal model; preserve zero-price assumption as explicit assumption if retained. |
| `beta_fb` | Category-budget transform | Personal spend band only; not category budget | Requires additional behavioral observations | Measure a justified category budget/spend measure or constrain it externally; protect financial privacy. |
| `beta_fp` | Net-price transform | One hypothetical price | Requires experimental identification | Randomize plausible exact net prices for a real/defined offer and measure affordability. |
| `beta_fs` | Price sensitivity × budget-relative price | Trait proxy only; no price/budget variation | Requires experimental identification | Repeated randomized price levels plus a valid baseline trait and defensible budget. |
| `beta_fd` | Discount fraction | No discount variation | Requires experimental identification | Independently vary truthful list/net price framing; avoid reference-price deception. |
| `beta_c0` | Binary consideration intercept conditional on attention | Five-category rating | Requires model restructuring | Define a direct binary event/threshold before fielding or use an ordinal model. |
| `beta_cr` | q_R in consideration logit | q_R has no observed binary target | Requires model restructuring | Reconcile first-stage relevance outcome/link and propagate uncertainty into consideration. |
| `beta_ct` | q_T in consideration logit | q_T has no observed binary target | Requires model restructuring | Separate trust constructs and match outcome/link before downstream use. |
| `beta_cf` | q_F in consideration logit | q_F ordinal judgment mismatch / derived predictor | Requires model restructuring | Define q_F target and avoid treating estimated first-stage q_F as error-free. |
| `beta_ci` | Product/category involvement | New 3-item draft; no validated score | Requires revised measurement | Use reviewed PII or validate new items and specify normalized feature mapping. |
| `beta_cb` | Brand familiarity | Asked only for real brand; fictional pilot not applicable | Requires revised measurement | Use pre-exposure recognition/use/recency keyed to actual brand/product, not brand credibility. |
| `beta_ch` | Research habit coded Low/Medium/High as 0/.5/1 | Frequency items are new/ordinal | Requires revised measurement | Validate time window and coding; current equal spacing is an assumption. |
| `beta_ck` | Perceived risk | Two new suitability/comparison items | Requires revised measurement | Define risk domain and respondent × product measure; the current scalar can collapse distinct risks. |
| `beta_cv` | `product_value` | Questionnaire measures respondent × offer; Product holds scalar | Requires model restructuring | Re-key/rename product value or change model feature to viewer × product × offer. |
| `beta_delta0` | q_delta intercept for attributed intention | No participant counterfactual label | Requires model restructuring | Replace with randomized group contrast or retain q_delta only as provisional scenario transition. |
| `beta_delta_r` | q_R predicting q_delta | Relevance target mismatch plus no causal label | Requires model restructuring | Do not estimate in individual attribution equation; fit an intention outcome model with defined estimand. |
| `beta_delta_t` | q_T predicting q_delta | Trust target mismatch plus no causal label | Requires model restructuring | Same; mediation needs additional assumptions and measurement. |
| `beta_delta_f` | q_F predicting q_delta | Affordability target mismatch and no causal label | Requires model restructuring | Same; separate randomized offer effect from attributed intent. |
| `beta_delta_v` | Product value predicting q_delta | Viewer × offer value vs product field | Requires model restructuring | Correct unit and remove/redefine q_delta before fitting. |
| `beta_delta_b` | Brand familiarity predicting q_delta | Real-brand baseline only; no individual causal target | Requires model restructuring | Could be a prespecified moderator for arm-level intention effect, not individual attributed event. |
| `beta_delta_i` | Involvement predicting q_delta | New unvalidated measure; no individual causal target | Requires model restructuring | Could moderate average randomized effect if powered; not current q_delta label. |
| `beta_delta_k` | Risk predicting q_delta | New proxy; no individual causal target | Requires model restructuring | Define risk and use as moderator/predictor of post intention, not attribution. |
| `beta_delta_s` | Price sensitivity × budget-relative price in q_delta | No randomized price or category budget | Requires model restructuring | First replace q_delta; then estimate a price interaction from randomized offers. |
| `beta_e0` | Binary any engagement conditional on attention | Study-player action can be logged | Requires revised measurement | Freeze equal action opportunity and define proxy domain; not actual platform engagement. |
| `beta_ef` | Format match | Format preference only; fixed stimulus format | Requires experimental identification | Vary format independently and cross with preference; avoid duplication with attention/relevance. |
| `beta_eu` | Assigned usefulness | POST18 is post-treatment perception | Requires revised measurement | Code/manipulate assigned usefulness independently or treat perception as mediator, not causal feature. |
| `beta_eq` | Assigned quality | POST15 is post-treatment perception | Requires revised measurement | Define independent content-quality coding/assignment and support variation. |
| `beta_eh` | Assigned entertainment | POST16 post-treatment perception | Requires revised measurement | Separate from style package and measure/assign independently. |
| `beta_es` | Social engagement propensity | BASE32 self-report, unvalidated | Requires revised measurement | Specify actions/window and validate trait/behavior mapping. |
| `beta_ec` | CTA feature | CTA fixed across prototype arms | Requires experimental identification | Randomize CTA presence/strength with equal opportunity and an action outcome. |
| `beta_ep` | sponsor × promotion irritation | Sponsorship false; irritation post-treatment | Requires experimental identification | Requires sponsor variation and pre-treatment/assigned irritation construct; post-treatment irritation is a mediator/response. |

### Non-beta parameters

| Parameter | Status | Reason |
|---|---|---|
| `relevance_weight_topic` | Requires experimental identification | Topic variation and a compatible relevance target required. |
| `relevance_weight_language` | Requires experimental identification | Randomized language among bilingual respondents plus translation equivalence. |
| `relevance_weight_format` | Requires experimental identification | Format preference × assigned format variation. |
| `relevance_weight_usefulness` | Not independently identifiable | Usefulness must vary separately from quality/style and relevance target; normalized weights need full-rank support. |
| `spend_share` | Requires additional behavioral observations | Current budget band is not category spend allocation. |
| `budget_reference_inr` | Requires model restructuring | Choose/justify a scale anchor or reparameterize; not a free behavioral effect. |
| `price_reference_inr` | Requires model restructuring | Same; exact reference coding must be prespecified. |
| `budget_floor_inr` | Requires model restructuring | Numerical floor is a configuration assumption; justify and sensitivity-test rather than “estimate” from respondents. |

## 9. Changes required before cognitive testing

The English draft can be discussed in expert review, but cognitive testing should use a coherent version with these changes first:

1. Correct the stale scoring reference in Phase 4.3: it names `B_PRICE_3`, whereas the questionnaire labels the reverse-direction item `BASE19`. Resolve whether BASE19 remains, reverse-code it, or remove it; freeze one version across Markdown and JSON.
2. Remove ambiguity about survey order: show named creator identity/profile before creator familiarity/trust, then product card before product-level baseline items, then randomize style. Freeze which creator is used for pilot and what creator information is shown.
3. Decide whether custom POST relevance, trust, affordability and consideration items remain ordinal outcomes. Do not imply q_R/q_T/q_F are measured binary labels. Keep source credibility, viewer–creator trust and message credibility separately named.
4. Clarify that BASE24 personal spending is context only; it cannot produce category budget. Do not ask/derive a budget-to-spend-share mapping in cognitive interviews unless a separate privacy-reviewed measure is proposed.
5. Specify consistent item IDs, prompts, response anchors and missing codes in the human-readable questionnaire and `instrument_spec.json`; grouped item keys should be expanded if survey software import is intended.
6. Separate the unvalidated ad-tolerance items’ intended direction and avoid computing a composite before cognitive response review. The custom involvement, price, risk and value items are candidates only.
7. Keep the story-form prototype unmistakably fictional and not a testimonial. The cognitive-test task must ask participants if that distinction is understood.
8. State that the study-player `open info`/`save` event is a study action and that there is no native platform or purchase behavior in the fictional pilot.

These edits belong to the instrument owner’s next authorized instrument revision. No questionnaire was edited in this alignment task.

## 10. Changes required before participant recruitment and main study

1. Resolve outcome definitions/links: attention proxy; ordinal versus binary relevance/trust/affordability/consideration; engagement action and opportunity; exact intention target/horizon.
2. Replace or formally limit individual q_delta and q_total interpretation. If using randomized intention effects, specify control, treatment, baseline adjustment, analysis population and ITT estimand. If retaining the union transition model as a simulation assumption, label q_delta noncausal and do not call it empirically calibrated.
3. Add respondent × creator and respondent × product/offer keys; decide which inputs are pre-treatment, assigned stimulus attributes, post-treatment mediators or outcomes.
4. Design independent variation for each coefficient intended for causal estimation: format, platform, dose, sponsorship/disclosure, price/discount, CTA, and style components. Do not try to identify those from bundled three-arm style scripts.
5. Select a real, rights-cleared product/offer and creator strategy if affordability or purchase behavior is in scope. Substantiate claims and testimonials. The present fictional stimuli are limited to comprehension/player feasibility.
6. Define category-specific budget measure or avoid claiming the current affordability transform is calibrated. Revisit correlated price terms, discount/reference-price coding and scale anchors.
7. Decide whether q_R/q_T/q_F are ordinal latent outcomes, scores or binary-event probabilities, then align downstream consideration equations and uncertainty propagation.
8. Complete translation/cognitive review, ethics/privacy approval, consent/contact/retention/compensation, creator and stimulus permissions, data-security and event-logging QA.
9. Use pilot data to determine event frequencies, cluster counts and sample-size requirements for a small set of primary estimands. Do not carry over 600–900 as an assured sample size or fit all 47 terms by default.
10. Preregister primary estimand, outcomes, denominator, exclusions, missingness, randomization, subgroup claims, model and validation split before main collection.

## 11. Final calibration-readiness assessment

### Conceptual problems identified

- Logistic outputs for q_R/q_T/q_F do not match the proposed ordinal measures or have defined binary labels.
- q_R/q_T are calculated without exposure/attention although proposed observations are post-exposure experiences.
- q_C and q_E conditional Bernoulli models do not match ordinal consideration and need an operational attention/action protocol.
- q_delta’s sampled transition branch is coherent only as a conditional simulation transition; no individual causal/attributed outcome exists.
- q_total is a model-implied union probability under preserved baseline intention and mutually exclusive new-intention branch assumptions; it is not observed post intention and cannot be called conversion.
- Feature levels mix participant, creator, product, offer and respondent×entity concepts; same-sample estimated upstream probabilities and downstream logits need uncertainty-aware estimation.
- Current instruments hold multiple predictors fixed/bundled and do not provide independent variation for many coefficients.

### Which equations are defensible?

- `q_A` can be defended as a binary probability of a **defined attention proxy among eligible opportunities**, not latent attention. It is structurally zero when opportunity is absent.
- `q_C = q_A × q_C|A` and `q_E = q_A × q_E|A` are defensible probability factorizations when C and E are binary, A is a defined event, and conditional outcome denominators are valid. The proposed ordinal consideration item requires an ordinal model or a separately justified binary endpoint. Study-player action is a narrow engagement proxy.
- The `q_F` logistic form could be defended as probability of a clearly defined binary offer-affordability response; the current five-category response requires ordinal modeling or a prior threshold decision. The zero-price hard rule is only an assumption.
- q_R/q_T could be logistic probabilities if directly defined binary targets existed and were measured after exposure. They do not currently.

### Which equations need revision?

q_R/q_T must be made exposure-aware and matched to ordinal or binary criteria; q_F requires an explicit affordability target and a respondent×offer input definition; q_C needs a binary endpoint or ordinal form; q_delta/q_attributed/q_total should be replaced by an outcome model plus population-level randomized contrasts (or kept only as an explicitly noncausal scenario transition); `product_value` and pair-specific trust need revised data levels; price and relevance parameterizations need identifiability checks.

### Does q_delta have a defensible interpretation?

**As a conditional simulated transition probability, yes, under the exact sampler gates and explicit assumptions. As an individual causal/exposure-attributed intention probability estimated from the proposed questionnaire, no.** RCT arm contrasts can estimate average assignment effects; they cannot identify each person’s exposure-caused intention. Without a control contrast, new intention among exposed baseline non-intenders also includes background changes.

### Can the questionnaire identify the required parameters?

No. It can collect candidate measures and feasibility signals, not all parameters. It has no native platform, dose, format, CTA, sponsor/disclosure, price/discount or creator×product variation; no category budget; only ordinal perceptions for several sigmoid outputs; and no individual attribution outcome. It supports cognitive testing and a narrowly scoped fictional instrument/player pilot after edits, not calibration.

### What must be resolved before cognitive interviews?

The reverse-item ID/scoring mismatch, exact item order and creator identity presentation, item/spec parity, construct labels and response anchors, fictional/testimonial distinction, and the planned use of ordinal responses. Complete participant-facing contact/consent details only after institution is identified; cognitive sessions themselves still require appropriate approved consent and privacy handling.

### What must be resolved before the main study?

The outcome/link and q_delta decisions; feature granularity; target population and real/fictional stimulus strategy; independent treatment variation; price/budget/privacy measure; translations; event thresholds; ethics/privacy/advertising approvals; pilot-derived sample-size analysis; and preregistered estimands/analysis. These are required before recruitment, not merely before regression.

### Is Trendspell ready for actual participant research?

**Not ready for the randomized pilot or main audience study.** It is close to a scoped cognitive-testing preparation stage, once the Phase 4.3 instrument inconsistencies are resolved and the institution has approved participant materials. Human cognitive interviews still require consent and ethical/privacy procedures. The current fictional pilot could test comprehension and player operations but cannot support behavioral calibration. Do not begin participant recruitment under the current drafts.

## References

- Hernán, M. A., & Robins, J. M. *Causal Inference: What If*. [Author-hosted edition](https://www.hsph.harvard.edu/miguel-hernan/wp-content/uploads/sites/1268/2024/01/hernanrobins_WhatIf_2jan24.pdf).
- IAB & Media Rating Council (2025). *Attention Measurement Guidelines, Version 1.0*. [PDF](https://www.iab.com/wp-content/uploads/2025/11/IAB_MRC_Attention_Measurement_Guidelines_November_2025.pdf).
- McCullagh, P. (1980). “Regression Models for Ordinal Data.” *Journal of the Royal Statistical Society: Series B*, 42(2), 109–142. [DOI](https://doi.org/10.1111/j.2517-6161.1980.tb01109.x).
- Trendspell repository: `src/trendspell/behavioural/features.py`, `probabilities.py`, `decisions.py`, `parameters.py`; `src/trendspell/models/behavioural.py`, `scenario.py`, `content.py`, `creator.py`, `viewer.py`; Phase 4 research/instrument documents cited above. Repository code is implementation evidence, not empirical evidence.
