# Trendspell Phase 2: Audience Behaviour Engine design

**Status:** research and architecture proposal; no Phase 2 implementation.  
**Scope:** a synthetic response by one Phase 1 viewer to one specified creator, content item, product, and exposure opportunity.  18–25 is the current synthetic population range; neither inputs nor outputs represent India nationally or estimate real-market conversion.

## 1. Executive overview

Use an interpretable conditional probability model with explicit branches. Attention is a structural prerequisite for exposure-attributed consideration and engagement. Relevance and trust are **continuous conditional probabilities/scores**, not sampled binary states. Their probabilities are passed into consideration as expected-value features; this avoids an extra random gate and gives one consistent dependency calculation. Consideration is a binary state sampled conditionally on attention. Engagement is a separate binary outcome, sampled conditionally on attention, for at least one defined action. Purchase intention distinguishes a pre-existing baseline from an exposure-attributed increment; false consideration means no exposure-attributed increment, while pre-existing intent can remain.

Use logistic links to map linear predictors to [0,1]. Return probabilities and intermediate features even when outcomes are sampled. Coefficients are unestimated design parameters. Named sets and a purely illustrative worked example make the math reviewable without presenting any coefficient as empirical. Simulated outcomes are conditional on assumptions and are not purchase transactions or conversion rates.

## 2. Phase 1 attributes we can reuse

Inspected schemas: `src/trendspell/models/creator.py`, `viewer.py`, and `population.py`; pairwise affinity is produced in `src/trendspell/population/affinity.py`.

| Existing field | Use | Boundary |
|---|---|---|
| Creator `credibility_score`, `authenticity_score` | Creator-source inputs to message credibility | Synthetic creator-level scores, not measured viewer-specific perceptions |
| Creator `niche`, `sub_niche`, `content_style`, `content_formats`, `content_languages`, `primary_language` | Topic, format, style, language feature construction | A specific item must have its own actual format/language/style |
| Creator `sponsorship_frequency` | Optional context for promotion familiarity | Does not replace item sponsorship/disclosure fields |
| Creator `brand_category_fit` | Creator-product-category fit | Missing key is unknown, not zero |
| Creator audience age/location/interests | Optional broad compatibility context | Not an observed audience distribution |
| Viewer `age` | Exploratory reporting/moderator only | No directional coefficient absent evidence; age is 18–25 |
| Viewer `preferred_language`, `understood_languages` | Language compatibility | Does not measure literacy or cultural resonance |
| Viewer `interests`, `product_preferences` | Topic/category need match | Overlap taxonomy requires curation |
| Viewer `city_type`, `state_or_region` | Optional segmentation | Never infer income or budget from geography |
| Viewer `monthly_discretionary_budget` | Individual monthly discretionary budget input | Synthetic individual amount; not household expenditure or income |
| Viewer `price_sensitivity`, `creator_trust`, `ad_tolerance`, `shopping_frequency`, `purchase_research_habit`, `discount_responsiveness` | Stage-specific viewer features | Synthetic controls, not empirical estimates |
| Viewer `content_format_preferences` | Format-match feature | Does not capture placement or viewing conditions |
| `AffinityRelationship` components / `affinity_score` | Creator-viewer context | The affinity weights 0.35/0.25/0.25/0.15 are Phase 1 assumptions, not Phase 2 response coefficients |

**Affinity anti-double-counting decision:** Phase 2 does not use the Phase 1 aggregate `affinity_score` in any initial response equation. The aggregate includes format compatibility, while attention and engagement already use item-level `format_match`; adding both would count format twice. Relevance independently uses item-level topic/need, language, format, and usefulness components, without the affinity aggregate or its constituents. Trust uses creator-product fit and source/message features, not affinity.

## 3. Additional scenario attributes

### 3.1 Viewer / viewer-pair

| Attribute | Definition and initial scale |
|---|---|
| Category involvement | Viewer’s involvement with product category, 0–1, scenario-defined |
| Perceived purchase risk | Viewer-product perceived downside, 0–1; optionally financial/performance/safety/social subdimensions |
| Brand familiarity | Viewer-brand familiarity, 0–1; distinct from brand liking or trust |
| Platform use | Whether/degree viewer uses the creator’s platform; categorical or 0–1 intensity |
| Social engagement propensity (optional) | Baseline tendency to perform social actions when attentive, 0–1 |
| Category spend share | Scenario share of the viewer’s individual monthly discretionary budget, 0–1; assumed, not observed |
| Baseline purchase intention | Viewer-product intent absent this content exposure, 0–1 probability; needed only for total-intent accounting |

