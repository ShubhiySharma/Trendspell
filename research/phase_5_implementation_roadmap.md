# Phase 5 Implementation Roadmap

**Status:** Phase 5.1 registry and offline benchmarking are implemented. Phases 5.2–5.3 research audits are complete. Phase 5.4 defines a conditional PLFS benchmark method, but implementation remains blocked pending written access/use clarification and MoSPI authorization. Phase 6.1 Indian behavioural evidence audit is complete as research only; no behavioural calibration, training, restricted-data access, or participant research was started. See the six `phase_6_1_*.md` documents. The pending MoSPI process remains untouched.

## Phase 5.1 completion record

Implemented a JSON source registry at `research/data_registry.json`, a read-only benchmark package at `src/trendspell/benchmarking/`, a CLI at `scripts/benchmark_population.py`, schema/behavior tests in `tests/test_benchmarking.py`, and the usage guide `research/phase_5_1_benchmarking_guide.md`. The comparator reads existing Phase 1 `viewers.json` artifacts and separately supplied aggregate category-count JSON. It reports denominators, distribution differences, category coverage, unsupported comparisons and provenance. A synthetic-only example and output are in `examples/`; neither represents Indian population data.

Phase 5.1 does not calculate survey weights from raw observations, download external files, calibrate/reweight the generator, or estimate behavioral parameters. Full suite result for this implementation: **80 passed**. No Phase 1–3 implementation files were changed.

## Repository baseline

Phase 1 population generation and validation, Phase 2 behavioral equations/probability simulation, and Phase 3 experiment/reproducibility functions are implemented with tests and generated example artifacts. Existing research files cover population assumptions, behavioral equations, experiment design and extensive Phase 4 instrument/calibration preparation. The three local Zenodo reference files and prior dataset audit already exist. No `AGENTS.md` or master phase tracker is present; the Phase 4 tracker is the current status record and explicitly marks empirical work incomplete.

## Work packages

| Order | Work package | Inputs and output | Gate / completion evidence |
|---|---|---|---|
| 0 | Research review | Review the six Phase 5 documents, challenge source/use classifications and target definitions. | Owner/reviewer disposition of findings. No code changes. |
| 1 | Registry and metadata schema | **Implemented.** `research/data_registry.json` records investigated datasets, known metadata, limits and verification/pending fields. | Source registry validates schema and unique IDs; no raw observations committed. |
| 2 | Authorized file audit | Not started. Before using a real benchmark, check exact access/terms and inspect questionnaire, dictionary, weights, strata, missingness and population fit. | A reproducible access/variable audit with checksums and disposition. If access or permitted use is unclear, stop at published aggregates. |
| 3 | Offline benchmark interface | **Implemented.** `src/trendspell/benchmarking/` and `scripts/benchmark_population.py` compare a Phase 1 viewer artifact to declared aggregate JSON counts, with denominator and provenance reporting. | Full suite passes; only synthetic fixture data used. Real benchmark loading remains dependent on authorized, compatible aggregate inputs. |
| 4 | Constraint design proposal | Decide exact compatible cells and whether simple raking/IPF is suitable. Define unsupported cells and diagnostic thresholds before application. | Reviewable algorithm and sensitivity plan. IPU only if a genuine household/person synthetic structure is introduced; CTGAN only with separate justification. |
| 5 | Optional population calibration implementation | Only after review, implement a separate opt-in calibration layer or profile around current generator. Preserve current default behavior and artifacts. | Reproducibility manifest, margin/weight diagnostics, compatibility review and user-approved feature/schema scope. |
| 6 | Behavioral evidence registry | Map source findings/variables to exact Phase 2 features and outcome terms with direct/proxy/incompatible labels. Reassess only when actual new files are inspected. | Traceable evidence record; no coefficients copied from unrelated studies. |
| 7 | Stage-specific estimation readiness | Identify one attainable estimand and its minimum compatible linked fields/outcomes; reserve evaluation design. | Data sufficiency and leakage plan reviewed. If absent, retain “not estimable” status. |
| 8 | Future Phase 4 dependencies | External expert review, institutional ethics/privacy determination, cognitive interviews, pilot and main study remain separately gated. | Real documented completion evidence. None of these activities is started by Phase 5 planning. |

## Recommended next work after Phase 5.1

Review the registry and benchmark contract. Then audit access terms and exact definitions for one recent MoSPI release. The current Phase 1 artifact has age and `city_type`; it has no gender, education, employment or household fields. Avoid age or geography bins that cannot be reconciled exactly. The current benchmark interface accepts prepared aggregate category counts and does not compute survey-weighted aggregates from unit-level records. A later work package may add a separate authorized-data summarization adapter after the data dictionary, weights and terms have been reviewed.

