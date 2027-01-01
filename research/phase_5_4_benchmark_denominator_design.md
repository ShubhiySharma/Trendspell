# Phase 5.4 — PLFS 18–25 age benchmark denominator design

**Status:** Method specification only. No benchmark values or input JSON have been created.

## Estimand

**Proposed estimand:** the design-weighted percentage distribution by single year of age among persons recorded in PLFS 2023–24 covered households who were aged 18–25 completed years as of their survey date.

This is a **contextual population reference** for Trendspell’s synthetic age profile. It is not an estimate of Instagram users, YouTube users, beauty-content viewers, or platform-eligible persons. PLFS does not measure those memberships.

## Denominator decision

Use the **all-India, rural-plus-urban PLFS-covered person population aged 18–25** as the primary denominator. The estimated denominator is the design-weighted total number of covered PLFS persons whose completed age is 18, 19, …, 25. It is not the survey’s overall all-ages person total, not its age-15-and-over labour-force denominator, not a raw respondent count, and not a count of households.

PLFS covers the Indian Union except hard-to-access villages in the Andaman and Nicobar Islands, and defines its survey population through household membership. The benchmark label must preserve this scope rather than claiming an exact census of every Indian resident.

### Geography

- **Primary:** all covered India, rural plus urban, combined using the official annual PLFS design estimator.
- **Secondary:** rural and urban age distributions separately, if desired, using sector-specific design estimation.
- **Optional later:** State/UT estimates only after confirming exact code mapping and evaluating 18–25 subset precision/RSE. A design-domain label does not ensure enough observations for the young-age subset.
- **Not supported:** Tier 1/2/3 distributions, city-tier conversions, or named city audience distributions. PLFS urban strata based on Census town-size classes do not define Trendspell tiers.

## Records and inclusion rules

1. Use PLFS 2023–24 first-visit annual records. The release catalog identifies `perv1` as the person first-visit file and `perrv` as the revisit person file. Annual PLFS reporting uses first-visit samples for the relevant annual tables; including urban revisits would repeat sampled people/households.
2. Use the person age field cataloged as `b4q6_perv1` and defined as completed age in years on the survey date.
3. Include ages 18 through 25 inclusive. Do not filter by employment, labour-force participation, student status, gender, geography, or internet use for the primary denominator.
4. Preserve the PLFS survey coverage and household/member definition. Do not state that this is a social-platform audience.
5. Resolve all sample status, response, replacement, casualty, age missing/sentinel, and record-key cases from the authorized release layout and README before computing. No rules beyond the public definitions are assumed here.
6. Keep household and person files distinct. Verify the approved weight application to the person-age characteristic under Appendix D. Do not sum `mult_perv1` across duplicate/revisit person records or substitute the household multiplier without method verification.

## Variables and weights

| Role | Catalog field(s) / design information | Decision |
|---|---|---|
| Age category | `b4q6_perv1` — Age, completed years as of survey date | Category `18`, `19`, `20`, `21`, `22`, `23`, `24`, `25`; values outside range do not enter the denominator. Verify sentinel codes in approved layout. |
| Candidate person expansion | `mult_perv1` — Sub-sample wise Multiplier, in `perv1` | Candidate only. Confirm interpretation, scale, and correct annual estimator from layout/instructions. |
| Household expansion cross-check | `mult_hhv1` — Sub-sample wise Multiplier, in `hhv1` | Do not substitute or multiply again. Resolve the person-vs-household implementation of the official estimator before processing. |
| Design and domain | Catalog-listed sector, State/UT, district, NSS region, stratum, rural sub-stratum, panel/quarter, sub-sample, FSU, sample household, second-stage stratum | Retain and use as required by Appendix D for annual aggregation and uncertainty. Verify full key composition in official layout. |
| Visit/file | First visit `perv1` / `hhv1`; revisit `perrv` / `hhrv` | Primary annual age benchmark is first-visit data. Revisit files are excluded to prevent repeated urban person/household records. |

## Weighted calculation

For each age `a ∈ {18, 19, …, 25}`, estimate the annual PLFS total of persons of age `a` using the official rural/urban, stratum/sub-stratum, panel/quarter, sub-sample and household design procedure. Denote this total `N_hat[a]`. Estimate the eligible total as:

```text
N_18_25 = sum(N_hat_a for a in 18..25)
P_a = 100 * N_hat_a / N_18_25
```

The age-domain indicator may be represented as a person-level age category or as the within-household number of persons in that age category, depending on the official estimator’s required unit and multiplier use. Confirm this with the public Appendix D and authorized layout before implementation. Use the same design method for each numerator and the denominator; estimate the ratio and its uncertainty using the official PLFS annual estimator. Do not add an assumed post-stratification/calibration step.

If the official method requires design estimates per stratum and then summing to all-India, follow that method. Do not replace it with a simple weighted share unless this is shown to be algebraically equivalent under the release’s weight structure. No percentage/count is calculated in this document.

## Missingness and invalid values

The public catalog labels the age variable’s catalog summary as 418,159 valid and zero invalid, with a numeric field range shown; this is not a file-level missing-value audit. The category page does not expose special-code definitions. After access, reconcile the field layout and README, raw values, response/survey codes, and first-visit record counts. If an age is genuinely unreported or invalid, report its unweighted and weighted coverage under the official estimator and state the denominator treatment. Do not silently assign it to a category, impute it, or infer it from household members. If age cannot be classified, the 18–25 denominator membership is unknown; resolve or explicitly bound that limitation before using the result.

## Provenance and quality record

Any approved derived aggregate should carry:

- PLFS release ID `DDI-IND-CSO-PLFS-2023-24`, survey period, catalog and report versions, retrieval date, filenames/checksums and authorized-use reference;
- precise covered-population, age range, geography, first-visit rule, unit, denominator, estimator and weight field/use;
- code/category mapping, missingness and response exclusions, weighted totals, unweighted contributing record counts, RSE/design uncertainty, and any state-cell suppression;
- method/version/configuration, software environment, validation against the official annual method or suitable published result, and attribution text;
- written permission status for retaining and publishing the derived result.

Do not store raw PLFS files or unauthorized weights in this repository. If small-cell or output rules are imposed by MoSPI, preserve them.

## Phase 5.1 compatibility

The Phase 5.1 schema can hold weighted category totals and denominators, but the comparator requires the reference population ID `trendspell.phase1.synthetic_viewers.age_18_25.v1` for a supported result. PLFS’s covered residents aged 18–25 are **not proven identical** to Trendspell synthetic viewers; neither the age range nor “India-focused” wording proves audience equivalence. Therefore:

- A later aggregate may be compared as a clearly labeled **contextual age-distribution comparison** only if the tool’s output/metadata can preserve that boundary without asserting population equivalence.
- Do not assign the synthetic target ID to PLFS merely to make the comparator report the dimension as supported.
- Under the current comparator contract, a real PLFS population definition distinct from the synthetic target will be marked unsupported. Phase 5.4 does not change the comparator. A future separate context-report contract or an explicit reviewed definition update may be needed.
- This benchmark must not recalibrate viewers, change the Viewer schema, or imply platform representation.