Existing research habit can increase evaluation/search without necessarily increasing favorable intent. Viewer age remains descriptive unless an evidence-backed moderator is later specified. Household spend and individual disposable funds are not interchangeable.

### 3.2 Content item / exposure

Required: item ID, format, language(s), topic/category, exposure opportunity, sponsored/organic status, disclosure presence and clarity, item usefulness, item clarity/quality, and call-to-action if relevant. Optional: duration/placement, entertainment value, creator-product fit, and exposure intensity. Each 0–1 score needs anchors and provenance. Item attributes are not creator attributes.

### 3.3 Product / brand

Required: product ID/category, brand ID, list/display price in INR, actual discount in INR, product-category fit, and currency/price basis. Optional: perceived value, installments, availability, and purchase-risk dimensions. Familiarity is a viewer-brand pair attribute. Price/discount are product-offer attributes.

### 3.4 Missing values

For every required feature, either reject the incomplete scenario or use a documented neutral value plus an uncertainty flag. Never silently treat unknown as zero. In equations below, any feature marked required must be present. Optional features are omitted with their term omitted, not filled with a fabricated observation. A neutral imputation is an explicit scenario assumption and must be sensitivity-tested.

## 4. Shared notation and parameter policy

Let `v,c,x,p` denote viewer, creator, item, product. All normalized feature values are in [0,1], unless a unit is stated otherwise. `σ(z)=1/(1+exp(−z))`; `q=σ(η)`; `Bernoulli(q)` returns 1 with probability `q`. For numeric safety only, `clip(z,ε)=min(1−ε,max(ε,z))`; clipping is not a calibration procedure. Products such as `sponsored × disclosure_clarity` are interactions.

### Parameter configuration

Keep a versioned configuration object with a `parameter_set_id`, semantic version, effective date, provenance/status, units/coding version, coefficients and seeds policy. Proposed named sets:

| Set | Purpose | Coefficient policy |
|---|---|---|
| `review_placeholder_v0` | Architecture review only | Each coefficient is `UNSET`; cannot emit behavioural probabilities until a user-approved provisional table is supplied |
| `scenario_low_v0`, `scenario_base_v0`, `scenario_high_v0` | Future sensitivity scenarios | Coefficients must be explicitly supplied as **provisional assumptions**, with rationale and ranges; none are empirically established by this document |
| `worked_example_only_v0` | Arithmetic demonstration in §8 | Explicit invented teaching values; not a usable or empirical parameter set, not evidence, and not a default |

No coefficient values are inferred from the cited studies. If no outcome dataset exists, reviewers must approve provisional values/ranges before implementation. Sensitivity testing should vary intercepts, coefficient magnitudes/signs where uncertain, category spend share, feature coding, and missingness choices; report which outputs move and by how much. A later empirically fitted set must carry dataset/population/outcome provenance and validation results. Increment the model/config version whenever equations, coding, coefficients, or random-stream policy changes.

## 5. Stage equations

Every `β`/`κ` below is an explicitly named **provisional, unestimated coefficient**. Ranges are for inputs, not coefficients. Intercepts are on log-odds scale. These equations describe dependencies, not causal effects.

### 5.1 Attention

Let `platform_match`, `format_match`, `ad_tolerance`, `sponsored`, `exposure_intensity` all be [0,1]. `platform_match` is viewer platform use compatibility; `format_match` is item format versus viewer preference. `sponsored=1` means sponsored, 0 organic. `exposure_intensity` is a normalized scenario feature, not an impression count unless separately defined. Conditional on a valid exposure opportunity:

`η_A = β_A0 + β_Ap platform_match + β_Af format_match + β_Ae ad_tolerance − β_As sponsored(1 − ad_tolerance) + β_Ax exposure_intensity`

`q_A = P(A=1 | exposure opportunity, features) = σ(η_A)`.

If there is no platform/exposure opportunity, set `q_A=0` structurally. Sample `A ~ Bernoulli(q_A)` in outcome mode. `β_A0` is intercept; `β_Ap`, `β_Af`, `β_Ae`, `β_As`, `β_Ax` correspond to the terms shown. The sponsored interaction is a hypothesis; its sign is not established. All required features missing means reject the scenario; optional exposure intensity may be omitted with its term removed.

### 5.2 Relevance: continuous conditional probability, not sampled state