Avoid schema additions at this first step. Any later new demographic field requires an explicit target decision, source evidence, backward-compatibility review and changes to models/validation/serialization/tests. Any optional calibration layer should be separable, seeded, versioned and fully described in generated metadata.

## Phase 5.2 — HCES 2023–24 status

The public-documentation audit and Viewer mapping are recorded in `research/phase_5_2_mospi_dataset_audit.md` and `research/phase_5_2_variable_mapping.md`. Unit-level data were not accessed or processed. The HCES microdata access path requires registration, and project-specific use plus derived-aggregate release terms remain unresolved. Multiplier/visit semantics and exact estimator details have not been verified from the full technical documents. No direct HCES-to-Viewer margin is currently compatible. See `research/phase_5_2_weighted_aggregate_design.md` and `research/phase_5_2_implementation_status.md`; no Phase 5.1 code or comparator behavior changed.

## Phase 5.3 — alternative dataset suitability audit

The Viewer architecture and candidate sources are documented in `research/phase_5_3_alternative_dataset_audit.md` and `research/phase_5_3_viewer_compatibility_matrix.md`; suitability and implementation decisions are in the corresponding Phase 5.3 documents. PLFS 2023–24 is the strongest first candidate for a narrowly defined person-level age benchmark; CMS:T 2025 is the strongest digital-access context source. Public aggregate reports are available, but approved unit-level access, project use, and derived-output terms are not established. No files were downloaded or processed, no schema/Phase 5.1 changes were made, and implementation is blocked pending authorization, estimator verification, and target-definition review.

## Phase 5.4 — PLFS access and methodology readiness

The PLFS access/permission audit, methodology review, denominator design, official clarification checklist, and readiness decision are in the five `research/phase_5_4_*.md` documents. Public GSDD 2026 rules establish Category B registration, application, agreement, MoSPI authorization, and a non-commercial/commercial distinction. The project has no access approval; output rights and project classification remain unresolved. The proposed first estimand is a contextual design-weighted single-year age distribution among persons aged 18–25 in PLFS-covered households, not an Instagram/YouTube audience estimate. Decision: **B — implementation only after written clarification/approval**. No email was sent, no unit-level data were downloaded or processed, and no code or Viewer schema changed.

## Phase 6.1 — Indian behavioural evidence audit

Completed 31 December 2026. The audit inspected the Phase 2 equations and parameters, mapped evidence requirements for attention, relevance, trust, affordability, consideration, purchase intention and engagement, and catalogued Indian academic studies, public reports and dataset records. The strongest evidence is for self-reported influencer credibility/trust and stated purchase intention; it is largely cross-sectional and construct-level. Public reports offer aggregate beauty/social-commerce context. The local Zenodo survey supports exploratory construct checks only. Other repository records either expose metadata without files or do not provide verified compatible row-level observations. No current Phase 2 coefficient or constant is estimable from the audited sources, and no source validates the complete simulator. No code, equations, coefficients or Phase 1–3 logic changed; no restricted data were accessed and no researchers were contacted.

Deliverables: `research/phase_6_1_indian_behavioural_evidence_audit.md`, `phase_6_1_dataset_inventory.md`, `phase_6_1_evidence_to_model_mapping.md`, `phase_6_1_evidence_quality_assessment.md`, `phase_6_1_evidence_gap_analysis.md`, and `phase_6_1_recommended_evidence_strategy.md`.

Phase 6.2 has now completed a focused candidate review. Decision **A, narrowly scoped**: the existing Zenodo file supports planning an exploratory Spearman association between coded ordinal item MIC4 (perceived influencer reliability) and PI1 (stated purchase intention) across its 202 response rows, conditional on the 1–5 codes preserving order. This is a finite-file association only. Population, recruitment, scale anchors, respondent uniqueness and independence remain undocumented; it does not support Indian 18–25 population inference, causal claims, model evaluation or Phase 2 parameter estimation. No numeric association was estimated in Phase 6.2.

Deliverables: `research/phase_6_2_candidate_question_assessment.md`, `phase_6_2_dataset_inspection_report.md`, `phase_6_2_estimand_specification.md`, `phase_6_2_statistical_feasibility.md`, and `phase_6_2_trendspell_integration_assessment.md`. Phase 2 coefficients/equations and Phase 1–3 implementation remain unchanged; no restricted data, outreach or participant work occurred.

Recommended next milestone: Phase 6.3 may plan the one-pair, exploratory file analysis only with the scale-anchor and row-independence caveats carried into reporting. Any population-level estimand or Phase 2 integration remains deferred until compatible population and measurement evidence is available. This roadmap entry does not authorize calibration, training, participant research, or restricted-data access.

## Phase 6.3 — Zenodo finite-file ordinal association

