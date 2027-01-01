# Phase 5.2 — weighted aggregate design and input specification

**Decision:** No HCES weighted aggregates were prepared. This document is a gated design for a future authorized analysis, not an executable processing recipe.

## Gates before processing

All gates must be met before any unit-level file is opened for analysis:

1. Confirm the project’s access category and commercial/non-commercial status with MoSPI. Obtain the required registration, accepted application, and data access agreement covering this exact purpose.
2. Confirm in writing whether derived weighted aggregates may be retained, reported, or shared, and any cell-size/disclosure restrictions. Do not infer that permission to access permits publication or redistribution.
3. Obtain and inspect the official rider, questionnaire, layout, readme, imputation information, and survey methodology/estimation guide for this release.
4. Define an estimand whose population, unit, geography, reference period, numerator, and denominator are explicit. Demonstrate compatibility with the intended consumer of the aggregate. Current Phase 1 Viewer fields have no established direct HCES equivalent.
5. Establish unique keys and joins across person, household, visit, and expenditure files; identify which records represent the target reference period and how repeated visits/panels are treated.
6. Confirm multiplier scaling and use, strata/FSU design fields, and the official estimator. Validate a permitted reproduction against a published official estimate before producing a new aggregate.
7. Define handling for invalid, not-applicable, imputed, and missing values using official codes and rules. Report weighted and unweighted coverage and missingness without presenting raw catalog case counts as population estimates.

## Controlled workflow after gates pass

- Keep the authorized raw files in an access-controlled, encrypted location outside version control. Record release identity, file names, checksums, access/permission reference, software versions, and analysis configuration without publishing restricted data.
- Validate schemas, key uniqueness, expected joins, category codes, missingness, multiplier fields, and design variables. Fail visibly on undocumented categories or duplicate/ambiguous visit records.
- Use only the official estimator and eligible records established from the method guide. Do not invent a scaling factor or treat the multiplier as self-explanatory. Where the intended result is a population estimate, incorporate the documented survey design and uncertainty method.
- Validate all transformations and compare a suitable result with an official published estimate at a supported geography. The official report cautions against below-state/UT MPCE estimates.
- Export only the minimum permitted aggregate and provenance. Confirm that aggregate release is allowed under the agreement before moving it into the repository or sharing it.

## Aggregate contract template (not executable)

The structure below is illustrative. Placeholder values are intentionally absent; it does not satisfy the current benchmark validator and must not be populated with unverified estimates.

```json
{
  "schema_version": "1.0",
  "benchmark_id": "<approved-estimand-id>",
  "source_id": "hces_2023_2024",
  "dataset_period": "August 2023–July 2024",
  "population_definition_id": "<exact-compatible-target-id>",
  "population_definition": "<unit, eligibility, geography and reference period>",
  "evidence_class": "authorised_derived_aggregate",
  "geographic_scope": "<India or supported State/UT and sector definition>",
  "dimensions": [
    {
      "dimension_id": "<approved-dimension>",
      "source_variable": "<verified-file-and-variable>",
      "unit": "<person or household>",
      "category_mapping": "<documented source-code to category mapping>",
      "reference_denominator": "<weighted eligible denominator and unit>",
      "reference_counts": "<permitted weighted category totals>",
      "missingness": "<weighted/unweighted missing counts and rule>",
      "estimator_and_weight": "<official documented method>",
      "uncertainty": "<design-aware method or stated limitation>",
      "provenance": "<release, docs, checksums, configuration and permission reference>"
    }
  ]
}
```

The existing Phase 5.1 aggregate interface may accept numeric prepared counts, but it does not calculate survey weights or establish target compatibility. HCES weighted household/person totals must not be submitted under the existing synthetic Viewer target ID unless exact equivalence is demonstrated and documented. A contextual comparator would require a separately specified and reviewed contract.

## Current implementation boundary

No loader, multiplier implementation, data transformation, or HCES-specific benchmark was added. The work remains documentation-only because access/use permission, estimator details, record semantics, and target compatibility are unresolved.