Define item-feature components in [0,1]: `topic_need_match` (item/product category against viewer interests/preferences), `language_match` (item language against understood/preferred languages), `format_match`, and `usefulness` (item-level usefulness). No affinity aggregate or affinity component enters this equation. Construct:

`R_raw = w_Rn topic_need_match + w_Rl language_match + w_Rf format_match + w_Ru usefulness`

with nonnegative provisional `w_Rn,w_Rl,w_Rf,w_Ru`, summing to 1. Then:

`η_R = β_R0 + β_Rr R_raw`

`q_R = P(relevant | A=1, features) = σ(η_R)`.

`R_raw` is a deterministic [0,1] feature composite; `q_R` is a conditional relevance probability in (0,1). Neither is sampled as a binary state. Downstream equations use `q_R` continuously. This prevents double-counting the composite and its components. `β_R0` is intercept, `β_Rr` is composite coefficient; `w` values are feature-construction assumptions, not fitted coefficients. If a required component is unknown, reject or apply the documented missing-value policy before calculating `R_raw`.

### 5.3 Trust/message credibility: continuous conditional probability, not sampled state

Use distinct source and message concepts:

- `creator_credibility` = Phase 1 creator score in [0,1].
- `viewer_creator_trust` = Phase 1 viewer’s baseline creator-trust trait in [0,1]; it is a viewer prior, not a second measurement of this message.
- `creator_product_fit` = creator-category/product fit in [0,1].
- `disclosure_clarity` = item disclosure clarity in [0,1]; `sponsored` is the item indicator.
- `item_clarity` = content message clarity in [0,1].

Creator credibility and viewer baseline trust enter once as distinct terms. Message-specific credibility is the output probability, not another input score; do not add a separate “message credibility” score alongside these predictors. Disclosure can alter message credibility conditionally on sponsored status; no universal direction is imposed.

`η_T = β_T0 + β_Tc creator_credibility + β_Tv viewer_creator_trust + β_Tf creator_product_fit + β_Td disclosure_clarity + β_Ts sponsored + β_Tsd sponsored·disclosure_clarity + β_Tq item_clarity`

`q_T = P(message trusted/credible | A=1, features) = σ(η_T)`.

`q_T` is continuous and is passed downstream; it is not Bernoulli-sampled. `β_T0` is intercept; `β_Tc`, `β_Tv`, `β_Tf`, `β_Td`, `β_Ts`, `β_Tsd`, `β_Tq` correspond to displayed terms. Existing creator authenticity may be reserved for a later alternative specification; adding it beside credibility requires a declared distinct construct and sensitivity check, because the two may overlap. Required unknown trust inputs require rejection or documented imputation.

### 5.4 Affordability: one selected formulation

Definitions and units:

- `price` (`P`): displayed/list price before this offer’s discount, INR, nonnegative.
- `discount` (`D`): actual monetary reduction for this offer, INR, `0 ≤ D ≤ P`.
- `price_net` (`P_net = P − D`): offer price after discount, INR.
- `discount_fraction` (`d = D/P` when `P>0`, otherwise `d=0`): unitless [0,1]. A zero-price item has no discount ratio by convention.
- `monthly_budget` (`B_m`): existing synthetic viewer monthly individual discretionary budget, INR/month, nonnegative.
- `spend_share` (`s`): scenario-assumed share of `B_m` available for this product category over the same month, [0,1]. It is not household expenditure or a measured category budget.
- `B_category = B_m · s`: assumed category-available funds, INR/month.
- `price_sensitivity`: Phase 1 viewer score [0,1].

Validate `P ≥ 0`, `0 ≤ D ≤ P`, `B_m ≥ 0`, `0 ≤ s ≤ 1`, `B_ref > 0`, `P_ref > 0`, and `ε_B > 0` before evaluating the equation. These constraints ensure `P_net ≥ 0`, `B_category ≥ 0`, `r ≥ 0`, and every logarithm argument is at least 1. If `P=0`, define `d=0`; then `P_net=0` and the offer is free. Set `q_F=1` structurally for `P_net=0` (the model does not include non-monetary costs). If `B_category=0` and `P_net>0`, use `max(B_category, ε_B)=ε_B`; the ratio remains finite, logs remain defined, and affordability can be very low but is not forced to exactly zero by the logistic equation. If both are zero, the free-offer rule applies.

Use only this selected equation (no parallel affordability formula):

`r = P_net / max(B_category, ε_B)`

