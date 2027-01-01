# Phase 6.4 — Measurement documentation

**Source:** the Zenodo v1 item-list CSV and response CSV under record [16424522](https://zenodo.org/records/16424522); local files unchanged. Status terms refer to the documentation actually available by 31 December 2026.

## MIC4 and PI1

| Measurement detail | MIC4 | PI1 | Status and consequence |
|---|---|---|---|
| Item code and exact wording | `MIC4`: “The influencer projects great reliability” | `PI1`: “Likely to buy certain products because of his/her posts” | **Directly verified** in `Questionnaire Item_Amanda Najwa K.csv`. |
| Recorded values | Integer categories 1, 2, 3, 4, 5; all occur in the response file. | Integer categories 1, 2, 3, 4, 5; all occur in the response file. | **Directly verified** in `Questionnaire Result_Amanda Najwa K.csv`. This verifies the codes observed, not their response labels. |
| Scale anchors | No endpoint or intermediate labels supplied. | No endpoint or intermediate labels supplied. | **Not available.** Do not reconstruct “strongly disagree/agree” or other anchors. |
| Numeric coding direction | No codebook says whether low-to-high numeric order corresponds to low-to-high reliability/affirmation. | No codebook says whether low-to-high numeric order corresponds to low-to-high intention/affirmation. | **Not available.** Phase 6.3 remains an association between numeric codes. |
| Reverse coding | No reverse-coded-item or recoding instructions found. | No reverse-coded-item or recoding instructions found. | **Not available.** Positive wording alone cannot establish dataset transformations or the absence of reverse coding. |
| Construct meaning | MIC4 is placed in a group labeled `Credibility`; wording concerns influencer reliability. | PI1 is placed in `Purchase intention`; wording concerns likelihood of buying because of posts. | **Partially verified.** Item wording/group label are available; formal construct definitions and validation documentation are not. |
| Composite scoring | MIC4 is one of nine heterogeneous `Credibility` items (the group also includes appearance/style, honesty, sincerity, product confidence, experience and competence). | PI1 is one of three purchase-intention items; two others concern likelihood/probability of purchase, including conditional need, and a possible store visit. | **Not fully available.** The XLSX contains SmartPLS analysis output, but no authoritative item scoring, reverse-coding or composite-construction codebook was found. Do not treat a raw item as a validated latent score. |
| Language and translation | The item text file is in English. | The item text file is in English. | **Partially verified.** File text language is observed; language administered to respondents, translation/adaptation, and equivalence are undocumented. |
| Context and timing | No stimulus, creator identity, platform, exposure, survey instruction or timepoint is attached to the item row. | Same. | **Not available** in the accessible item/response files. PI1’s “because of his/her posts” wording does not verify a defined exposure or causal attribution. |

## Measurement interpretation

The codebook establishes the item text and variable-name mapping but does not establish response anchors, direction, transformations or construct validity. Thus MIC4 can be described as a reliability-worded item assigned to a “Credibility” group, and PI1 as a purchase-intention-worded item assigned to a “Purchase intention” group. The observed 1–5 values can be ranked numerically, but the positive Phase 6.3 association cannot yet be translated into “higher perceived reliability is associated with higher stated purchase intention.”

## Source files

The item CSV contains the two exact prompts above. The response CSV contains the corresponding `MIC4` and `PI1` headers and numeric values. The workbook is a SmartPLS report/result file, not a questionnaire codebook. These materials do not supply an original form screenshot, participant-facing prompt sequence, language/version history, anchor labels, or scoring syntax.
