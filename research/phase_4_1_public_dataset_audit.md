# Trendspell Phase 4.1: Public Dataset Feasibility Audit

**Audit date:** 31 December 2026  
**Scope:** inspect the three named dataset records and every openly retrievable file; map observed fields to the current Phase 2 coefficient inventory; assess whether any record supports direct coefficient estimation. No model was fitted and no coefficient or equation was changed.

**Current terminology note:** a public dataset’s purchase-intention response is not Phase 2 `q_0`. In current instrument v0.3, BASE26 is baseline stated purchase likelihood and POST11 is post-exposure stated purchase intention; neither is automatically mapped to externally supplied `q_0`. `q_delta` remains a simulated conditional transition probability, not an observed individual causal effect, and actual purchase is separate.

## 1. Executive finding

**None of the three datasets is suitable for direct estimation of a current Trendspell Phase 2 coefficient.** The Zenodo record does provide respondent-level answers and a questionnaire, but its 202 responses are a one-wave, 31-item Likert survey with no exposed content assignment, attention or action logs, actual purchase, baseline intention, respondent demographics, creator/product identifiers or documented sampling frame. It can support limited exploratory construct analysis, not a direct fit of Trendspell’s logistic equations.

The two Mendeley pages describe potentially relevant Indian surveys, but their rendered **Files** sections are empty. Their page state contains empty file and folder lists, while the public file-list API returned `401 Unauthorized` in this environment. No respondent data, questionnaire file or codebook could be retrieved without authenticated API access or a file UUID. The pages’ “Download All” controls do not establish that a public file was actually available. These are **not audited as datasets** and must not be used for estimation based on their descriptions alone.

| Dataset | Actual sample size verified? | Audit classification | Recommendation |
|---|---:|---|---|
| Indian Gen-Z sports-influencer survey (Mendeley, 2026) | No accessible respondent file | **D — unsuitable for calibration on current access evidence** | Do not use for fitting. Reassess only if the author/repository provides public files, questionnaire and provenance. |
| Four-wave fashion/beauty influencer panel (Mendeley, 2026) | No accessible respondent file | **D — unsuitable for calibration on current access evidence** | Do not use for fitting. Reassess only after obtaining all four waves, IDs, questionnaire and codebook. |
| “Not Just Pretty Posts” beauty-influencer dataset (Zenodo, 2025) | **202 respondent rows** in the CSV | **B — construct validation / exploratory analysis only** | Use only for transparent exploratory checks of the supplied item groups. Do not use its path coefficients or Likert responses as Trendspell beta estimates. |

No dataset is class A (direct provisional estimation) or class C (context-only benchmark) among the three. The Zenodo data are actual survey observations and therefore exceed “context only,” but they do not match the current model’s outcomes, features, target population definition or design well enough for coefficient fitting.

## 2. Files inspected and provenance

### 2.1 Zenodo record and retrieved files

Record: Amanda Najwa Karima, *“Not Just Pretty Posts”: How Micro-Influencer Credibility and Content Value Drive Generation Z's Purchase Intention and Foster Innovation in Local Beauty Industry*, [Zenodo record 16424522](https://zenodo.org/records/16424522), version 1, published 26 July 2025, DOI [10.5281/zenodo.16424522](https://doi.org/10.5281/zenodo.16424522). Record metadata identifies the creator as affiliated with Binus University, labels access open and the license CC BY 4.0. **The record metadata does not specify respondent geography, age range, sampling method, recruitment source, collection dates, or consent/ethics details. Affiliation must not be used to infer respondent geography.**

The following original files were downloaded from Zenodo’s record API into `data/reference/phase_4/zenodo_16424522/`. The calculated MD5s match the checksums published on the Zenodo record. The files have not been edited.

| File | Size | Zenodo-published MD5 | Local SHA-256 |
|---|---:|---|---|
| `Data Result SmartPLS_Amanda Najwa K.xlsx` | 8,827,666 bytes | `87be9989aa3017147cc93c24e6cecaa2` | `876109ED0A7CE1FDD460F6D20F452CC88743B913A3B14C3E28DE90D8B0377B86` |
| `Questionnaire Item_Amanda Najwa K.csv` | 1,338 bytes | `e7d56044cae5adc47a38a4b248eadb58` | `D8DD30A7513E4BC430A59F3069F3E1EB190014A4B2A4D21D3E38A2E205EB9E63` |
| `Questionnaire Result_Amanda Najwa K.csv` | 12,879 bytes | `2e90a886c0da2392e58c89ac361807f0` | `63E771E3FDCE07D2F6273EB55ED706FE6B668BE6DAFB8FF095585B743CDA80F5` |

