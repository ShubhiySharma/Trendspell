# Phase 5.4 — PLFS 2023–24 methodology review

**Review date:** 31 December 2026  
**No restricted records were accessed.** Findings below come from public MoSPI/NSSO documents and catalog metadata.

## Release and survey population

The release is the Periodic Labour Force Survey (PLFS), July 2023–June 2024, catalog ID `DDI-IND-CSO-PLFS-2023-24`. The official annual report says the survey covered the Indian Union except villages in the Andaman and Nicobar Islands that remained extremely difficult to access. PLFS is a household survey used primarily for labour-force estimates. It is not a survey of social-media users or an audience panel.

The official report defines a household as people who normally live together and take food from a common kitchen, with stated exceptions for temporary visitors/guests and temporary stay-aways; it also describes how hostel/hotel inmates may form single-member households. Thus the best denominator description is **persons recorded in households within the PLFS survey frame and coverage**, not every conceivable Indian resident regardless of survey frame. Exclusions from coverage and survey-defined membership must accompany the benchmark.

## Geographic coverage and classification

The survey reports India, rural and urban results, with State/UT and district fields in the unit-level person and household dictionaries. Rural sampling frames use 2011 Population Census villages (Panchayat wards in Kerala); urban sampling frames use Urban Frame Survey (UFS) blocks. Urban strata are formed within NSS regions using 2011 Census town population-size classes: under 50,000; 50,000 to under 300,000; 300,000 to under 1.5 million; and individual cities of 1.5 million or more. Rural areas within an NSS region form rural strata, with rural sub-strata organized by village population.

These are not Trendspell’s `Tier 1`/`Tier 2`/`Tier 3` definitions. The PLFS sector is rural/urban. State/UT and district codes require the release’s official code/layout crosswalk; a district or state is not a Viewer city identity.

## Sampling design

The PLFS 2023–24 design is stratified and multistage:

1. **First-stage units (FSUs):** urban UFS blocks; rural Census villages (Panchayat wards for Kerala), selected PPS with replacement as described in the annual report.
2. **Intermediate units where applicable:** hamlet groups in rural FSUs and sub-blocks in urban FSUs for large FSUs.
3. **Ultimate-stage units (USUs):** households. Households are allocated/selected within second-stage strata; the public method describes separate rural and urban structures.
4. **Stratification:** urban strata within NSS regions based on Census 2011 town-size class; rural NSS-region strata with population-ordered rural sub-strata. Two independent sub-samples are used in the stated design.
5. **Time/panel:** rural samples have no revisits and 25% of annual FSU allocation is covered each quarter. Urban selected households are visited four times, once for first visit and three times for revisit, across the four-quarter panel. The annual report identifies first-visit samples for many annual tables; for an annual person age distribution, use the annual first-visit convention and do not stack urban revisits as new people.

The annual report describes 12,800 FSUs allocated and 12,743 surveyed, and identifies 101,920 first-visit households and 418,159 person records. These are sample counts, not weighted population totals. Do not use these counts as denominator statistics.

## Files, record units, and relationships

The catalog lists household files `hhv1` and `hhrv`, and person files `perv1` and `perrv`. The `v1` files are first-visit data; `rv` files are revisit data. The person file `perv1` has catalog-listed `Age`, `State/UT Code`, `District Code`, `Sector`, survey quarter, visit, sample household number, person serial number, stratum/sub-stratum, sub-sample, FSU, and `Sub-sample wise Multiplier` fields. Household `hhv1` separately lists its survey/selection identifiers and `mult_hhv1` multiplier. The annual report’s schedule identifies sample FSU, sector, stratum/sub-stratum, sub-sample, sample household, and person serial number.

These public field listings establish the intended person/household and first-visit/revisit file types. The exact join key composition, duplicate checks, special response cases, and how the person and household multiplier fields correspond must be verified against the complete official data layout/readme before processing an approved file. No file joins have been performed.

## Age variable and missingness