`η_F = β_F0 + β_FB log(1 + B_category / B_ref) − β_FP log(1 + P_net / P_ref) − β_FS price_sensitivity·log(1 + r) + β_FD discount_fraction`

`q_F = σ(η_F)`.

`B_ref` and `P_ref` are fixed positive reference amounts in INR; their exact values must be versioned and used consistently. `ε_B` is a fixed positive INR floor used only to avoid division by zero. `q_F` means probability that the offer is financially accessible under the scenario, not purchase probability or intention. `β_F0`, `β_FB`, `β_FP`, `β_FS`, `β_FD` are unestimated provisional coefficients. The terms represent budget, net price, price sensitivity relative to budget, and discount fraction without separately adding overlapping raw price and discount amounts. If `B_m`, `s`, `P`, or `D` are unknown, reject or explicitly impute; do not infer a budget from geography.

### 5.5 Consideration: structural attention prerequisite

`involvement`, `brand_familiarity`, `purchase_research_habit`, `perceived_risk`, and `product_value` are [0,1] after documented coding. `q_R`, `q_T`, and `q_F` are probabilities in [0,1]. `purchase_research_habit` maps Low/Medium/High to ordered values by an explicit scenario mapping. `product_value` is a product-value feature, not a purchase probability.

`η_C = β_C0 + β_CR q_R + β_CT q_T + β_CF q_F + β_CI involvement + β_CB brand_familiarity + β_CH purchase_research_habit − β_CK perceived_risk + β_CV product_value`

`q_C = P(C=1 | A=1, features) = σ(η_C)` when `A=1`; if `A=0`, define `C=0` for this exposure. Sample `C ~ Bernoulli(q_C)` only in the attentive branch. Attention is not included as a predictor because the equation is already conditional on attention. `β_C0` is the intercept; `β_CR`, `β_CT`, `β_CF`, `β_CI`, `β_CB`, `β_CH`, `β_CK`, and `β_CV` are the coefficients for the corresponding terms. Consideration means serious evaluation, not favorable evaluation. Risk may increase search but reduce favorable intent; its sign here is a provisional hypothesis. Affordability influences consideration through `q_F` but is not a hard gate.

### 5.6 Purchase intention: baseline plus exposure-attributed increment

Distinguish `q_0`, the viewer-product probability of purchase intention absent this item exposure, from `q_Δ`, the conditional probability of an exposure-attributed intention among baseline non-intenders when the viewer attended and considered the item. For the initial model, `q_0` is a required, externally supplied scenario input in [0,1], not supplied in Phase 1 and not generated by another prediction model. Reject a scenario missing `q_0`; do not fabricate total intention.

Let `q_Δ` use `q_R`, `q_T`, `q_F`, `involvement`, `brand_familiarity`, `perceived_risk`, `price_sensitivity`, and `product_value`, all in [0,1]. Define `r` as in affordability.

`η_Δ = β_Δ0 + β_ΔR q_R + β_ΔT q_T + β_ΔF q_F + β_ΔV product_value + β_ΔB brand_familiarity + β_ΔI involvement − β_ΔK perceived_risk − β_ΔS price_sensitivity·log(1+r)`

`q_Δ = σ(η_Δ)`.

Exposure-attributed intention probability for the exposure is:

`q_attributed = A · C · (1 − q_0) · q_Δ`.

Total intention probability after the scenario is:

`q_total = q_0 + q_attributed`.

For score-only expected values before sampling, use `E[q_attributed] = q_A · q_C · (1−q_0) · q_Δ` and `E[q_total] = q_0 + E[q_attributed]`, with `q_C` interpreted as conditional on `A=1`. For an individual sampled path, use the realized `A` and `C` in the displayed pathwise formula. Since `A,C,q_Δ ∈ [0,1]`, `0 ≤ q_attributed ≤ 1−q_0` and `q_total ∈ [0,1]`.

If `A=0` or `C=0`, `q_attributed=0` and `q_total=q_0`: false consideration prevents an exposure-attributed increment, **not** pre-existing intent. This formulation does not imply that all intention originates from content. In outcome mode, draw the incremental event only when `A=1`, `C=1`, and the viewer is in the baseline non-intender branch; total intention is baseline intent OR the attributed increment. Alternatively a score-only model reports `q_total`. `β_Δ0`, `β_ΔR`, `β_ΔT`, `β_ΔF`, `β_ΔV`, `β_ΔB`, `β_ΔI`, `β_ΔK`, `β_ΔS` are provisional, unestimated coefficients. Intention is not observed purchase or conversion.