The XLSX contains three sheets (`Navigation`, `Complete`, `Complete Charts`). `Complete` is a SmartPLS report/results workbook: it contains path-coefficient tables, confidence intervals, and sample/bootstrap output. It has 31,027 XML row elements; its workbook text includes labels `Sample 0` through `Sample 4999`. These 5,000 analysis/bootstrap draws are **not 5,000 respondents or repeated survey waves**. The underlying respondent-level data are the 202 rows in the separate CSV. The XLSX’s worksheet dimension metadata is incorrectly/oddly `A1` despite extensive sheet content; spreadsheet software may still display the report, but automated readers should inspect actual cells rather than trust the dimension tag.

### 2.2 Mendeley access checks

Records checked: [Sharma, sports-influencer survey](https://data.mendeley.com/datasets/mcxgc2bx9c/1), version 1, published 28 October 2026; and [Malik & Mangla, four-wave panel](https://data.mendeley.com/datasets/4dw84gckfw/1), version 1, published 17 April 2026. Both landing pages show a “Download All” control but no named files under **Files**. Their page-embedded state had `files.list=[]` and `files.folders=[]`. Requests to the public file-list API returned HTTP 401; no file IDs or direct file URLs were present in the accessible page content. No login, token creation or non-public access was attempted.

This is an access result, not proof the authors never collected data. The records’ descriptions are metadata claims only. No sample size, item wording, file schema, missingness, repeated respondent IDs or raw observations can be verified from an empty file list. Until files are genuinely accessible, the records cannot support any statistical analysis.

## 3. Zenodo file-level findings

### 3.1 Questionnaire items

The item CSV contains 31 prompts in six named groups. The response scale anchors are not included in this file, though the result CSV values run from 1 to 5. The group/item inventory is:

| Group in item file | Count | Content described by prompts | Trendspell relation |
|---|---:|---|---|
| `Credibility` (`MIC1`–`MIC9`) | 9 | Attractiveness, elegance/style, reliability/honesty, sincere presentation, confidence in product/sponsored brand, creator experience and competence. | Mixed source-credibility, attractiveness, trust, presentation and endorsement-confidence judgments; not a clean single creator-level credibility feature. |
| `Informativeness` (`INF1`–`INF3`) | 3 | Relevant/timely information and giving information when people need it. | Related to usefulness/relevance, but no topic-match, language-match, format-match or item-level relevance outcome. |
| `Entertainment` (`ENT1`–`ENT5`) | 5 | Fun, exciting, delightful, enjoyable and thrilling judgments. | Approximate measurement of perceived entertainment; not a content-assigned `entertainment` value and not an engagement action. |
| `Trust in Micro-influencers' Content` (`TMC1`–`TMC6`) | 6 | Honest, trustworthy, genuine, ethical, sincere and authentic. | Related to trust, but the wording is general to micro-influencer content and does not identify prior viewer-specific trust in a named creator or a message-specific post-exposure trust probability. |
| `Brand Credibility` (`BCR1`–`BCR5`) | 5 | Whether the brand delivers promises, claims are believable, brand is committed, trustworthy and not pretending. | Brand credibility. It is not creator credibility, creator trust, brand familiarity or product value. |
| `Purchase intention` (`PI1`–`PI3`) | 3 | Likelihood/possibility/probability of buying promoted products/brands due to posts, with one item conditional on needing one. | Stated intention. Not baseline intention measured before exposure, not exposure-attributed intention identified against control, and not actual purchase. |

There is no codebook defining the scale anchors, reverse coding, missing-value codes, composite scoring, screening rules, or the intended target population. The prompt “The presentation” is incomplete unless read with the following continuation (“image, and text appear very sincere”), and the purchase-intention wording is conditional/ambiguous in places. The CSV has no separate profile/demographic variables.

### 3.2 Respondent CSV and data quality

The semicolon-delimited response file has **202 data rows and 31 item columns**. All 31 columns contain numeric values within 1–5. **No blank cells** were found. Each item varies: observed minima range from 1 or 2, and maxima are 5. The CSV contains no respondent ID, age, gender, location, language, platform, occupation, purchase history, creator ID, product ID, assignment, timestamp, wave, exposure, or action fields.

Six rows occur in repeated full-response patterns: four rows are identical all-3 responses and two rows are identical all-5 responses. Without respondent identifiers or collection logs, these could be multiple genuine straight-line answers or duplicate submissions; the audit cannot distinguish the two. They should be flagged for author clarification, not automatically deleted. No other missingness audit is possible for fields that were never included.

The data are individual questionnaire responses in row form, but independence and participant uniqueness cannot be confirmed because identifiers and sampling/duplicate rules are absent. There is no longitudinal/repeated exposure structure in the respondent CSV. The workbook’s 5,000 bootstrap `Sample N` rows are resampling/report output, not repeated observations.

## 4. Dataset feasibility matrix

| Dataset | Actual sample size | Population | Relevant variables | Usable outcomes | Potential coefficients | Major limitations | Feasibility |
|---|---:|---|---|---|---|---|---|
| Indian Gen-Z sports-influencer survey, Mendeley v1 (2026) | **Not ascertainable:** no accessible file; landing page omits n. | Landing description: Indian Gen Z, age 18+, exposed to sports influencer promotions for energy drinks. Sampling/recruitment method not specified on page. | Metadata describes 40 seven-point Likert items in Sports Influencer Marketing (SIM), Content Value (CV), Brand Value (BV), Consumer Attitude (CA), Purchase Intention (PI), plus demographics, platform preference, energy-drink frequency and brand familiarity. Individual item names/files are unavailable. | Only described self-report constructs; actual response records unavailable. No claimed action or transaction endpoint documented. | Metadata suggests construct-level proxies for creator credibility, content relevance/value, familiarity/attitude and stated intention, but no beta can be audited or fit. | Empty file list; API 401; unknown n, exact items, coding, age distribution, sampling, missingness, repeated records and consent/provenance. Sports/energy-drink exposure is not beauty/skincare. | **D** until public files can actually be obtained and audited. Metadata description alone is not calibration data. |
| Four-wave fashion/beauty influencer panel, Mendeley v1 (2026) | **Not ascertainable:** no accessible file; landing page omits n. | Landing description: Indian consumers following fashion/beauty influencers. Age range, location mix and sampling source unspecified. | Metadata describes value/personality/appearance congruence, parasocial interaction/relationship, purchase intention and brand attitude, with four regular waves and wave identifiers. No actual columns or codebook available. | Repeated survey intention/attitude constructs are described; no actual behavioral or purchase outcome documented. | Could potentially inform repeated intention, brand attitude and relationship construct analyses if verified, but not current logistic coefficients from metadata. | Empty file list; API 401; unknown respondents per wave, IDs, attrition, intervals, item scales, missingness, creator/product identifiers, sampling and consent. “Regular intervals” has no exact timing. | **D** until files and panel structure are inspectable. Its described longitudinal design is not enough to treat it as observed data. |
| “Not Just Pretty Posts,” Zenodo v1 (2025) | **202 rows** in `Questionnaire Result…csv`; no other participant count established. | Dataset title says Generation Z/local beauty; record identifies creator affiliation only. Respondent geography, age range, recruitment method and dates are not documented in record/files. | 31 five-category response fields grouped as nine influencer-credibility items, three informativeness, five entertainment, six trust in micro-influencer content, five brand credibility and three purchase-intention items. XLSX reports SmartPLS results and bootstrap draws. | Ordinal/Likert self-reports: perceived influencer/source attributes, information/entertainment, content trust, brand credibility and stated intention. No direct binary consideration, attention, actual engagement, baseline intention or purchase. | Exploratory construct/association checks around broad credibility, informativeness/usefulness, entertainment, trust, brand credibility and intention. **No current Phase 2 beta is directly estimable.** | Small n for a 47-beta, multistage model; no respondent profile, exposure/treatment, time, identifiers or sample frame; common-method/self-report; six repeated response patterns; unclear anchors/scoring; one-wave and no independent clusters. | **B** for limited construct review/exploration only. Do not use reported PLS paths as Trendspell beta values. |

## 5. Coefficient-level mapping

Status codes describe whether **actual inspected dataset fields** match the modeled input or outcome, not whether a coefficient can be estimated. Since the Mendeley records exposed no files, every Mendeley entry is `N` (not available for audit) even where the landing-page description mentions a related construct. In the Zenodo column, `A` = approximate proxy, `R` = related but not interchangeable, `N` = not available. There are **no direct matches (`D`)** to the current model’s measured predictor/outcome pair. A Zenodo proxy does not make the coefficient identifiable.

| Phase 2 coefficient(s) | Sports survey files | Four-wave panel files | Zenodo observed fields and status | Why it does/does not support fitting |
|---|---|---|---|---|
| `beta_a0` | N | N | N | No attention event or exposure opportunity. |
| `beta_ap` | N | N | N | No platform-match feature or attention response; Zenodo has no platform field. |
| `beta_af` | N | N | N | No format-preference match or logged attention. |
| `beta_ae` | N | N | N | No ad-tolerance feature and no attention outcome. |
| `beta_as` | N | N | N | Zenodo items refer to sponsored brand in wording, but there is no assigned/recorded sponsor variable, ad tolerance or attention outcome. Wording alone is not the interaction. |
| `beta_ax` | N | N | N | No exposure intensity/dose. |
| `beta_r0`, `beta_rr` | N | N | R — `INF1`–`INF3` informativeness and `ENT1`–`ENT5` entertainment are content perceptions, not computed relevance or a defined relevance outcome. | No separate topic/language/format/usefulness feature values and no relevance criterion. |
| `beta_t0` | N | N | R — `TMC1`–`TMC6` content-trust scale is related to trust but not the exact modeled trust probability/criterion. | No exact creator/item-specific trust target, creator identity, or full predictor set. |
| `beta_tc` | N | N | A — `MIC1`–`MIC9` include source-credibility-like items. | Mixed scale bundles expertise/competence, trustworthiness, attractiveness, sincerity and product confidence; not a clean observed creator-credibility score, and there are no creator IDs/levels. |
| `beta_tv` | N | N | R — general “trust in micro-influencers’ content.” | Does not record respondent’s prior trust in a named creator before exposure; no respondent×creator panel. |
| `beta_tf` | N | N | N | No creator–product category fit or creator/product identifiers. |
| `beta_td` | N | N | N | No separate disclosure clarity/placement condition or outcome. A questionnaire item mentioning a sponsored brand does not record disclosure. |
| `beta_ts` | N | N | N | No observed sponsorship assignment/status field. |
| `beta_tsd` | N | N | N | No crossed sponsorship × disclosure-clarity variation. |
| `beta_tq` | N | N | N | No item-clarity field/rating tied to a controlled stimulus. |
| `beta_f0`, `beta_fb`, `beta_fp`, `beta_fs`, `beta_fd` | N | N | N | No price, net price, discount, budget, spend share, affordability judgment, price-sensitivity measure or price variation. |
| `beta_c0` | N | N | N | No consideration outcome or verified attention condition. |
| `beta_cr` | N | N | R — informativeness is related to one content-relevance aspect, not `q_R`. | No modeled consideration outcome or relevance probability. |
| `beta_ct` | N | N | R — content-trust items are related to a consideration input. | No consideration outcome, and measured trust is not the current q_T probability. |
| `beta_cf` | N | N | N | No affordability predictor or consideration endpoint. |
| `beta_ci` | N | N | N | No product-category involvement scale/feature. |
| `beta_cb` | N | N | R — `BCR1`–`BCR5` measure brand credibility, not brand familiarity. | No awareness/recognition/prior-use input or consideration outcome. |
| `beta_ch` | N | N | N | No purchase-research habit or behavior. |
| `beta_ck` | N | N | N | No perceived product-risk measure. |
| `beta_cv` | N | N | R — brand credibility is not respondent×product perceived value. | No product-value feature and no consideration endpoint. |
| `beta_delta0` | N | R — purchase intention repeats across waves as described, but no inspectable file, pre-exposure baseline or controlled exposure. | R — `PI1`–`PI3` are stated purchase intention. | Neither dataset provides the current conditional exposure-attributed intention endpoint with q0/baseline and exposure/control. |
| `beta_delta_r` | N | R — panel congruence constructs do not equal q_R. | R — informativeness is not q_R; PI is stated intention. | No item-level relevance probability, baseline/control or exposure attribution. |
| `beta_delta_t` | N | R — parasocial relationship/interaction is not q_T. | R — content trust is related, not q_T; PI is stated intention. | No baseline/control or exposure-attributed endpoint. |
| `beta_delta_f`, `beta_delta_s` | N | N | N | No price/discount/budget/price-sensitivity or experimental price exposure. |
| `beta_delta_v` | N | R — brand attitude is not product value. | R — brand credibility is not product value. | No respondent×product value and no exposure-attributed intention outcome. |
| `beta_delta_b` | N | R — brand attitude is not brand familiarity. | R — brand credibility is not brand familiarity. | No baseline awareness/recognition/use feature. |
| `beta_delta_i` | N | N | N | No category-involvement measure. |
| `beta_delta_k` | N | N | N | No perceived risk measure. |
| `beta_e0` | N | N | N | No logged engagement action. |
| `beta_ef` | N | N | N | No content-format match or engagement event. |
| `beta_eu` | N | N | A — `INF1`–`INF3` informativeness may proxy perceived usefulness, but is not assigned `usefulness`. | No engagement action and no content-level feature assignment. |
| `beta_eq` | N | N | N | No content-quality feature or action outcome. |
| `beta_eh` | N | N | A — `ENT1`–`ENT5` are direct-ish perceived entertainment indicators, but only a proxy for the content field. | No assigned item-level entertainment value and no engagement action. |
| `beta_es` | N | N | N | No viewer social-engagement propensity or prior platform action. |
| `beta_ec` | N | N | N | No call-to-action measure/manipulation. |
| `beta_ep` | N | N | N | No promotion-irritation measure, sponsor variable or action outcome. |

The grouped rows above cover all **47 beta parameters**: 6 attention, 2 relevance, 8 trust, 5 affordability, 9 consideration, 9 attributed-intention, and 8 engagement. The four relevance weights have only the Zenodo informativeness items as a weak/related content-perception clue, not the separate topic, language, format, usefulness and relevance variables required to estimate them. `spend_share`, `budget_reference_inr`, `price_reference_inr`, and `budget_floor_inr` have no observations in any of the three datasets.

## 6. Statistical usability and confounding

### 6.1 Outcomes that can be analyzed from Zenodo

Potential exploratory outcomes are the item-level or carefully scored aggregate **Likert responses** for the six named constructs. Before fitting even an exploratory model, the original scale documentation, anchors, item coding, scoring and inclusion criteria should be obtained. The records permit basic item distributions and possibly factor/reliability/association checks, with strong qualifications. Purchase-intention items can be analyzed as stated-intention responses, preferably preserving their ordinal scale or validating a latent construct. They cannot be treated as actual purchase, q0, or the Phase 2 conditional `q_delta` binary outcome.

No data in the inspected file support models of attention, affordability, consideration, action engagement or purchase behavior. There is no assignment/treatment field and no baseline measure. The SmartPLS workbook’s path estimates are SEM associations over its own constructs and scale, not coefficients in Trendspell’s logistic equations. Its bootstrap draws do not establish coefficients for this different target model.

### 6.2 Sample size, variation and clustering

The 202 rows have visible within-item variation, so zero variance does not prevent all exploratory descriptive summaries. But there are only 202 reported responses, no respondent IDs to verify uniqueness, no creator or product IDs, no content assignment, and no known sampling strata. Thirty-one indicators are associated with only six broad constructs; the current Phase 2 system has 47 betas plus transformations and conditional stages. A 202-row self-report dataset cannot identify that full system. The workbook’s 5,000 bootstrap samples do not increase the independent sample size.

Creator/product clustering cannot be modeled: creator/product identifiers and the number of unique sources/products are not present. Repeated observations cannot be identified: one row has no wave/stimulus ID, and the identical all-3/all-5 rows cannot be classified as duplicates versus genuine straightlining. Common-method and self-selection bias are likely concerns because predictors/outcomes are all same-time self-reports and the sampling method is not documented. These are limitations, not grounds to delete rows or infer a probability sample.

### 6.3 Model-form incompatibility

Trendspell’s q outputs are probabilities connected to binary or conditional events, with explicit feature definitions and dependencies. The Zenodo responses are 1–5 questionnaire items, and its outcome wording does not define an event threshold or binary purchase event. Dichotomizing Likert responses after seeing the data would invent a target and discard information. If the study aims to explore the supplied survey’s constructs, use analyses appropriate to ordinal/latent survey measures and disclose their descriptive scope; do not force the data into the current equation form.

## 7. Cross-dataset compatibility

The datasets must **not** be merged or stacked based on similar labels.

| Compatibility question | Sports Mendeley vs four-wave Mendeley | Either Mendeley record vs Zenodo | Consequence |
|---|---|---|---|
| Actual rows/files | Neither file set was accessible; cannot compare. | Mendeley files inaccessible; Zenodo has 202 rows/31 fields. | No data-level merge possible. |
| Population/age | Sports description says India Gen Z age 18+; panel says Indian fashion/beauty followers with no age range. | Zenodo title says Gen Z/local beauty but respondent age/geography are undocumented. | Do not assume the three share India or 18–25 samples. |
| Geography | Sports page has Indian institution/eligible Indian respondents; panel says Indian consumers. | Zenodo author affiliation is not respondent geography. | No defensible geographic harmonization for Zenodo. |
| Constructs | Sports: SIM/content value/brand value/consumer attitude/intention, seven-point. Panel: congruence, parasocial, intention, attitude across four waves; exact item wording unavailable. | Zenodo: 31 item prompts and 1–5 responses for source traits, informativeness, entertainment, content trust, brand credibility, intention. | Similar labels do not establish construct equivalence; scales and item wording differ. |
| Repeated measures | Panel claims four waves but IDs, attrition and intervals cannot be verified. Sports has no repeated structure described. | Zenodo CSV is one row per response; no wave or respondent key. | Cannot align waves, estimate a shared longitudinal model, or treat rows as paired. |
| Collection period | Sports record published Oct 2026, collection dates unknown. Panel published Apr 2026, dates/intervals unknown. | Zenodo published Jul 2025, collection dates unknown. | Publication date is not collection date; no temporal harmonization. |
| Sampling / missingness | Not in accessible files; unavailable. | Zenodo has no blanks in 31 fields, but sampling and respondent uniqueness are unknown. | Missingness and selection mechanisms are not comparable. |

Even if all files were later obtained, a merge would require respondent-level or study-level IDs, compatible question wording/scales, aligned eligibility and dates, documented sampling/weights, and a defensible harmonization plan. The current records do not provide these. Analyze study-specific constructs separately unless and until those conditions are met.

## 8. Recommendations and observations Trendspell still needs

### 8.1 Dataset disposition

* **Sports Mendeley:** do not use for calibration now. The metadata is relevant to Indian influencer/content/intention constructs, but the empty public file list means there are no inspectable actual observations. If files become available, first verify n, actual questionnaire, sampling, coding, privacy/consent, and whether the dataset includes respondent-level rows. Even then it would likely support associations/construct checks, not the full Phase 2 engine.
* **Four-wave Mendeley:** do not use for calibration now. Its described longitudinal design could be valuable for intention and relationship stability, but no respondent IDs, waves, item text or row-level data are accessible. Request/await an actual public file set before any analysis. Do not treat a title/abstract as proof of panel data availability.
* **Zenodo:** use only for exploratory construct/item review, not parameter estimation. Cite its CC BY 4.0 record and preserve source files unchanged. Do not merge it with the Mendeley descriptions. Do not turn its SmartPLS estimates into Phase 2 beta values.

### 8.2 Observations Trendspell must collect

To estimate and validate the model’s stages, Trendspell needs a new, consented, well-documented dataset with linked rows across participant, creator, content item, product, assignment and outcome:

1. **Attention/exposure:** randomized or logged eligible exposure, delivery, platform, format, language and exposure dose; a predeclared, measurable view/attention event and retention of non-attentive assigned participants.
2. **Relevance and content features:** exact assigned topic, language, format, usefulness, clarity, quality and entertainment attributes; viewer need/profile measures; item-specific relevance response. Keep the component features distinct so relevance weights can be identified or shown to be redundant.
3. **Creator/source trust:** multiple creator IDs and audience-level credibility ratings with expertise/trustworthiness dimensions; pre-exposure, viewer×named-creator trust; distinct post-exposure message credibility and sponsorship/disclosure records. Cross creators and content conditions rather than confounding each creator with one style/product.
4. **Affordability and price response:** exact product/SKU, price, discount, net price and offer assignment; category-specific budget/spending range and affordability judgment; multiple randomized price/discount levels per respondent. Record financial circumstance minimally and optionally.
5. **Consideration/intention:** defined consideration item/outcome after exposure; product/brand-specific pre-exposure `q_0` measurement with horizon; post-exposure intention; a randomized/control comparison to separate baseline intention from exposure-attributed intention. Keep intention distinct from transactions.
6. **Behavioral engagement:** timestamped, defined actions (at least one initial binary action) in a specified window, with action opportunities and platform conditions. Trait propensity may be a separate pre-exposure input.
7. **Risk, involvement, research, familiarity and value:** pre-exposure category/product-specific measurements with documented scales and scoring; distinguish brand awareness/experience from brand credibility, and perceived value from product attributes.
8. **Population/design metadata:** adult age 18–25 eligibility, language, platform, operational metro/non-metro definitions, financial-context bands, recruitment channel, consent/version, dates, sampling/quotas, participant pseudonymous ID, wave/stimulus/creator/product IDs, missingness and retention rules. For repeated observations, retain cluster keys and treatment assignment.
9. **Actual purchase, only if claimed:** separate opt-in transaction/receipt/retailer record with exact item, defined time window, cancel/return handling, and randomized or defensible comparison. Do not infer purchase from intention, clicks, or engagement.

Before the main study, use cognitive interviews to refine translated measures, a technical/instrument pilot to estimate missingness and response distributions, and a randomized exposure pilot to check event rates and treatment variation. Size the eventual sample through a design-specific simulation using observed event rates, parameter count, predictor distributions, participant/creator/content clustering and target precision. Do not fit all 47 coefficients merely because a dataset has many item rows or bootstrap draws.

## 9. Limits of this audit

* The Mendeley datasets could not be inspected beyond their pages because those pages expose no actual files and the public API required authentication. No sign-in or private-access attempt was made. If the public pages later publish files or authors supply a licensed copy, the findings about missing actual columns/sample sizes must be revisited.
* Zenodo’s file metadata and all three files were inspected locally; respondent geography, age, sampling, recruitment, collection time, consent and original scale anchors remain undocumented in the retrieved record/files. No external inference is made about them.
* This is a feasibility audit, not a reanalysis of the SmartPLS structural model or an empirical validation of any Trendspell construct. The CSV’s ordinal data have not been used to produce coefficient estimates or infer population effects.
* Dataset inclusion/license does not by itself prove participant consent covered all forms of secondary use. Before analysis beyond exploratory review, confirm the data deposit’s ethics and use conditions with the record owner/associated publication.

## 10. Sources

* Sharma, P. K. (2026). *Survey Data on the Influence of Sports Influencer Marketing, Content Value and Brand Value on Consumer Attitude and Purchase Intention toward Energy Drinks among Indian Gen Z Consumers*. [Mendeley Data v1](https://data.mendeley.com/datasets/mcxgc2bx9c/1), DOI 10.17632/mcxgc2bx9c.1.
* Malik, J., & Mangla, V. (2026). *Longitudinal Evidence from a Four-Wave Panel Study*. [Mendeley Data v1](https://data.mendeley.com/datasets/4dw84gckfw/1), DOI 10.17632/4dw84gckfw.1.
* Karima, A. N. (2025). *“Not Just Pretty Posts”: How Micro-Influencer Credibility and Content Value Drive Generation Z's Purchase Intention and Foster Innovation in Local Beauty Industry*. [Zenodo v1](https://zenodo.org/records/16424522), DOI 10.5281/zenodo.16424522.
* Trendspell, [`research/phase_4_behavioural_calibration_research.md`](phase_4_behavioural_calibration_research.md), coefficient inventory and current equation definitions.
