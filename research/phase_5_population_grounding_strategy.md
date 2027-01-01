# Phase 5 Population Grounding Strategy

## Objective

Improve the empirical basis for selected Phase 1 viewer characteristics and their relationships while retaining the current seeded generator, schemas and assumption mode. The existing engine uses largest-remainder allocation from configured marginals and seeded shuffling; it has no weighting/calibration stage, and the configured values do not claim to estimate India.

## Sources and target fit

Prioritize HCES 2023–24 and PLFS 2023–24 for recent household/person socioeconomic and education/employment relationships; evaluate CMS:T 2025 for current rural/urban digital access; use 2011 Census tables for small-area demographic context only. IHDS-III (2022–24) is a promising recent source for published socioeconomic/digital-inclusion findings, but its row-level access and terms were not confirmed. NFHS-5 and earlier IHDS are secondary sources for specific constructs after access/terms checks. Do not pool surveys as though they were one sample. They have different targets, frames, years, questionnaires and outcomes.

Trendspell’s modeled population is a deliberately scoped synthetic audience aged 18–25, focused on Instagram/YouTube and beauty/personal-care content, with Hindi, English and Tamil prominent. No candidate source represents that exact intersection. Start with margins that the source actually measures (e.g., age × sex × education × rural/urban, or household consumption by rural/urban/state). Do not fabricate state, language, metro, social-platform or product-interest cells where data do not support them.

## Candidate fields and compatibility

| Trendspell concept | Candidate evidence | Compatibility and boundary |
|---|---|---|
| Age, sex, education, work status | Census, PLFS, HCES, NFHS | Strongest direct demographic overlap; harmonize age groups/definitions and respect each survey universe and weights. Phase 1 currently has age only, no sex/education/work fields. Any extension to schema is a later reviewed change. |
| State, rural/urban | Census, PLFS, HCES, CMS:T, TUS, NFHS | Direct geography only at published levels and available microdata granularity. Trendspell Tier 1/2/3 is not a standard survey variable; define a documented crosswalk before use. |
| Household consumption/affordability context | HCES; IHDS; PLFS earnings for individual employment context | Household consumption is not personal disposable budget. Do not map MPCE or household expenditure directly to `monthly_discretionary_budget`. At most construct scenario bands or a separate household-context field with transparent uncertainty. |
| Internet/mobile access | CMS:T 2025, NFHS-5, IAMAI/Kantar report | Supports access eligibility/context, not app, platform, category or content use. “Ever used internet” differs from recent internet-use definitions. |
| Language | Census language tables; survey interview languages/region | Census mother-tongue counts do not equal preferred/understood media language. A language crosswalk needs a measured source variable, definition and uncertainty. |
| Interests, creator trust, ad tolerance, price sensitivity, shopping/research habits, content format preference | No matching general-purpose official dataset identified | Keep these as labeled assumptions until a population-matched survey measures them. Do not proxy from geography, income or education. |

## Estimation options

1. **Start with weighted descriptive tables.** Obtain an authorized file and accompanying questionnaire, codebook, design variables, weights and release note. Reproduce a small number of source-published weighted estimates before making constraints. Record source rows and missingness; keep PSU/strata where available.
2. **Reweight an existing synthetic population only when joint targets exist.** Compare generated profiles with compatible weighted margins. Use rake/IPF for a small set of stable categorical margins when target definitions align and all required cells have support. Retain diagnostics: margin discrepancies, extreme weights, effective sample size, unsupported cells and sensitivity to margin selection.
3. **Use IPU only for a demonstrated household/person requirement.** It can be considered when household and individual joint controls are available and the synthetic records preserve household membership. Current Phase 1 viewers are stand-alone individuals, so IPU adds no value now.
4. **Sampling/reweighting rather than rebuilding.** Add a separate optional calibration/reweighting layer around generated records, not inside the existing generator. If the source only supplies public aggregate margins, perform constrained sampling or post-stratification. Do not assert valid joint relationships from separate marginal tables.
5. **Bayesian models only for a real estimation need.** They may combine noisy/sparse compatible evidence and expose uncertainty, but cannot fix mismatched constructs or absent joint data. Do not select this method by default.
6. **CTGAN or similar only if row-level, lawful, sufficiently rich and representative data justify it.** A generator cannot make a biased sample representative, recover unobserved platform behaviors, or guarantee privacy. First compare simpler weighted sampling and IPF. No training data of adequate target fit is presently identified.

## Suggested staged design

### Stage 0 — source audit, not population changes

For each selected source record collection period, population/universe, geography, unit, weights, strata/PSUs, exact variables, missingness, suppression, license/undertaking and release checksum. Review actual dictionaries/questionnaires before any download. Make a small variable crosswalk that labels direct, proxy and absent.

### Stage 1 — external benchmark report

Produce weighted source summaries for just compatible fields (e.g., age and rural/urban for CMS:T or education and labour status for PLFS). Compare these descriptively with Phase 1’s configured distributions. Report differences as “assumption versus source benchmark,” not “model error” unless the target populations match. Keep survey estimates and confidence/relative-standard-error notes.

### Stage 2 — optional population constraints

Propose a versioned set of constraints with source, year, geography, population and definition. Use sensitivity scenarios when multiple reasonable source definitions exist. Preserve the original seed behavior and base configuration; expose calibration as an opt-in, named profile that records the constraint set and algorithm.

### Stage 3 — evaluation

Check weighted target margins and joint tables not used in fitting, where a comparable independent table exists. Test stability across compatible years/source releases, differences by age/sex/sector and synthetic population seed. Monitor zero cells and extreme weights. Do not call this behavioral validation.

## Integration requirements (future implementation)

- Do not replace `src/trendspell/population/distributions.py` with unlabeled empirical values. Add provenance-bearing constraint inputs separately.
- Do not silently change viewer/creator schemas or generated artifacts. If a new field (e.g. sex, education, household context or access) is justified, assess backward compatibility and update validation/serialization/tests in a separately authorized implementation task.
- Keep survey weight semantics separate from the number of simulated synthetic viewers. A sample weight is not a request to generate that many records.
- Keep creator generation separate: household surveys do not provide a representative creator census, credibility scores, follower distributions or creator-product fit.
- Include the source vintage, filter, harmonization, weighting method, target margins, diagnostics and code version in the population output manifest.

## Risks and non-estimable population facts

The public sources reviewed do not directly establish the current distribution of Instagram versus YouTube use among Indian 18–25 beauty/personal-care users by Hindi/English/Tamil, metro status and socioeconomic strata. IHDS-III and CMS:T can improve broad digital-access context but do not establish platform-specific beauty-content audiences. They do not supply current creator/viewer affinity weights or creator traits. Household expenditure cannot identify an individual viewer’s discretionary funds. Current definitions of Tier 1/2/3, “metro,” “non-metro,” Hinglish use and platform use need explicit operational definitions before calibration.

The earliest useful step is a narrow weighted benchmark using one recent MoSPI source and a predeclared set of compatible demographic margins. No population engine implementation is recommended until that benchmark and the exact release terms have been reviewed.