### 5.7 Engagement: one initial binary outcome

Define `E=1` as at least one of the following actions attributable to the item: like, comment, share, save, or follow. The action window and platform-supported actions must be fixed per scenario. `quality`, `entertainment`, `CTA`, `social_engagement_propensity`, and `promotion_irritation` are [0,1]; `format_match` and `usefulness` are [0,1].

`η_E = β_E0 + β_Ef format_match + β_Eu usefulness + β_Eq quality + β_Eh entertainment + β_Es social_engagement_propensity + β_Ec CTA − β_Ep sponsored·promotion_irritation`

`q_E = P(E=1 | A=1, features) = σ(η_E)` if `A=1`; if `A=0`, define `E=0` for this exposure. Sample `E ~ Bernoulli(q_E)` only in the attentive branch. No attention predictor is included because attention is a structural prerequisite. `β_E0`, `β_Ef`, `β_Eu`, `β_Eq`, `β_Eh`, `β_Es`, `β_Ec`, `β_Ep` are provisional coefficients. Engagement can occur with no product consideration/intention. A later version may model each action separately (binary or conditional/multinomial) because action costs and meanings differ; the initial model uses only this one “any action” outcome.

## 6. Dependency architecture

Use conditional logistic equations and a structural attention gate. Relevance/trust/affordability remain probabilities, not sampled latent states. Consideration and engagement are binary conditional outcomes. Purchase intention combines a pre-existing baseline with an attributed increment.

```text
Exposure opportunity ──> A (sampled attention)
                           ├── if A=1: q_R (continuous relevance probability) ─┐
                           ├── if A=1: q_T (continuous message-trust probability) ─┤
Product price + viewer budget ──> q_F (continuous affordability probability) ──┤
Category involvement, brand familiarity, risk, usefulness, value ────────────────┤
                                                                                v
                                                  if A=1: C (sampled consideration)
                                                                                │
Baseline intention q_0 ──────────────────────────────┐                          │
q_R, q_T, q_F, value, risk, involvement, brand ──> q_Δ (attributed intent chance)
                                      A=1 and C=1 and baseline non-intender ──> increment
                          q_total = baseline OR attributed increment

A=1 + item/social features ──> E (sampled any-engagement action)
```

Affordability can influence consideration and attributed intention independently through `q_F`. Engagement does not require consideration. The graph is a modelling dependency proposal, not proven causal structure. A no-exposure comparison is required for causal lift claims. Do not impose a strict funnel on baseline intention.

**Alternatives:** weighted scores are transparent but not probabilities without a link; independent logistic models omit dependencies; conditional logistic stages are interpretable and recommended; Bayesian networks can represent parameter uncertainty but require prior choices and added complexity; rules are appropriate for structural impossibilities such as no exposure, not as the full behavioural model. Hybrid deterministic features/probabilities plus seeded Bernoulli sampling is recommended.

## 7. Probability and sampling

1. Build a scenario containing viewer, creator, item, product/offer, exposure opportunity, named parameter set and model version. Validate units and required features.
2. Construct deterministic features (`R_raw`, `B_category`, `r`, etc.) and conditional probabilities. Retain components, coefficients, linear predictors, probabilities, and missingness flags for explanation.
3. Score-only mode returns probabilities, including `q_A`, `q_R`, `q_T`, `q_F`, `q_C` when attentive, `q_Δ`, `q_attributed`, `q_total`, and `q_E` when attentive.
4. Outcome mode draws `A~Bernoulli(q_A)`. Only when `A=1`, draw `C~Bernoulli(q_C)` and `E~Bernoulli(q_E)`. Relevance/trust/affordability remain continuous probabilities and are not drawn. For baseline intent, draw `I0~Bernoulli(q_0)` if a binary total-intent individual result is requested. If `I0=0, A=1, C=1`, draw attributed increment `IΔ~Bernoulli(q_Δ)`; otherwise set `IΔ=0`. `I_total = I0 OR IΔ`. Keep probabilities alongside draws.
5. Use a local PRNG and supplied seed. Derive stable sub-seeds from scenario/viewer/item/stage IDs, or version a fixed ordered stream. Record seed, input snapshot/hash, model version, parameter-set ID, and seed policy. Same seed plus same version/inputs/policy reproduces results; changed version may change them.
6. Aggregates are “simulated shares under parameter set,” never real-world conversion rates. Monte Carlo creates variation conditional on assumptions; it does not calibrate or validate a model.
7. Run low/base/high sensitivity scenarios and vary uncertain feature coding, spend-share, signs/magnitudes, and intercepts where appropriate. Report ranges and drivers, not false precision. If observed outcome data later become available, fit/calibrate and assess held-out calibration and subgroup error before predictive claims.

