# Phase 6.3 — Robustness assessment

## Missingness and invalid values

MIC4 and PI1 each have zero missing, invalid or out-of-range values. The primary analysis uses all 202 pairs. No missing-data deletion, imputation or missingness sensitivity scenario is applicable. This statement concerns only these two fields in the deposited file.

## Ties and sparse categories

Marginal categories 1–5 all occur, though code 1 is sparse (MIC4 n=4; PI1 n=3). Four of 25 cross-tab cells are empty and 12 have fewer than five observations. Kendall tau-b explicitly accounts for ties; Spearman uses average ranks. The two methods agree in direction and show similar ordinal association summaries (Spearman 0.3512; Kendall tau-b 0.3061). Detailed cell proportions remain sparse and should not be overinterpreted.

As a sensitivity check for the sparse low-end cells, codes 1 and 2 were collapsed into one lower ordered category for each variable while retaining all rows. The association remained positive: Spearman rho **0.3545** and Kendall tau-b **0.3096**. This loses category detail and does not resolve scale-anchor or sampling limitations; it shows that the positive code association is not driven solely by separate 1-versus-2 coding.

## Repeated full-response patterns

Primary results retain every row. Collapsing exact identical full 31-item response patterns to one copy reduces the file to 198 unique patterns. This is only a sensitivity analysis; identical answers do not prove duplicate participants. Results remain positive and change modestly: Spearman rho moves from 0.3512 to **0.3331**, and Kendall tau-b moves from 0.3061 to **0.2903**. The direction is stable. This does not verify row independence or justify deleting any observation.

## Uncertainty boundary

No confidence interval, p-value or population sampling uncertainty is supplied because the sampling process and row independence are not known. The sensitivity comparisons are descriptive differences across coding/row-handling choices, not inferential uncertainty intervals. They do not quantify uncertainty for any Indian audience population.

All sensitivity calculations are reproduced by the script at [`research/scripts/phase_6_3_zenodo_ordinal_analysis.mjs`](scripts/phase_6_3_zenodo_ordinal_analysis.mjs) and summarized in [`phase_6_3_aggregate_results.json`](results/phase_6_3/phase_6_3_aggregate_results.json).
