# Phase 6.3 — Data quality report

**Analysis date:** 31 December 2026  
**Source:** existing local copy of the Karima “Not Just Pretty Posts” Zenodo v1 dataset; [record 16424522](https://zenodo.org/records/16424522), DOI [10.5281/zenodo.16424522](https://doi.org/10.5281/zenodo.16424522).  
**Input file:** `data/reference/phase_4/zenodo_16424522/Questionnaire Result_Amanda Najwa K.csv`, semicolon-delimited CSV. The source file was read only and not modified.

## File and variable checks

The response CSV has 31 coded columns and **202 data rows**. Required variables `MIC4` and `PI1` are present. Each has 202 nonblank integer values, all in the observed range 1–5. There are **202 usable pairs**. No missing MIC4 or PI1 values, invalid values, out-of-range values, or malformed-width rows were found. Missing values were not discarded or imputed; there are none in these two columns.

Both items display all five numeric response codes. The questionnaire item file defines MIC4 as “The influencer projects great reliability” and PI1 as “Likely to buy certain products because of his/her posts.” The item file does not document response anchors, polarity, reverse coding or scoring rules. Thus 1–5 code ordering is plausible from the integer categories, but the semantic meaning of “higher” cannot be established from supplied documentation. The results below describe association in the ordered numeric codes, conditional on those codes representing ordered categories. No favorable/unfavorable interpretation is assigned to a particular endpoint.

## Duplicate patterns and identifiers

No respondent identifier is available. There are 198 distinct full 31-item response patterns among 202 rows, leaving **4 excess rows** when exact full-row patterns are collapsed. Two patterns repeat: one occurs 4 times and is an all-3 response pattern; another occurs 2 times and is an all-5 response pattern. Identical responses may come from different people or duplicate submissions. The audit does not decide which. All 202 rows remain in primary descriptive analysis.

No demographics, respondent geography, age, recruitment method, platform, collection timestamp, creator/product identifiers, exposure assignment, baseline intention or actual behavior outcomes are present in the response file. The dataset title and creator affiliation do not establish who the respondents were. Population and recruitment remain undocumented. The record’s CC BY 4.0 label was recorded in the prior Phase 4 audit; the reviewed files do not document consent/ethics provenance.

## Quality disposition

The data can support a descriptive two-item ordinal-code association for these deposited rows. The lack of anchors limits the semantic interpretation; lack of IDs limits deduplication and independence assessment; lack of sample design prevents population inference; and the single-item measures do not validate broader latent constructs. No respondent-level or identifying details are included in the generated outputs.

Reproducible aggregate outputs and analysis code are in [`research/results/phase_6_3/`](results/phase_6_3/) and [`research/scripts/phase_6_3_zenodo_ordinal_analysis.mjs`](scripts/phase_6_3_zenodo_ordinal_analysis.mjs). The output files contain only aggregated counts and statistics.