For population summaries, sampled rates and expected unconditional probabilities use the full viewer count as denominator. Average relevance and trust are conditional-stage summaries weighted by each viewer’s attention probability: `Σ(q_A·q_R)/Σq_A` and `Σ(q_A·q_T)/Σq_A`; if total expected attention is zero, report zero for these two averages. Average affordability and baseline intention use the full viewer count. Empty populations return zero summaries and viewer count zero.

Deterministic scoring supports inspection; logistic links give bounded conditional probabilities; Monte Carlo gives reproducible individual outcomes; rules enforce structural constraints. None alone establishes external validity.

## 8. Worked numerical example (hypothetical arithmetic only)

This example demonstrates calculation mechanics with **invented teaching coefficients**. They are not empirical estimates, not evidence-based weights, and must not be used as defaults. It uses `worked_example_only_v0`, a non-deployable set. Values are rounded for display.

### Hypothetical inputs and feature construction

- One viewer: monthly individual discretionary budget `B_m=₹4,000`; assumed category spend share `s=0.10`; price sensitivity `0.60`; creator trust `0.60`; format preference match `0.80`; platform match `0.90`; ad tolerance `0.60`.
- One creator/item: creator credibility `0.70`; creator-product fit `0.80`; item sponsored `1`; disclosure clarity `0.80`; item clarity `0.80`; item format match `0.80`. Phase 1 affinity is not used in any equation.
- Product offer: list price `P=₹1,000`; discount `D=₹100`; so `P_net=₹900`, `d=100/1000=0.10`; `B_category=4000×0.10=₹400`; `r=900/400=2.25`.
- Relevance components: topic/need `0.80`, language `1.00`, format `0.80`, usefulness `0.70`. Teaching weights `(0.40,0.20,0.20,0.20)`, so `R_raw=0.32+0.20+0.16+0.14=0.82`.
- Additional hypothetical features: involvement `0.70`, brand familiarity `0.30`, research habit `0.50`, perceived risk `0.40`, product value `0.70`, quality `0.80`, entertainment `0.60`, social engagement propensity `0.50`, CTA `0.70`, promotion irritation `0.30`.
- Assume exposure opportunity exists. All features are explicitly supplied, so no missing-value rule is invoked.

For arithmetic, choose `B_ref=P_ref=₹1`, `ε_B=₹1`. Again this reference choice is only to make the demonstration reproducible and should be reviewed for a real parameter config.

### Teaching coefficients and resulting probabilities

| Equation | Teaching coefficients | Substitution/result |
|---|---|---|
| Attention | `β_A0=−1`; `β_Ap=.5`; `β_Af=.5`; `β_Ae=.2`; `β_As=.3`; `β_Ax=0`; `exposure_intensity=.5` | `η_A=−1+.5(.9)+.5(.8)+.2(.6)−.3(1−.6)+0(.5)=−0.15`; `q_A=σ(−.15)=0.463` |
| Relevance | `β_R0=−1`; `β_Rr=2` | `η_R=−1+2(.82)=.64`; `q_R=σ(.64)=0.655` |
| Trust | `β_T0=−1`; `β_Tc=1`; `β_Tv=.8`; `β_Tf=.4`; `β_Td=.2`; `β_Ts=−.2`; `β_Tsd=.1`; `β_Tq=.3` | `η_T=−1+.7+.8(.6)+.4(.8)+.2(.8)−.2(1)+.1(1·.8)+.3(.8)=.78`; `q_T=σ(.78)=0.686` |
| Affordability | `β_F0=0`; `β_FB=.2`; `β_FP=.3`; `β_FS=.2`; `β_FD=.2` | `η_F=.2ln(401)−.3ln(901)−.2(.6)ln(3.25)+.2(.10)=−0.964` (approx); `q_F=σ(−.964)=0.276` |
| Consideration | `β_C0=−2`; `β_CR=1`; `β_CT=.8`; `β_CF=.5`; `β_CI=.4`; `β_CB=.2`; `β_CH=.2`; `β_CK=.3`; `β_CV=.3` | `η_C=−2+.655+.8(.686)+.5(.276)+.4(.7)+.2(.3)+.2(.5)−.3(.4)+.3(.7)=−0.129`; `q_C=σ(−.129)=0.468`, conditional on `A=1` |
| Exposure-attributed intention | `β_Δ0=−2`; `β_ΔR=.5`; `β_ΔT=.5`; `β_ΔF=.5`; `β_ΔV=.5`; `β_ΔB=.2`; `β_ΔI=.3`; `β_ΔK=.5`; `β_ΔS=.1` | `η_Δ=−2+.5(.655)+.5(.686)+.5(.276)+.5(.7)+.2(.3)+.3(.7)−.5(.4)−.1(.6)ln(3.25)=−0.843` (approx); `q_Δ=σ(−.843)=0.301` |
| Engagement | `β_E0=−2`; `β_Ef=.4`; `β_Eu=.3`; `β_Eq=.4`; `β_Eh=.2`; `β_Es=.2`; `β_Ec=.3`; `β_Ep=.4` | `η_E=−2+.4(.8)+.3(.7)+.4(.8)+.2(.6)+.2(.5)+.3(.7)−.4(1·.3)=−.84`; `q_E=σ(−.84)=0.302`, conditional on `A=1` |