The official concepts section defines age as **age in completed years as of the date of survey**, recorded for household members. The person dictionary identifies the field as `b4q6_perv1` (“Age”) in the first-visit person file. That supports an exact integer age filter without interpolating from the report’s broader age bands.

The public catalog’s variable summary marks all 418,159 `perv1` age rows valid and zero invalid, and reports numeric minimum 0 and maximum 114. Those are catalog metadata summaries, not a verified file-level missingness or semantic audit. The public variable page does not expose a missing/special-code list. After authorized access, verify sentinel/nonresponse codes, the full distribution and record counts against the exact layout. Do not treat age 0 as missing merely because it is outside the 18–25 target; it is outside the target by the specified age filter.

## Estimation weights and uncertainty

The catalog lists `mult_perv1` (“Sub-sample wise Multiplier”) in the person first-visit file and `mult_hhv1` in the household first-visit file. The annual report’s Appendix D supplies separate design-based annual estimators for rural and urban sectors, combines the two sub-samples, aggregates estimates over strata (and rural sub-strata), and defines ratio estimates and error/RSE calculations. The report’s urban annual estimator uses first visits from the four panels; rural annual estimates use first-visit samples from the four quarters.

The denominator/age proportion is a **ratio of design-weighted estimated person totals**. It must follow the official annual estimator, not a naïve mean of weights, an unweighted row share, a guessed scale factor, or a simple sum over repeated visits. The candidate person weight field is `mult_perv1`; however, whether it can be applied directly to each person record for this estimand, or whether age indicators must be summed within sample households and estimated using the corresponding household/design multiplier, must be confirmed from the official layout and instructions against the Appendix D estimator. No formula or scaling change is invented here.

The Appendix D design variables needed for variance/precision include sector, stratum, rural sub-stratum, urban panel, sub-sample, FSU, and the household/second-stage structure as applicable. The public report provides an RSE methodology. For a final 18–25 age distribution, estimate numerator and denominator under the same design and calculate uncertainty with the official ratio method. State/UT estimates for the 18–25 subset require a reliability check; the general PLFS report warns that some State/UT sample sizes can be inadequate for some characteristics. No state-specific result is approved in this design.

## Implications for the proposed age benchmark

- Use the all-India, rural-plus-urban annual survey population as the first scope, respecting the PLFS geographic exclusion.
- Use first-visit annual person observations, not person revisits as additional people.
- Filter to ages 18 through 25 inclusive; do not restrict to age 15+ (that is a common labour-indicator universe, not this demographic estimand).
- Do not restrict by labour status, gender, education, internet use, or platform use.
- Present rural/urban separately only as secondary context with design weights and adequate precision.
- Consider State/UT breakdowns only after sample/reliability checks; do not produce city-tier estimates.
- The source can estimate an age distribution among its covered population, but cannot establish an Instagram/YouTube or Trendspell-beauty-viewer population.

## Official sources reviewed — 2026-12-31

- [PLFS 2023–24 Annual Report, public NSSO/MoSPI report hosted by DGE](https://www.dge.gov.in/sites/default/files/2025-05/Annual_Report_Periodic_Labour_Force_Survey_23_24_0.pdf) — population, coverage, survey design, age definition, published sample structure, annual estimation procedure, schedule.
- [PLFS 2023–24 catalog](https://microdata.gov.in/NADA/index.php/catalog/213) and [person dictionary](https://microdata.gov.in/NADA/index.php/catalog/213/data-dictionary/F4) — records, listed variables, file names.
- [PLFS household first-visit dictionary](https://microdata.gov.in/NADA/index.php/catalog/213/data-dictionary/F2?file_name=hhv1) — household-level design and multiplier fields.
- [PLFS related technical materials](https://microdata.gov.in/NADA/index.php/catalog/213/related-materials) — layout, readme, manuals, estimation procedure, NMDS, and updated instruction are listed. Attachments could not be individually retrieved through the reviewed public browser route; their file-level details remain pending.
