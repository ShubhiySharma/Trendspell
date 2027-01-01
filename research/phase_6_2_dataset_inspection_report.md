# Phase 6.2 — Dataset inspection report

**Inspection basis:** local files already present from the earlier Phase 4.1 public-data audit; Zenodo landing record reviewed again on 31 December 2026. No restricted data or new dataset was accessed.

## Candidate selected: Zenodo record 16424522

Record: Amanda Najwa Karima, “Not Just Pretty Posts”: How Micro-Influencer Credibility and Content Value Drive Generation Z’s Purchase Intention and Foster Innovation in Local Beauty Industry, [Zenodo v1](https://zenodo.org/records/16424522), published 26 July 2025, DOI [10.5281/zenodo.16424522](https://doi.org/10.5281/zenodo.16424522). The record identifies the work as an open dataset and lists three files. The record displays a CC BY 4.0 license in the previous Phase 4.1 audit. License status does not resolve participant-consent provenance or every secondary-use question; no such details were found in the reviewed record/files.

### Observed rows and fields

The already-local `Questionnaire Result_Amanda Najwa K.csv` has a semicolon delimiter, a header with 31 codes, and **202 response rows**. The prior file audit found no blank cells and values from 1 through 5 in all 31 item columns. It found six rows involved in repeated full-response patterns (four all-3 rows and two all-5 rows); without respondent IDs or collection logs, these cannot be classified as duplicates or genuine repeated patterns. The dataset contains no respondent IDs, demographics, geography, age, platform, timestamps, recruitment source, creator/product IDs, exposure assignment, baseline measure or event/purchase fields.

The companion `Questionnaire Item_Amanda Najwa K.csv` contains these groups:

| Group | Codes | Relevant wording / content | What is and is not measured |
|---|---|---|---|
| Credibility | MIC1–MIC9 | Includes “The influencer projects great reliability” (MIC4), “The influencer seems very honest” (MIC5), and “The influencer seems very competent” (MIC9), plus attractiveness, elegance, style, sincerity, product/sponsored-brand confidence and experience. | A heterogeneous item set. MIC4 is a single reliability perception; the file does not establish a validated one-dimensional credibility composite. |
| Informativeness | INF1–INF3 | Relevant, timely information; information when needed. | Perceived informativeness; no assigned educational skincare stimulus or consideration measure. |
| Entertainment | ENT1–ENT5 | Fun, excitement, delight, enjoyment and thrill. | Perceived entertainment, not an observed action. |
| Trust in Micro-influencers’ Content | TMC1–TMC6 | Honest, trustworthy, genuine, ethical, sincere, authentic. | General content-trust responses; no named creator/message key or pre-exposure trust measurement. |
| Brand Credibility | BCR1–BCR5 | Brand promises, claim believability, commitment and trust. | Brand credibility, not creator trust or brand familiarity. |
| Purchase intention | PI1–PI3 | Likely to buy because of posts; possible store visit because of posts; probable purchase if a need arises. | Stated intention/visit intention. No actual purchase, defined horizon, pre-exposure baseline or assigned exposure. |

### Scale, population and recruitment

The result values are coded 1–5, but the item CSV does **not** provide response anchors, polarity labels, reverse coding, missing-value rules or an authoritative composite scoring rule. The ordinal ordering can be used only conditionally on 1–5 representing ordered response categories; the direction of favorable agreement is not documented. No questionnaire method sheet or sampling frame was found in the local three files or record metadata.

The title references Generation Z/local beauty, and the record identifies the author’s institutional affiliation. Neither is evidence of respondent age, country, recruitment method or population coverage. Accordingly, sample population and recruitment method are **unverified**. The row count is an observed-file fact; it is not a claim of 202 unique, independent, Indian 18–25-year-old participants.

## Other candidate dataset records

The Mendeley Instagram influencer record reports 391 responses in its description, but its accessible landing page exposes an empty Files section. Its sample’s country/population, item wording, scales, missingness and rows are unverified. The four-wave fashion/beauty panel description claims India and repeated intention/attitude constructs, but the accessible page likewise exposes no named respondent file. Those records do not qualify as inspectable datasets for this Phase 6.2 question. No other accessible candidate improves on the Zenodo file’s actual co-located credibility/intention items.

## Access and provenance disposition

The Zenodo files were already present under `data/reference/phase_4/zenodo_16424522/` and are described in detail in [`phase_4_1_public_dataset_audit.md`](phase_4_1_public_dataset_audit.md). This Phase 6.2 review relied on those files and record metadata; it did not access gated data, bypass registration, or contact the authors. Terms are recorded as CC BY 4.0 in the prior audit, but consent/ethics documentation and respondent-level provenance remain unavailable.