For purchase intention, externally supply illustrative pre-existing baseline `q_0=0.20`. `q_attributed` depends on the realized structural states `A,C`: it is zero if either is false. Using the conditional consideration probability `q_C=.468`, its **expected** value before sampling is `q_A · q_C · (1−q_0) · q_Δ = .463·.468·.80·.301 ≈ .052`. Thus expected total intention is `q_0 + expected(q_attributed) ≈ .252`. This is a hypothetical model quantity, not a market rate.

### Optional seeded individual outcome

Suppose the documented PRNG seeded with `2026` yields stage draws `u_A=.31`, `u_C=.70`, `u_E=.22`, `u_I0=.35`, `u_IΔ=.18` (these uniforms are stipulated for illustration, not a claim about a particular PRNG implementation). Compare each draw with its probability:

- Attention: `.31 < .463`, so `A=1`.
- Conditional consideration: `.70 ≥ .468`, so `C=0`.
- Engagement: `.22 < .302`, so `E=1`.
- Baseline intent: `.35 ≥ .20`, so `I0=0`.
- Because `C=0`, set exposure increment `IΔ=0` regardless of the unused `.18` draw. Total intent is `I_total=0` for this sampled viewer. The viewer still had `q_0=.20` baseline probability and `q_attributed=0` for this realized path.

This example shows engagement without consideration and a false consideration state blocking only the exposure-attributed intention increment. It does not imply real behavior.

## 9. Assumptions and limitations

- All coefficients, intercepts, weights, reference amounts, mappings, budget shares, and interactions are unestimated unless later calibrated on a fit-for-purpose dataset. The worked-example numbers are teaching-only inventions.
- Cited research motivates variables/directions and documents heterogeneity; it does not provide India-specific coefficients for Trendspell’s synthetic 18–25 population.
- Phase 1 attributes and viewer budgets are synthetic. Individual monthly discretionary budget is not household spending or income. Do not infer it from geography.
- Age is available but no age effect is specified. Language compatibility is not comprehension, fluency, literacy, or cultural resonance.
- One exposure omits repetition, algorithmic selection, social proof, competing content, stock, payment access, household decision-makers, and post-purchase outcomes.
- Intention is not action. No equation here predicts a transaction, and simulated intention is not conversion.
- Creator credibility/authenticity and message clarity may overlap. The trust equation uses creator credibility plus viewer baseline trust as distinct inputs and outputs one message-specific probability; authenticity is omitted initially to reduce overlap.
- Disclosure effects can vary by type, platform, user, and stimulus; no fixed sign is asserted.
- Sampling cannot repair misspecification, bias, or unsupported distributions. Synthetic subgroup gaps are not population facts.

## 10. Research references

These sources support candidate constructs and cautions, not parameter values.

