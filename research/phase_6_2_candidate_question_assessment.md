# Phase 6.2 — Candidate question assessment

**Decision: A — a suitable, narrowly scoped estimand and an inspectable dataset have been identified for an exploratory analysis plan.** This decision is limited to a descriptive association among the 202 rows in the local Zenodo file. It does not support population inference, causal claims, or Phase 2 parameter estimation. Review date: 31 December 2026.

## Evidence reviewed

Reviewed all six Phase 6.1 documents; `phase_2_behavioural_model.md`; `src/trendspell/behavioural/probabilities.py` and `parameters.py`; `phase_4_behavioural_model_measurement_alignment.md`; `phase_4_measurement_decision_register.md`; `phase_5_evidence_data_foundation.md`; and the prior file-level `phase_4_1_public_dataset_audit.md`. The only candidate with respondent-level rows and an inspectable item list is the existing Zenodo “Not Just Pretty Posts” survey. Its 202-row CSV contains 31 coded responses across six item groups. No other dataset with accessible row-level data in this audit is more compatible.

## Comparison of candidate questions

| Candidate question | Required fields | Evidence found | Assessment |
|---|---|---|---|
| 1. Perceived influencer credibility and stated purchase intention | Same respondent’s credible-source measure and product/post-specific intention item; defined ordered scales and population. | Zenodo has nine mixed credibility-labeled items and three stated purchase-intention items in the same 202 rows. No IDs, anchors, sample frame or documented respondent population. | **Strongest.** Supports a limited item-level ordinal association in the observed file. Not a validated composite, population estimate or Phase 2 coefficient. |
| 2. Sponsored-content disclosure and trust | Recorded sponsorship and disclosure condition plus same-level trust outcome, preferably varied/assigned. | Zenodo item wording mentions a sponsored brand in one credibility item, but has no sponsorship field, disclosure condition or clarity measure. | Not measurable from available fields. Wording does not establish disclosure exposure. |
| 3. Educational skincare content and product consideration | Educational-content exposure/assignment, skincare context, and distinct consideration outcome. | Zenodo has broad informativeness items and purchase-intention items; no educational-content assignment, skincare-specific item key or consideration outcome. | Not measurable; adjacent words do not establish these variables. |
| 4. Perceived affordability and stated intention | Price/offer, individual affordability measure and intention at the same product level. | No price, budget, discount, affordability or sensitivity fields in Zenodo. | Not measurable. |
| 5. Creator-audience similarity and trust | Similarity measure and trust outcome tied to the same creator/respondent. | No similarity items, creator identity or respondent×creator linkage. | Not measurable. |

## Selected question and interpretation

**Question:** Among the 202 response rows in the Zenodo file, how strongly are the coded ordinal responses to `MIC4` (“The influencer projects great reliability”) associated with coded ordinal responses to `PI1` (“Likely to buy certain products because of his/her posts”)?

This deliberately uses one item per construct. The nine-item `Credibility` group mixes attractiveness, style, reliability, honesty, sincerity, confidence in a product/sponsored brand, experience and competence; calling its unvalidated mean a unitary credibility scale would make a stronger measurement claim than the files justify. `PI1` is a stated-intention item, not an observed consideration, click, or purchase. The item wording is reported in the dataset’s questionnaire CSV and the exact record is [Zenodo record 16424522](https://zenodo.org/records/16424522).

The estimand is **descriptive/associational**: the finite-file Spearman rank correlation between the recorded `MIC4` and `PI1` values among the 202 included rows, conditional on the assumption that their 1–5 codes preserve ordinal order. The audit does not report a computed correlation or a result. It proposes the analysis only; no result is fabricated.

## What the decision permits

It permits planning a one-pair, exploratory ordinal association analysis on the already-inspected file, with the data limitations stated up front. It does not establish that a broader Indian population estimand is supported. It does not authorize new data access or collection. The exact estimand, method and limitations are specified in the companion documents.
