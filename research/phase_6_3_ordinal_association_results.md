# Phase 6.3 — Ordinal association results

## Measurement condition

MIC4 and PI1 each contain integer codes 1–5, with every code observed. The item list supplies wording but not response anchors, polarity or reverse-coding instructions. The computation therefore treats numeric codes as ordered, while substantive code direction remains unverified. Results are association between recorded codes, not evidence that greater perceived reliability is associated with greater intention unless the coding direction is later documented.

## Primary measure: Spearman rank correlation

**Spearman’s rho = 0.3512; n = 202 usable pairs.** Spearman is selected as the primary summary because both fields are coded with five ordered categories, have substantial ties, and an equal-interval assumption is not justified. Average ranks are used for ties. The estimate indicates a positive monotonic association between the *numeric codes* of MIC4 and PI1 in this file; its magnitude is modest to moderate as a descriptive pattern, not a population effect size.

Kendall’s tau-b is reported as a tie-aware cross-check: **tau-b = 0.3061**. It adjusts its denominator for pairs tied on one variable and is useful for ordinal data with many ties. Both estimates are positive. The contingency table shows the category pattern directly; this matters because one correlation number can hide sparse cells or non-monotonic structure.

## Uncertainty and significance

No conventional p-value or confidence interval is reported. Sampling frame and respondent uniqueness are undocumented, so population-sampling assumptions and independent-row assumptions are not established. A row bootstrap would also assume independent rows and could make uncertainty appear more defensible than the source design allows. The coefficients are descriptive finite-file summaries; absence of a p-value does not imply no association.

The four excess exact full-response rows do not establish duplicated participants. Their descriptive sensitivity is evaluated separately. No scale anchors were invented. In particular, positive code association is not translated into positive agreement/intention until code direction is documented.

Reproducible full-precision values and tie-pair diagnostics are in [`phase_6_3_aggregate_results.json`](results/phase_6_3/phase_6_3_aggregate_results.json). No Phase 2 parameter was estimated.