1. Leung et al. (2024), “Influencer marketing effectiveness: A meta-analytic review,” *Journal of the Academy of Marketing Science*. Synthesizes 1,531 effect sizes from 251 papers and reports differing antecedent patterns by outcome, connection type, and product type. Supports separating engagement and purchase intention; does not establish Trendspell coefficients. [Article](https://link.springer.com/article/10.1007/s11747-024-01052-7) · [Repository copy](https://durham-repository.worktribe.com/OutputFile/2956994)
2. Vrontis et al. (2023), “Impact of Social Media Influencers on Customer Engagement and Purchase Intention: A Meta-Analysis,” *Sustainability*, 15(3), 2744. Synthesizes 62 studies / 22,554 participants and treats both outcomes; heterogeneity limits coefficient transfer. [Article](https://www.mdpi.com/2071-1050/15/3/2744)
3. Weismueller et al. (2020), “Influencer endorsements: How advertising disclosure and source credibility affect consumer purchase intention on social media,” *Australasian Marketing Journal*. Study context includes 306 German Instagram users aged 18–34; credibility dimensions related to intention and disclosure effects operated through credibility in that setting. Not India-specific. [Article](https://www.sciencedirect.com/science/article/pii/S1441358220300227) · DOI: 10.1016/j.ausmj.2020.03.002
4. “A meta-analysis of the effects of sponsorship disclosure in influencer marketing” (2025), *Marketing Letters*. Integrates 288 effect sizes from 37 studies (12,721 participants); reports mixed outcomes and moderators, cautioning against a universal disclosure coefficient. [Article record/abstract](https://ideas.repec.org/a/kap/mktlet/v36y2025i3d10.1007_s11002-024-09757-z.html)
5. Boerman et al. (2022), “How, why, and when disclosure type matters for influencer marketing,” *International Journal of Advertising*. Reports disclosure effects varying by type and impacts on trustworthiness/engagement in studied contexts. [Article](https://www.sciencedirect.com/science/article/pii/S0167811621000732)
6. “Effects of Perceived Risk on Intention to Purchase: A Meta-Analysis” (2017), *Journal of Computer Information Systems*. Across 35 studies / 39 samples / 13,779 respondents, reports an overall negative e-commerce association with contextual variation. Motivates risk as a feature, not a coefficient. [Article](https://www.tandfonline.com/doi/full/10.1080/08874417.2017.1300514)
7. “The influence of perceived risk on purchase intention in e-commerce—Systematic review and research agenda” (2023), *International Journal of Consumer Studies*. Reviews product, price, information, and psychographic factors and documents heterogeneous contexts. [Article](https://onlinelibrary.wiley.com/doi/10.1111/ijcs.13067)
8. IAMAI and Kantar, *Internet in India 2024*. Industry context for multilingual internet use; not a study of this synthetic cohort and not used to calibrate response equations. [IAMAI report](https://www.iamai.in/knowledge-centre/internet-in-india-2024-kantar-iamai) · [PDF](https://iabseaindia.com/wp-content/uploads/2026/07/Kantar_-IAMAI-report_2024.pdf)

## 11. Recommended implementation sequence (only after approval)

1. Decide outcome definitions, exposure unit, action window, baseline-intent handling, and missingness policy.
2. Create separate Phase 2 scenario/input models; do not alter Phase 1 models or generated datasets.
3. Version feature coding and parameter sets; approve provisional values/ranges or keep `UNSET` and block probability emission.
4. Implement deterministic feature construction and score-only conditional equations, retaining explainability output.
5. Add structural attention gating and seeded binary sampling, preserving probabilities with outcomes.
6. Add sensitivity reporting and non-conversion labels.
7. Only with suitable observed data, fit/calibrate coefficients and evaluate held-out calibration/subgroup performance.

## 12. Remaining unresolved decisions

1. Is the simulation one exposure, repeated exposures, or both? What precisely counts as attention?
2. What action window and platform-specific action set defines the initial “any engagement” outcome?
3. What scenario source or elicitation rule will supply externally provided `q_0`, and will it be sampled for individual total-intent outcomes or only reported as a probability?
4. Are the item-level usefulness, clarity, quality, entertainment, disclosure, product-value, and risk scales anchored sufficiently for consistent use?
5. What item-level language and multilingual mapping handles subtitles/code-switching?
6. Should creator authenticity be added to trust later, and what evidence distinguishes it from credibility?
7. Should affinity be allowed in attention/trust/engagement, and what overlap checks are required with each equation’s other inputs?
8. What spend-share range and budget horizon are defensible? How should zero budget, installments, or discounts be represented?
9. Which risk dimensions are required across product categories, and who supplies viewer-specific values?
10. Are platform use, involvement, familiarity, and social engagement propensity viewer-level synthetic fields or scenario inputs?
11. Is age descriptive or an evidence-backed moderator within 18–25?
12. What calibration data and privacy/consent boundaries would be acceptable before coefficients are called empirical?
13. What stable sub-seed policy and version fields are required for reproducibility across population ordering?