Completed 31 December 2026 using the existing local Zenodo 16424522 response CSV without modifying it. The file contains 202 response rows and 31 columns; MIC4 and PI1 are each present in all 202 rows with integer codes 1–5 and no missing, invalid or out-of-range values. Their questionnaire wording is available, but response anchors and direction are not. All 202 pairs were retained. There are 198 distinct full-response patterns (four excess rows across an all-3 pattern repeated four times and an all-5 pattern repeated twice); these may be real identical responses and were not removed.

Descriptively, Spearman rho between numeric MIC4 and PI1 codes is **0.3512**; Kendall tau-b is **0.3061**. Both are positive code-order associations, conditional on numeric categories preserving ordinal order. Sparse-category collapsing leaves positive estimates (rho 0.3545; tau-b 0.3096). Collapsing repeated full-response patterns only for sensitivity yields rho 0.3331 and tau-b 0.2903. No p-value or confidence interval is reported because respondent sampling and row independence are unverified. The result cannot be interpreted as a relationship between favorable perceptions until scale direction is documented, and it cannot be generalized beyond the file or treated as causal. No Phase 2 parameter or equation was changed or estimated.

Reports: `research/phase_6_3_data_quality_report.md`, `phase_6_3_descriptive_analysis.md`, `phase_6_3_ordinal_association_results.md`, `phase_6_3_robustness_assessment.md`, and `phase_6_3_trendspell_interpretation.md`. Reproducibility artifacts: `research/scripts/phase_6_3_zenodo_ordinal_analysis.mjs` and aggregate-only outputs in `research/results/phase_6_3/` (JSON, marginal frequency CSV and contingency percentage CSV). The original source dataset remains unchanged.

Recommended next milestone: retain the result as exploratory construct-level evidence only. Seek no population or Phase 2 integration claim without documented codebook/scale direction and a known sample design, or a separate compatible dataset. Any later analysis requiring respondent recruitment, researcher contact or restricted data remains separately gated.

## Phase 6.4 — Zenodo provenance and measurement documentation audit

Completed 31 December 2026. The exact Zenodo v1 record (DOI `10.5281/zenodo.16424522`) and three listed files were identified. The local Phase 6.3 response CSV’s SHA-256 still matches the earlier Phase 4.1 audit. MIC4 and PI1 wording is directly verified from the item-list CSV, and integer codes 1–5 are verified in the response CSV. Response anchors, code direction, reverse-coding/scoring rules, administered language/version, sampling frame, population/geography/age, recruitment, fieldwork timing, inclusion/exclusion and respondent independence remain undocumented. No linked paper or codebook was verified in the record. A same-title proceedings clue in a third-party listing was not accepted as the associated paper because the official Springer page does not expose the chapter or a record link.

Interpretation decision: **C**. Retain the Phase 6.3 result strictly as an association between numeric codes. Do not interpret it as an association between favorable reliability perception and stronger intention; do not generalize, make causal claims, or map it to a Phase 2 coefficient. No Phase 6.3 statistic was recalculated and its outputs remain unchanged. The original dataset was preserved.

Deliverables: `research/phase_6_4_dataset_provenance_audit.md`, `phase_6_4_measurement_documentation.md`, `phase_6_4_sampling_documentation.md`, `phase_6_4_phase_6_3_interpretation_review.md`, and `phase_6_4_model_relevance_assessment.md`. No researcher was contacted, no restricted file was accessed, and Phase 1–3 implementation/equations were not changed.

Recommended next milestone: keep the result as finite-file exploratory evidence. Revisit interpretation only if authoritative codebook and sample-design documentation become available; continue to require separate compatible evidence before any Phase 2 integration or population claim.

## Acceptance criteria for a later Phase 5 implementation

- Source metadata and data-use terms are recorded before file processing.
- Raw source files are excluded from version control unless an explicit license review permits small redistribution and repository need is demonstrated.
- The pipeline validates expected columns/types, age/geography codes, weights, missingness and design fields; invalid input fails visibly.
- Weighted summaries can be reproduced from documented settings and match a published result within justified rounding.
- Population outputs report source vintage, target definitions, constraints, algorithm, seed, diagnostics and uncertainty boundary.
- Existing default population behavior and all current Phase 1–3 outputs remain unchanged unless an explicit separate engineering change is approved.
- Behavioral evidence labels and parameter status remain honest; no unsupported coefficients or validation claims are introduced.

## Explicit stop conditions

Stop before implementation if the data-use terms prohibit the planned work, if a variable does not mean what the proposed constraint assumes, if target cells are too sparse or incompatible, if estimates cannot be reproduced with correct survey weights, or if the proposed method would silently change Phase 1–3 behavior. Do not compensate for absent data with invented values or a more complex generator.
