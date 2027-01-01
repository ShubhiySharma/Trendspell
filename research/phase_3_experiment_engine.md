# Trendspell Phase 3: Experiment and Scenario Engine

**Status:** research and design only. No Phase 3 code is proposed or implemented here.  
**Purpose:** compare controlled what-if scenarios against the same synthetic audience using the existing Phase 1 population and Phase 2 response engine.  
**Evidence boundary:** outputs describe a synthetic simulation under specified inputs and provisional parameters. They are not empirical A/B test results, actual purchases, conversion forecasts, or nationally representative estimates.

## 1. Research findings

### 1.1 Controlled comparisons and blocks

Experimental design distinguishes a comparative objective (compare factor levels) from screening many factors or fitting a response surface. NIST recommends designs according to the objective and factor count; randomized blocks are a standard choice when units can be grouped to control nuisance variation. In Trendspell, the same viewer is a natural block: evaluate each variant against the same viewer and compare within-viewer differences. This controls the viewer attributes present in the synthetic record for that contrast. It does not make the contrast a causal effect in real people. [NIST: selecting an experimental design](https://www.itl.nist.gov/div898/handbook/pri/section3/pri33.htm) · [NIST: randomized block designs](https://itl.nist.gov/div898/handbook/pri/section3/pri332.htm)

Online controlled experiments generally define an assignment unit, a control, a treatment, and outcome metrics before analysis. Their causal interpretation relies on real random assignment and operational assumptions; a simulator that evaluates both variants on the same synthetic viewer is a paired counterfactual *scenario comparison*, not a real randomized experiment. [Kohavi et al., Practical Guide to Controlled Experiments on the Web](https://ai.stanford.edu/~ronnyk/GuideControlledExperiments.pdf) · [Kohavi et al., Trustworthy Analysis of Online A/B Tests](https://www.microsoft.com/en-us/research/publication/trustworthy-analysis-of-online-a-b-tests-pitfalls-challenges-and-solutions/)

### 1.2 Common random numbers (CRN)

Common random numbers synchronize the random inputs used by two or more simulation alternatives. When the shared inputs make the paired outputs positively correlated, the variance of the estimated difference can decrease because `Var(Y_B−Y_A)=Var(Y_B)+Var(Y_A)−2Cov(Y_A,Y_B)`. This is a variance-reduction method for simulation comparisons, not a change to scenario probabilities. Its benefit is not guaranteed: a poor coupling can yield weak or negative covariance and increase variance. Compare paired and independent replicate variance on a small pilot and retain CRN only when its coupling is coherent. [Wright & Ramsay (1979), “On the Effectiveness of Common Random Numbers,” *Management Science*, DOI 10.1287/mnsc.25.7.649](https://doi.org/10.1287/mnsc.25.7.649) · [Glasserman & Yao, Guidelines and Guarantees for Common Random Numbers](https://business.columbia.edu/sites/default/files-efs/pubfiles/4261/glasserman_yao_guidelines.pdf)

Trendspell Phase 2 currently hashes the seed with scenario, viewer, creator, content, product, and stage IDs. That makes a single run stable and viewer-order independent, but scenario/entity IDs that change across variants also change draws. Phase 3 therefore needs an optional *comparison randomization key* for paired runs. It should hash an experiment/block ID, replicate seed, viewer ID, and stage ID while excluding treatment-specific scenario/entity IDs. Each stage gets a distinct stream; all variants for the same viewer and replicate share the corresponding stage uniform. The default Phase 2 keying remains unchanged for ordinary isolated runs.

### 1.3 Segmentation

Common segmentation bases include demographic, geographic, psychographic, and behavioural characteristics. Transparent rule-based segments are suitable here because Phase 1/2 already expose interpretable viewer attributes and Phase 3’s purpose is controlled scenario analysis, not latent segment discovery. The literature also cautions that bases need to match the decision and that profile categories do not themselves establish different responses. [OpenStax, Principles of Marketing: Market Segmentation](https://openstax.org/books/principles-marketing/pages/5-1-market-segmentation-and-consumer-markets) · [Wedel & Kamakura, *Market Segmentation: Conceptual and Methodological Foundations*](https://djvu.online/file/KcprwqrQpa6IM)

Do not add clustering initially. Unsupervised segmentation can be useful where a justified objective, suitable data, stability checks, and external validation exist, but none is established for this synthetic population. Existing viewer traits are generated assumptions, so rule segments are convenient slices of the simulator, not validated consumer types.

### 1.4 Sensitivity analysis

One-at-a-time (OAT) changes are a low-cost way to show local directional dependence, but they can miss interactions. Global variance-based sensitivity methods can apportion output variation across ranges and interactions, but require defensible input ranges/distributions and more runs. For this engine, first compare named low/base/high provisional parameter sets and a small number of one-factor perturbations; defer Sobol-style indices until the coefficient ranges and assumptions are justified. Sensitivity results describe model dependence, not empirical uncertainty or confidence. [Saltelli et al., *Global Sensitivity Analysis: The Primer*](https://www.wiley.com/en-gb/global-sensitivity-analysis-the-primer-p-9780470059975) · [NIST Technical Note on sensitivity analysis](https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.2225r1.pdf)

### Evidence versus Trendspell assumptions

Established methods: hold a shared block/unit constant for paired comparisons; define the changed factors and outcomes; coordinate stochastic inputs for CRN; distinguish expected scores from sampled outcomes; and examine sensitivity to input assumptions. Trendspell-specific assumptions include which viewer fields define segments, how content-level overrides are represented, the common-random-number key, which metrics are primary, acceptable scenario counts, and the parameter ranges. Research does not validate these simulator assumptions or coefficients.

## 2. Functional requirements

1. Define an experiment as a named set of scenario variants, a shared population snapshot, a metric plan, parameter-set selection, and a reproducibility policy.
2. Reference Phase 1 Creator, Viewer, and population records by stable IDs or an immutable in-memory snapshot. Reuse Phase 2 ContentItem, Product, and ScenarioParameters; represent experimental changes as explicit overrides/variants rather than mutating base records.
3. Validate that each scenario is complete and that declared controlled factors actually match across a comparison. Report the exact changed and held-constant fields.
4. Support paired same-viewer comparisons, audience segment filters, deterministic reruns, and batching over viewer × variant × replicate.
5. Return Phase 2 probability metrics and sampled outcomes separately, plus absolute and relative contrasts and provenance.
6. Support sensitivity runs over explicitly named provisional parameter sets or bounded perturbations. Never call them empirical confidence intervals.
7. Keep compute proportional to selected viewers × variants × replicates; estimate that count and warn or require a smaller design before an oversized factorial run.
8. Keep execution local and Python-based. No database, UI, orchestration framework, clustering, or LLM prediction is needed.

## 3. Scenario data model

### 3.1 Separate entity records from scenario assignments

| Concern | Belongs to underlying entity | Belongs to scenario/variant |
|---|---|---|
| Creator | Stable creator ID and Phase 1 profile (niche, platform, credibility, languages, formats, category fit) | Selected creator ID; optional explicit exposure platform if the test is about distribution platform |
| Content item | Stable content ID and base item facts (topic, format, language, quality/usefulness, sponsorship disclosure fields) | Selected content ID and declared factor overrides, such as format, language, sponsored status, disclosure, or CTA; overrides are copied for the variant and do not mutate the entity |
| Product | Stable product/brand/category facts and base list price | Selected product ID plus offer override (price and discount) for price/discount tests; actual displayed offer is scenario context |
| Population | Frozen Phase 1 population snapshot, its source seed/version/hash, creators/viewers and IDs | Snapshot reference, selected audience selector/segment, and inclusion/exclusion policy |
| Viewer-specific Phase 2 inputs | Phase 1 Viewer fields remain the base profile; Phase 2-only per-viewer features are not present on the Viewer model | A versioned viewer-input snapshot keyed by viewer ID supplies platform match, category involvement, perceived risk, brand familiarity, social engagement propensity, and external `q_0`; a product variant may explicitly override only its product-specific `q_0` |
| Platform | Creator’s profile platform is an entity attribute | Exposure/placement platform is scenario context when varied; do not silently rewrite the creator profile |
| Language | Creator-supported languages and content item’s base language(s) are entity facts | Effective item language/subtitles/code-switching treatment when varied |
| Behaviour parameters | A named/versioned provisional parameter set | Parameter-set ID/version selected for each run; hold constant in ordinary variant comparisons |
| Random seed | Not an entity field | Experiment master seed, replicate number, and randomization/coupling policy |

### 3.2 Proposed logical records

**ExperimentDefinition**

- `experiment_id`, title/question, design kind (`paired_comparison`, `factorial`, or `segment_comparison`), created/version metadata.
- `population_snapshot_id` plus deterministic snapshot hash; referenced Phase 1 population or viewer ID selection.
- `viewer_input_snapshot_id` plus hash for the per-viewer Phase 2 fields that Phase 1 does not contain. A platform variant may recompute only `platform_match` using a versioned rule and the same per-viewer usage input; other fields stay fixed unless declared as treatments.
- One or more named `ScenarioVariant` records and a comparison plan identifying the control/baseline variant.
- `parameter_set_id` and version (same across variants by default); explicitly name parameter-set differences as sensitivity experiments instead.
- `master_seed`, replicate count, coupling policy, and metric plan (primary/secondary outcomes).
- Optional named segment definitions and segment membership policy.

**ScenarioVariant**

- `variant_id`, label, selected `creator_id`, `content_id`, and `product_id`.
- Effective scenario fields/overrides: exposure platform, item format/language/sponsorship/disclosure, displayed price/discount, and viewer audience selector if this is the treatment.
- `changed_fields` declared by the author and a generated `effective_input_hash`.
- No copied or edited population data; a variant resolves references plus a small immutable override object.

**ComparisonPlan**

- `control_variant_id`, treatment variant IDs, factor(s) under study, `held_constant_fields`, paired/independent execution mode, and contrast direction.
- `pairing_unit=viewer_id` for same-viewer scenarios.
- `primary_metric`, named secondary metrics, and absolute/relative contrast definitions.

**RunIdentity**

- `experiment_id`, variant ID, `replicate_id`, master seed, seed-policy version, parameter set/version, population hash, and engine version.

**ViewerInputSnapshot** (referenceable immutable input data, not a new Phase 1 model)

- One record per `viewer_id` for Phase 2-only fields: `platform_match`, `category_involvement`, `perceived_risk`, `brand_familiarity`, `social_engagement_propensity`, and `q_0`.
- Record source/provenance and mapping version. If no stable value is available for a selected viewer, reject that run or explicitly exclude the viewer under the declared inclusion rule; never copy one segment/scenario value to every viewer silently.
- For product A/B, provide product-specific `q_0` explicitly for each relevant viewer and report the baseline-intention contrast separately. For a non-product treatment, keep the same `q_0` per viewer across variants.

### 3.3 Entity versus override validation

Resolve all variants against one frozen base snapshot. Validate referenced IDs exist, price is nonnegative, discount is between zero and price, and overrides satisfy Phase 2 model constraints. The effective field map is `base entity fields ⊕ scenario overrides`, with overrides winning only for declared treatment fields. Store both the source ID and effective value. Reject undeclared changed fields in a controlled comparison. If product changes, `q_0` must also be specified for that product/variant as the external baseline-intention input required by Phase 2; hold it constant when the question is about a different treatment on the same product.

## 4. Controlled comparison methodology

### 4.1 One-factor paired comparison (recommended default)

For each `viewer_id`, run baseline A and treatment B with the same population record, same non-treatment entity/offer/parameter inputs, same replicate, and paired stage random inputs. Change exactly the declared factor. Calculate per-viewer contrast `d_i = outcome_i(B) − outcome_i(A)`, then summarize the mean and its distribution. This is a matched synthetic what-if comparison. It reduces between-viewer composition differences by construction.

Example factor isolation:

| Question | Change | Hold fixed |
|---|---|---|
| Creator A vs B | Creator ID/profile only | Content item/brief, product/offer, audience, platform, language, parameters, seeds |
| Product A vs B | Product ID/category/offer as explicitly declared | Creator/content, audience, platform, parameters; report product-specific `q_0` separately |
| Price A vs B | Displayed price | Product identity, discount rule or fixed discount amount (state which), creator/content/audience/parameters |
| Content format | Item format | Creator, product/offer, item message/topic/quality values, audience, parameters |
| Language | Effective item language | Format, content meaning/quality scores, creator, product/offer, audience, parameters |
| Organic vs sponsored | Sponsorship flag and disclosure fields specified by the treatment | All other item/product/creator/audience inputs; disclose whether clarity changes too |
| Discount | Discount amount/fraction | Product/list price, content, creator, audience, parameters |
| Viewer segment | Audience inclusion predicate | Scenario variant and parameter set; report each segment’s `n` and paired contrast |

If a real intervention logically requires multiple fields to change (e.g. sponsorship status plus disclosure), declare that bundle as one treatment. Do not label the contrast “sponsorship effect alone.”

### 4.2 Multi-factor designs

Start with one-factor contrasts. When interactions are the question (e.g. format × language or creator × product), define a small factorial explicitly. Full factorials have `∏ levels_j` variants; calculate this count before execution. For many factors, use a documented fractional factorial only if the question and aliasing are understood; otherwise split into staged experiments. NIST’s design guidance supports selecting comparative, screening, or response-surface designs according to the objective and factor count; Phase 3 initially needs comparative designs, not a fitted response surface.

### 4.3 Common random numbers and paired execution

**Pairing key:** `(experiment_id, replicate_id, viewer_id, stage_name, randomization_policy_version)`. Generate a stable uniform `u` from a cryptographic hash of this key (or a deterministic PRNG stream keyed by it). Exclude variant ID, scenario ID, creator ID, content ID, and product ID from the *paired* key so the same viewer-stage gets the same `u` for A and B. Use distinct stage names for attention, consideration, engagement, baseline intention, and attributed intention. Convert each potential Bernoulli outcome with `1[u < q_stage]`; structural gates still force outcomes to zero when ineligible. For repeated exposures in any future model, add exposure index to the key.

The viewer and stage are the random blocks. Apply the same keyed uniforms across variants, but recalculate each variant’s own probabilities. Keep replicate seeds distinct, and keep parameter set and population snapshot fixed within a contrast. This offers paired outcome differences and usually cancels some Monte Carlo noise when outcomes are positively correlated.

**Phase 2 integration constraint and smallest sound change:** current `simulate_viewer` stage seeds hash `(seed, scenario_id, viewer_id, creator_id, content_id, product_id, stage)`. Reusing the same master seed will not pair draws when any treatment-sensitive ID changes. The smallest backward-compatible change is an optional `stage_uniforms` input (or equivalent uniform-provider callback) at the Phase 2 decision boundary. When supplied, the existing decision function uses the caller’s uniform for each named stage and still applies its existing probability and structural-gate logic. When omitted, the current hash-seed behavior remains byte-for-byte in policy. Phase 3 derives each uniform from `(experiment_id, replicate_id, viewer_id, stage_name, policy_version)`, explicitly excluding variant/scenario/entity IDs. Keep stage names stable and distinct. Phase 3 must not copy equations or gates into a second simulator. If changing Phase 2’s decision interface is not approved, Phase 3 can compare deterministic expected probabilities, but sampled contrasts must use independent Phase 2 streams and be labeled unpaired; reusing a seed alone is not CRN.

CRN does not guarantee lower variance. Record paired per-viewer outcomes and compare variance of paired replicate differences with independent-stream pilot replicates. If covariance is nonpositive or pairing is not semantically valid for the changed factor, report that and use independent replicates or expected-probability comparisons instead.

### 4.4 Fairness and controls

- Freeze and hash the exact population snapshot; do not regenerate viewers between variants.
- Keep parameter set/version and feature coding fixed for a scenario contrast.
- Keep the selected audience identical unless segmentation itself is the treatment.
- Use one common seed policy and replicate list across variants; do not hand-pick a seed after seeing outputs.
- Validate a comparison’s declared `changed_fields` against effective resolved values and fail if an undeclared field differs.
- Report effective inputs and snapshot hashes so the comparison is reproducible.
- Do not interpret viewer-level matched simulation as a live randomized assignment or causal evidence about real users.

## 5. Audience segmentation methodology

### 5.1 Start with transparent rules

Represent a segment as a named predicate over existing viewer fields or explicit Phase 2 viewer-pair scenario fields. Membership is deterministic and can be materialized once per population snapshot. Segment filters do not alter the Phase 2 behaviour equations.

| Dimension | Available field / proposed rule examples | Caveat |
|---|---|---|
| Age | Exact age or declared bins, e.g. 18–20, 21–23, 24–25 | Bin boundaries are analysis choices, not natural behavioural classes |
| Geography | `city_type`; optional state/region equality | Synthetic location mix is not nationally representative; do not infer income |
| Preferred language | Exact `preferred_language`; optionally understood-language membership | Multilingual membership overlaps; declare whether this is an inclusive filter or exclusive primary-language partition |
| Interests | Any/all membership in a normalized interest set | Taxonomy aliases and strings need versioned mapping; multi-interest segments overlap |
| Price sensitivity | Predeclared low/mid/high cut points over `[0,1]` | Thresholds are provisional descriptive cuts, not validated types |
| Shopping frequency | Existing categorical value | Categories are assumed synthetic labels |
| Purchase research habit | Existing Low/Medium/High | Do not treat “High” as universally higher purchase propensity |
| Product-category involvement | Scenario field in current Phase 2 inputs | It is not currently on the Phase 1 Viewer; a per-viewer segment requires explicit, stable viewer-specific values, not one scenario-wide value copied to all viewers |

For one-dimensional reports, segments can overlap only where the definition says so (e.g. multilingual audiences). For mutually exclusive partitions, make predicates exhaustive and disjoint or report an explicit `Other/Unmatched` group. For intersections, use named compound predicates and cap the number of requested intersections. Always report member count, excluded count, and empty-segment status. Declare segment predicates and any thresholds before reading scenario outcomes. Do not suppress small groups silently or pool them after seeing results; show `n`, expected attentive count, and a low-count flag under a predeclared reviewer-selected threshold. Avoid ranking small segments from sampled rates without replicate variability and expected probabilities alongside them.

### 5.2 No clustering in the initial engine

The model has no observed response dataset with which to validate clusters. Use rule segments for interpretability and low cost. Reconsider clustering only with a documented segmentation objective, a defensible feature set, stability analysis, and an external or downstream validation plan. Any clusters over synthetic Phase 1 traits would remain synthetic groupings.

## 6. Sensitivity analysis

Sensitivity experiments ask “which results change under these stated parameter assumptions?” They do not ask “what is the empirical confidence interval?”

1. Choose outputs before execution: primary expected consideration or exposure-attributed intention difference, with engagement and other stages secondary.
2. Define explicit named provisional parameter sets/ranges and assumption variants (e.g. spend share, price reference, mapping choices). No data-derived status unless a future calibrated model provides provenance.
3. Evaluate each scenario variant under the same parameter set, shared population, replicate seeds, and pairing key. Then compare A–B within each parameter set. Do not compare A under set 1 with B under set 2 unless the experiment is expressly about the joint change.
4. Start with a one-factor-at-a-time table around the named base set: vary one assumption/parameter, hold all others fixed, and record absolute/relative output changes. Add a small factorial only where selected interactions are material and predeclared.
5. Summarize sign stability, range of contrast, and which assumptions change the direction/order of variants. State the sampled range and that it is an assumption range. Do not call it confidence, probability of being correct, or empirical robustness.
6. Monte Carlo seed replicates quantify only simulation-draw variability conditional on fixed synthetic viewers and parameters. Parameter sensitivity is a separate axis. Optional population resampling, if ever added, quantifies variation under a synthetic sampling design only, not national sampling uncertainty.

For a large number of uncertain inputs, variance-based global sensitivity can account for interactions but needs justified input distributions and more evaluations; it is not the default Phase 3 requirement.

## 7. Result and reporting schema

### 7.1 Run result

Each run stores:

- Experiment/variant/run IDs, run timestamp, engine/spec versions, parameter-set ID/version/status, population snapshot hash, feature-mapping version, master/replicate seed, and CRN policy version.
- Effective creator/content/product IDs and values, audience selector, selected viewer count, `q_0` source/values, changed fields, held-constant fields, and validation status.
- Aggregate outputs for each metric in both probability and sampled-outcome form where available.
- Segment ID/definition version, member count, and the same metrics by segment.

### 7.2 Metric definitions

Use Phase 2 field meanings. Report at least:

| Metric | Expected/probability quantity | Sampled quantity / denominator |
|---|---|---|
| Attention | Mean `q_A` | Attentive viewers / all selected viewers |
| Relevance | Attention-weighted mean `Σ(q_A q_R)/Σq_A` | Relevance is not sampled as a binary Phase 2 outcome; do not invent a sampled relevance rate |
| Trust | Attention-weighted mean `Σ(q_A q_T)/Σq_A` | Trust is not sampled as a binary Phase 2 outcome |
| Affordability | Mean `q_F` across selected viewers | Affordability is not sampled as a binary Phase 2 outcome |
| Consideration | Mean unconditional probability `q_A · q_{C|A}` | Considerers / all selected viewers (attention-gated) |
| Engagement | Mean unconditional probability `q_A · q_{E|A}` | Engagers / all selected viewers (attention-gated) |
| Baseline intention | Mean externally supplied `q_0` | Baseline-intenders / all selected viewers |
| Exposure-attributed intention | Mean `q_A · q_{C|A} · (1−q_0) · q_Δ` | Sampled attributed-intenders / all selected viewers |
| Total intention | Mean `q_0 + q_attributed` | Sampled total-intenders / all selected viewers |

If `Σq_A=0`, conditional relevance/trust averages are undefined mathematically; report `null` plus `attentive_expected_count=0`, not zero as if measured. This differs from the current Phase 2 aggregator’s zero convention and is a Phase 3 reporting choice to consider.

The denominator must be explicit in every segment table: whole-segment viewer count for unconditional rates/probabilities, and `Σq_A` for conditional relevance/trust means. Include both segment viewer count and expected attentive count. Never compare a conditional rate for one segment with an unconditional rate for another.

### 7.3 Paired contrast

For metric `m`, report:

- **Absolute difference:** `Δ_m = m_B − m_A`; for probability metrics also show percentage-point difference `100·Δ_m`.
- **Relative difference:** `100·(m_B−m_A)/m_A`, only when `m_A>0`; otherwise report “undefined (baseline zero)” rather than divide by zero.
- **Paired sampled difference:** per viewer/replicate `d_i = Y_iB−Y_iA`, then mean paired difference. For repeated CRN replicates, report the mean across replicate differences and a Monte Carlo standard error from those replicate-level paired means, explicitly conditional on this synthetic population and parameter set.
- **Expected difference:** contrast of expected probabilities; deterministic for fixed inputs/parameters and no sampling confidence interval is needed. It can still vary under sensitivity assumptions.
- Always include A and B values, not only a relative change, and metric denominator/population size.

Do not call a Monte Carlo interval a real-world confidence interval. Avoid significance testing as if synthetic viewers were a probability sample of Indian consumers. For many variants, identify the predeclared primary contrasts and mark exploratory comparisons to avoid winner-selection overinterpretation.

## 8. Explainability

For every comparison, generate a deterministic explanation record (templates, no LLM):

1. **What changed:** declared treatment fields and before/after effective values.
2. **What was held constant:** entity IDs/fields, audience snapshot/hash, parameter set, feature coding, `q_0` policy, seed/coupling policy.
3. **How outcomes changed:** A/B expected values, sampled rates, absolute pp changes, relative changes when defined, denominators, segment counts, and Monte Carlo replicate variability if present.
4. **Input pathway:** for each viewer/segment, summarize which Phase 2 feature inputs changed (e.g. format compatibility, language compatibility, affordability) and which conditional stage probabilities moved. Treat these as equation pathways, not causal decomposition unless a formal decomposition is specified.
5. **Sensitivity robustness:** list parameter sets/ranges, contrast direction and magnitude under each, and explicitly call direction stable or assumption-sensitive. This is robustness to the tested assumptions only.

Do not say “the creator caused uplift” or “this segment will convert better.” Use phrasing like “under parameter set X and this shared synthetic population, variant B’s expected engagement probability was Y points higher than A.”

## 9. Example experiment walkthrough

**Question:** Under the same synthetic audience and product offer, does changing content format from Reels to Long-form video alter simulated engagement and consideration?

1. Freeze one Phase 1 population snapshot and record its generation seed/version/hash. Select the same creator, content concept, product, price, discount, platform, language, sponsorship/disclosure, Phase 2 parameter set, external per-viewer `q_0` values, and audience membership for both variants. The baseline scenario is A (`Reels`); B is the one-factor treatment (`Long-form video`).
2. Define variant A with the base item format `Reels`; define B with the format override `Long-form video`. Declare only `content.format` changed. Resolve Phase 2 `format_match` for each same viewer using the same viewer preference record. The changed format can affect Phase 2’s format feature in its specified stages; do not alter unrelated quality/usefulness values unless that is part of the experimental treatment.
3. Run paired variants on each same viewer for a fixed list of replicate seeds. Use a comparison-level event-keyed CRN stream keyed by experiment, replicate, viewer, and stage, not by variant IDs. Keep a distinct common uniform for attention, consideration, engagement, baseline intent, and attributed intent.
4. Predeclare a rule segment `high_price_sensitivity = viewer.price_sensitivity ≥ 0.70` and its disjoint complement `<0.70`. The cut point is an illustrative descriptive choice, not a validated consumer threshold. Compute membership once from the frozen population, report the actual `n` for each group, and use the same member IDs in A and B. Do not infer either segment’s budget from its location.
5. For the whole audience and each segment, aggregate expected consideration as the mean of `q_A·q_{C|A}` and expected engagement as the mean of `q_A·q_{E|A}`. Also report sampled rates over all viewers, plus conditional relevance/trust means divided by each group’s `Σq_A`. Display `n` and expected attentive count. A result row uses placeholders such as `A_expected`, `B_expected`, `B_expected−A_expected`, and sampled `A_rate`/`B_rate`; this design example has no supplied coefficient set or run, so it must not invent numeric output.
6. Report absolute probability differences in percentage points and relative changes only where the baseline metric is nonzero. Interpret conditionally: “Under this named provisional parameter set, B’s expected engagement differs from A by the displayed amount in this fixed synthetic audience.” A high-price-sensitivity segment may differ because its viewer-format match composition differs; the model does not make that a causal or real-market claim.
7. Repeat the *same* A/B contrast and same segments under named low/base/high provisional parameter sets. Pair A and B within each set using the same replicate keys. Show the contrast for each set and whether the direction changes; call this sensitivity to the selected assumptions, not statistical confidence or empirical robustness. Emit a deterministic explanation listing the one changed field, controls, feature differences, metrics/denominators, segment counts, and provenance.

The walkthrough describes a design, not measured output. No numeric result is asserted.

## 10. Recommended modular architecture

Keep Phase 3 in a new `src/trendspell/experiments/` package and reuse Phase 1/2 models rather than move or duplicate them:

```text
models/experiment.py            ExperimentDefinition, ScenarioVariant, ComparisonPlan
experiments/definitions.py      validation and immutable variant definitions
experiments/resolution.py       entity lookup, override resolution, effective input hash
experiments/segments.py         versioned rule predicates and viewer-ID membership
experiments/pairing.py          comparison keys and optional Phase 2 stage-uniform adapter
experiments/runner.py           paired/separate variant execution and replicate loop
experiments/aggregation.py      streaming expected/sample accumulators and denominators
experiments/comparisons.py      absolute/relative contrasts and replicate summaries
experiments/sensitivity.py      parameter-set × variant run matrix
experiments/explanations.py     deterministic templates over changed fields/results
models/experiment_results.py    run, segment, metric, contrast and provenance schemas
```

`resolution` should index creators/viewers/content/products once per frozen snapshot and join the versioned viewer-input snapshot by ID. For each viewer and variant, resolve effective inputs, call Phase 2 feature/probability logic, then its decision function with paired uniforms when CRN is enabled. Cache prepared features only when the full effective viewer/creator/content/product inputs and feature-coding/parameter version match; invalidate the cache for a changed factor or feature weight. Do not cache probabilities across treatments. Do not reimplement the math in `experiments/`. For scalability, process one viewer and its paired variants together, update streaming sums/counts and paired differences, then discard full response objects unless audit retention is requested. This avoids retaining the Phase 2 `simulate_population` list for every variant. A single run remains `O(viewers × variants × replicates)`; full factorial scenario count is the product of factor levels, so validate/cap before running. Keep CSV/JSON report serialization as a thin boundary, with no database or orchestration layer.

## 11. Limitations and unresolved decisions

### Limitations

- Phase 1 viewers, creator attributes, and Phase 2 behavioural features/coefficients are synthetic/provisional. Pairwise contrasts are conditional what-if results, not population estimates.
- Reusing the same synthetic viewers improves controlled comparisons but does not supply external validity, population representativeness, or real-world causal identification.
- Common random numbers can reduce Monte Carlo variance only with a useful positive coupling. They do not change expected probabilities or repair model bias.
- Current Phase 2 uses stable but scenario/entity-sensitive random seed keys; a backwards-compatible keyed-uniform hook is needed for CRN across variants.
- Category involvement, platform match, perceived risk, brand familiarity, and `q_0` may be external scenario inputs; segmenting on them requires stable viewer-specific values, not one shared scenario value.
- A one-factor result depends on the chosen controls and parameter set; changing one factor in a synthetic equation does not establish its real-world causal effect.
- Large factorial designs can multiply work quickly. Stream viewer-by-viewer and variant-by-variant; retain paired summaries and only the per-viewer outputs required for audit.
- Segment bins and thresholds are descriptive choices. Small or empty groups can create unstable/noisy sampled contrasts; always show `n` and expected probabilities.
- Parameter sensitivity shows model dependence over chosen ranges, not empirical confidence or probability that the model is right.

### Unresolved decisions before implementation

1. Is the default comparison method paired expected probabilities only, paired sampled outcomes with CRN, or both? Recommendation: both, with expected probability contrasts primary and sampled CRN contrasts secondary.
2. Approve the exact backwards-compatible Phase 2 `stage_uniforms`/uniform-provider interface. Default behavior must preserve current seed hashing; paired mode must not include variant-sensitive IDs in its event key.
3. Should comparison identity and `scenario_id` remain distinct? Recommendation: yes; use a stable `comparison_id` for CRN and unique variant IDs for provenance.
4. Which outcome is primary for default reports, and how many secondary metrics/segments should be allowed before reports become noisy?
5. How should `q_0` be provided per viewer and product for product A/B comparisons, and what baseline comparability rule is required?
6. Which segment thresholds are approved for price sensitivity and age? Should overlapping multilingual/interest segments be allowed by default?
7. Should Phase 3 report null or zero for relevance/trust conditional means when expected attention is zero? Recommendation: null plus zero expected attentive count.
8. How many CRN replicates are a reasonable configurable default, and what pilot criterion checks whether CRN reduced variance?
9. What parameter-set sensitivity ranges may be published, and who approves those provisional ranges?
10. What population snapshot/version/hash format should identify a shared Phase 1 population without changing Phase 1 exports?
11. Should per-viewer paired outputs be retained by default, or should only aggregate contrasts be retained to limit memory/output size?
12. What should the minimum-count warning threshold be for a segment? Keep it a reporting threshold, not an exclusion rule, until approved.

## 12. Recommended implementation sequence

1. Decide unresolved run identity, metric, `q_0`, segment, and CRN hook choices. Preserve Phase 1 generators and Phase 2 equations.
2. Add typed Phase 3 experiment, variant, factor override, segment predicate, comparison plan, run identity, and result models in a new `experiments` package.
3. Implement reference resolution against one frozen in-memory population snapshot; validate entity IDs, overrides, field types, and changed/held-constant assertions.
4. Implement rule-based segment membership and materialize viewer ID sets once per snapshot.
5. Add a thin Phase 2 adapter for deterministic probability scoring and, after the randomization-hook decision, paired stage draws. Keep Phase 2 as the source of behavioural equations.
6. Implement paired runner with stable comparison-level seed keys, replicate loops, per-viewer pairing, and streaming aggregate calculations. Validate order independence and scenario isolation.
7. Implement contrast metrics, denominators, null handling, parameter-set sensitivity tables, and deterministic explanation records.
8. Add unit/integration tests for controlled-field invariance, one-factor changes, CRN pairing, independent fallback, segment membership, metrics, sensitivity, empty groups, reproducibility, and Phase 1/2 regression.
9. Document local Python CLI/batch usage only after input formats and a reviewed provisional parameter-set policy exist. Do not add a default empirical or teaching coefficient set.
